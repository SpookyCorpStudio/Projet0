#!/usr/bin/env python3
"""Génère la narration audio de chaque segment d'une vidéo.

Lit videos/<slug>/storyboard.json et écrit videos/<slug>/voix/seg_000.<ext>, ...

Fournisseurs (--voix) :
  silence    : audio muet calibré sur la longueur du texte. 0 €, hors-ligne.
               Sert à TESTER l'assemblage sans dépenser un centime.
  sapi       : voix Windows locale (System.Speech). Gratuite, hors-ligne.
               Robotique — bonne pour les brouillons/timelapses, pas pour la version finale.
  elevenlabs : ElevenLabs API (variable d'env ELEVENLABS_API_KEY requise).
               Voix réalistes, payant (free tier limité). C'est la voix "propre".

Usage :
    python gen_voix.py <slug> --voix silence
    python gen_voix.py <slug> --voix sapi
    ELEVENLABS_API_KEY=xxx python gen_voix.py <slug> --voix elevenlabs --voice-id <id>

Note fal.ai : même principe qu'ElevenLabs (POST + clé d'API). Pour l'ajouter, copier
la fonction gen_elevenlabs et adapter l'URL/format — laissé en TODO volontaire.
"""
import argparse
import json
import os
import subprocess
import sys
import wave
from pathlib import Path

VIDEOS = Path(__file__).resolve().parent.parent / "videos"

# Débit de parole moyen pour estimer la durée d'un segment muet (~150 mots/min).
MOTS_PAR_SECONDE = 2.5


def duree_estimee(texte):
    return max(1.5, len(texte.split()) / MOTS_PAR_SECONDE)


def gen_silence(texte, out):
    """WAV muet 22050 Hz mono, durée calibrée sur le texte."""
    out = out.with_suffix(".wav")
    taux = 22050
    n = int(duree_estimee(texte) * taux)
    with wave.open(str(out), "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(taux)
        w.writeframes(b"\x00\x00" * n)
    return out


def gen_sapi(texte, out):
    """Voix Windows locale via System.Speech (gratuite, hors-ligne)."""
    out = out.with_suffix(".wav")
    # Le texte passe par un fichier temporaire pour éviter tout souci d'échappement.
    tmp = out.with_suffix(".txt")
    tmp.write_text(texte, encoding="utf-8")
    ps = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        f"$s.SetOutputToWaveFile('{out}'); "
        f"$t = Get-Content -Raw -Encoding UTF8 '{tmp}'; "
        "$s.Speak($t); $s.Dispose()"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)
    tmp.unlink(missing_ok=True)
    return out


def gen_elevenlabs(texte, out, voice_id, model_id):
    """ElevenLabs TTS → MP3. Nécessite ELEVENLABS_API_KEY."""
    import requests

    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        sys.exit("ELEVENLABS_API_KEY manquant dans l'environnement.")
    out = out.with_suffix(".mp3")
    r = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
        headers={"xi-api-key": key, "accept": "audio/mpeg", "content-type": "application/json"},
        json={
            "text": texte,
            "model_id": model_id,
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.75},
        },
        timeout=120,
    )
    r.raise_for_status()
    out.write_bytes(r.content)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("slug")
    p.add_argument("--voix", choices=["silence", "sapi", "elevenlabs"], default="silence")
    p.add_argument("--voice-id", default="21m00Tcm4TlvDq8ikWAM", help="ElevenLabs voice id")
    p.add_argument("--model", default="eleven_multilingual_v2", help="ElevenLabs model id")
    args = p.parse_args()

    projet = VIDEOS / args.slug
    sb_path = projet / "storyboard.json"
    if not sb_path.exists():
        sys.exit(f"Introuvable : {sb_path} (lance d'abord nouvelle_video.py)")
    storyboard = json.loads(sb_path.read_text(encoding="utf-8-sig"))
    segments = storyboard.get("segments", [])
    if not segments:
        sys.exit("storyboard.json ne contient aucun segment.")

    voix_dir = projet / "voix"
    voix_dir.mkdir(exist_ok=True)

    for i, seg in enumerate(segments):
        texte = (seg.get("texte") or "").strip()
        base = voix_dir / f"seg_{i:03d}"
        if not texte:
            out = gen_silence("", base)  # segment sans narration = silence court
        elif args.voix == "silence":
            out = gen_silence(texte, base)
        elif args.voix == "sapi":
            out = gen_sapi(texte, base)
        else:
            out = gen_elevenlabs(texte, base, args.voice_id, args.model)
        print(f"seg {i:03d} [{args.voix}] -> {out.name}")

    print(f"OK : {len(segments)} segments audio dans {voix_dir}")


if __name__ == "__main__":
    main()
