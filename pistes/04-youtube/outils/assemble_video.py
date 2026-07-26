#!/usr/bin/env python3
"""Assemble une vidéo à partir d'un storyboard + des voix générées, via ffmpeg.

Pré-requis : ffmpeg + ffprobe dans le PATH. Étapes :
  1. nouvelle_video.py <slug>   -> crée videos/<slug>/ + storyboard.json + assets/
  2. (remplir storyboard.json, déposer les visuels pixel art dans assets/)
  3. gen_voix.py <slug> --voix ... -> videos/<slug>/voix/seg_XXX.*
  4. assemble_video.py <slug>   -> videos/<slug>/sortie/<slug>.mp4

Chaque segment devient un plan : visuel pixel art (agrandi net, nearest-neighbor) +
sous-titre brûlé (Pillow) + narration ; durée = durée de l'audio. Concat de tous les
plans, puis musique de fond optionnelle en sourdine.

Le montage est 100 % automatique (ffmpeg) — la valeur créative (concept, script, pixel
art, choix des plans) reste humaine. C'est de l'IA/automatisation "en augmentation",
conforme aux CGU YouTube, pas un pipeline slop.

Usage :
    python assemble_video.py <slug>
"""
import argparse
import json
import subprocess
import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

VIDEOS = Path(__file__).resolve().parent.parent / "videos"

POLICES = [
    r"C:\Windows\Fonts\arialbd.ttf",
    r"C:\Windows\Fonts\arial.ttf",
    r"C:\Windows\Fonts\segoeui.ttf",
]


def charge_police(taille):
    for p in POLICES:
        if Path(p).exists():
            return ImageFont.truetype(p, taille)
    return ImageFont.load_default()


def ffprobe_duree(fichier):
    out = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", str(fichier)],
        capture_output=True, text=True, check=True,
    )
    return float(json.loads(out.stdout)["format"]["duration"])


def rendu_frame(visuel, sous_titre, taille, dest):
    """Compose un plan : fond sombre + visuel agrandi net + sous-titre en bas."""
    W, H = taille
    canvas = Image.new("RGB", (W, H), (24, 22, 34))

    if visuel and Path(visuel).exists():
        img = Image.open(visuel).convert("RGBA")
        zone_h = int(H * 0.62)
        facteur = max(1, min((W - 80) // img.width, zone_h // img.height))
        if facteur >= 1:
            grand = img.resize((img.width * facteur, img.height * facteur), Image.NEAREST)
        else:  # visuel plus grand que la zone : réduction lisse
            ratio = min((W - 80) / img.width, zone_h / img.height)
            grand = img.resize((int(img.width * ratio), int(img.height * ratio)), Image.LANCZOS)
        canvas.paste(grand, ((W - grand.width) // 2, (int(H * 0.5) - grand.height) // 2 + 40), grand)

    if sous_titre:
        police = charge_police(max(28, W // 40))
        d = ImageDraw.Draw(canvas)
        largeur_car = max(20, W // (police.size // 2 + 6))
        lignes = textwrap.wrap(sous_titre, width=largeur_car)[:3]
        interligne = police.size + 12
        bloc_h = len(lignes) * interligne
        y0 = H - bloc_h - int(H * 0.08)
        d.rectangle([0, y0 - 20, W, y0 + bloc_h + 10], fill=(0, 0, 0))
        for j, ligne in enumerate(lignes):
            bb = d.textbbox((0, 0), ligne, font=police)
            x = (W - (bb[2] - bb[0])) // 2
            d.text((x, y0 + j * interligne), ligne, font=police, fill=(240, 240, 245))

    canvas.save(dest)


def ffmpeg(args):
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args], check=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("slug")
    args = p.parse_args()

    projet = VIDEOS / args.slug
    sb_path = projet / "storyboard.json"
    if not sb_path.exists():
        sys.exit(f"Introuvable : {sb_path}")
    sb = json.loads(sb_path.read_text(encoding="utf-8-sig"))
    segments = sb.get("segments", [])
    if not segments:
        sys.exit("storyboard.json ne contient aucun segment.")

    W, H = sb.get("resolution", [1920, 1080])
    fps = sb.get("fps", 30)
    voix_dir = projet / "voix"
    if not voix_dir.exists():
        sys.exit(f"Voix absentes : lance d'abord gen_voix.py {args.slug}")

    tmp = projet / "_tmp"
    tmp.mkdir(exist_ok=True)
    plans = []

    for i, seg in enumerate(segments):
        audios = sorted(voix_dir.glob(f"seg_{i:03d}.*"))
        if not audios:
            sys.exit(f"Audio manquant pour le segment {i} (relance gen_voix.py)")
        audio = audios[0]
        duree = ffprobe_duree(audio)

        visuel = seg.get("visuel")
        chemin_visuel = str(projet / visuel) if visuel else None
        sous_titre = seg.get("sous_titre") or seg.get("texte") or ""
        frame = tmp / f"frame_{i:03d}.png"
        rendu_frame(chemin_visuel, sous_titre, (W, H), frame)

        plan = tmp / f"plan_{i:03d}.mp4"
        ffmpeg([
            "-loop", "1", "-i", str(frame), "-i", str(audio),
            "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
            "-r", str(fps), "-t", f"{duree:.3f}",
            "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
            "-vf", f"scale={W}:{H}", "-shortest", str(plan),
        ])
        plans.append(plan)
        print(f"plan {i:03d} : {duree:.1f}s")

    liste = tmp / "plans.txt"
    liste.write_text("".join(f"file '{p.as_posix()}'\n" for p in plans), encoding="utf-8")

    sortie_dir = projet / "sortie"
    sortie_dir.mkdir(exist_ok=True)
    combine = tmp / "combine.mp4"
    ffmpeg(["-f", "concat", "-safe", "0", "-i", str(liste), "-c", "copy", str(combine)])

    final = sortie_dir / f"{args.slug}.mp4"
    musique = sb.get("musique")
    chemin_musique = projet / musique if musique else None
    if chemin_musique and chemin_musique.exists():
        ffmpeg([
            "-i", str(combine), "-stream_loop", "-1", "-i", str(chemin_musique),
            "-filter_complex",
            "[1:a]volume=0.12[bg];[0:a][bg]amix=inputs=2:duration=first:dropout_transition=0[a]",
            "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-shortest", str(final),
        ])
    else:
        combine.replace(final)

    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()

    duree_totale = ffprobe_duree(final)
    print(f"OK : {final}  ({duree_totale:.1f}s, {len(segments)} plans, {W}x{H})")


if __name__ == "__main__":
    main()
