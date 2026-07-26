#!/usr/bin/env python3
"""Exporte un design pixel art vers les formats print-on-demand.

Agrandissement en facteur ENTIER (nearest neighbor) pour garder les pixels nets,
centré sur un canevas transparent aux dimensions exactes de la cible.

Usage :
    python export_pod.py ..\\designs\\mon-design.png            # tous les presets
    python export_pod.py ..\\designs\\mon-design.png tshirt     # un preset

Sorties dans ..\\exports\\<design>\\ :
    <design>_<preset>.png    fichier à uploader
    <design>_apercu.jpg      aperçu sur fond sombre (pour juger le rendu)

NOTE : vérifier les dimensions exigées par chaque plateforme au moment de
l'upload (elles changent) et ajuster PRESETS si besoin. Valeurs par défaut :
t-shirt 4500x5400 (standard courant), carré 4600x4600 (stickers/multi-produits).
"""
import sys
from pathlib import Path

from PIL import Image

PRESETS = {
    "tshirt": (4500, 5400),
    "carre": (4600, 4600),
}


def exporter(src, preset, cible):
    img = Image.open(src).convert("RGBA")
    tw, th = cible
    facteur = min(tw // img.width, th // img.height)
    if facteur < 1:
        raise ValueError(f"{src.name} plus grand que la cible {preset} {cible}")
    agrandi = img.resize((img.width * facteur, img.height * facteur), Image.NEAREST)
    canevas = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    canevas.paste(agrandi, ((tw - agrandi.width) // 2, (th - agrandi.height) // 2), agrandi)
    return canevas, facteur


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    src = Path(sys.argv[1]).resolve()
    if not src.exists():
        sys.exit(f"Introuvable : {src}")
    presets = {sys.argv[2]: PRESETS[sys.argv[2]]} if len(sys.argv) == 3 else PRESETS

    out = src.parent.parent / "exports" / src.stem
    out.mkdir(parents=True, exist_ok=True)

    for nom, cible in presets.items():
        canevas, facteur = exporter(src, nom, cible)
        dest = out / f"{src.stem}_{nom}.png"
        canevas.save(dest)
        print(f"OK {nom} : x{facteur} -> {canevas.size} -> {dest}")

    apercu = Image.new("RGB", (900, 900), (40, 40, 48))
    grand, _ = exporter(src, "apercu", (800, 800))
    apercu.paste(grand, (50, 50), grand)
    apercu.save(out / f"{src.stem}_apercu.jpg", quality=88)
    print(f"OK aperçu : {out / (src.stem + '_apercu.jpg')}")


if __name__ == "__main__":
    main()
