#!/usr/bin/env python3
"""Construit un pack d'assets pixel art prêt à publier sur itch.io.

Entrée : un dossier de pack contenant
    sprites/    PNG en résolution native (pixel perfect)
    pack.json   métadonnées (voir modèle ci-dessous)

Sortie dans <pack>/dist/ :
    <nom>.zip                zip de vente : sprites 1x/2x/4x + LICENSE.txt + README.txt
    cover.png                planche contact agrandie pour la page itch.io
    CHECKLIST-PUBLICATION.txt  checklist de mise en ligne (divulgation IA incluse)

Usage :
    python build_pack.py ..\\packs\\mon-pack

Modèle pack.json :
{
  "titre": "Dungeon Tileset 16x16",
  "auteur": "TonPseudo",
  "description": "32 tiles + 4 props, palette 16 couleurs",
  "prix_usd": 4.99,
  "tags": ["16x16", "dungeon", "tileset"],
  "ia": {"utilisee": false, "parties": []}
}
"""
import json
import shutil
import sys
import zipfile
from datetime import date
from pathlib import Path

from PIL import Image

LICENCE = """{titre} — Asset License
Copyright (c) {annee} {auteur}

You may:
- Use these assets in any number of personal or commercial projects
  (games, videos, apps), including paid products.
- Modify, crop, recolor or adapt the assets for your projects.
- Credit "{auteur}" (appreciated, not required).

You may NOT:
- Redistribute, resell or sublicense the assets themselves, modified or not,
  as assets (asset packs, NFTs, templates, AI training datasets).
- Claim authorship of the original assets.

This license is non-exclusive, worldwide and perpetual.
Provided "as is", without warranty of any kind.
"""

README = """{titre}
{soustrait}
Author : {auteur}
Date   : {annee}

{description}

Contents:
- 1x/  native resolution ({n} PNG files)
- 2x/  upscaled x2 (nearest neighbor)
- 4x/  upscaled x4 (nearest neighbor)

License: see LICENSE.txt
"""

CHECKLIST = """CHECKLIST PUBLICATION — {titre}  (générée le {jour})

itch.io (mode de compte requis : "Collected by itch.io, paid later")
[ ] Créer le projet : type "Assets", prix {prix} USD (ou plus, jamais moins)
[ ] Uploader dist/{zipname}
[ ] Uploader cover.png comme image de couverture (630x500 recommandé, recadrer si besoin)
[ ] Description : reprendre pack.json + GIF animé si possible (meilleur taux de clic)
[ ] Tags : {tags}
[ ] Divulgation IA (OBLIGATOIRE, sous peine de désindexation) : {ia_ligne}
[ ] Vérifier que le compte est bien en "Collected by itch.io" (Settings > Payment mode)
[ ] Après publication : ajouter le lien dans le post hebdo réseaux + noter la date dans le dashboard
"""


def upscale(img, facteur):
    return img.resize((img.width * facteur, img.height * facteur), Image.NEAREST)


def planche_contact(images, colonnes=4, marge=8, fond=(34, 32, 52, 255)):
    """Grille des sprites (upscalés x4) pour l'image de couverture."""
    vignettes = [upscale(im, 4) for im in images]
    cw = max(v.width for v in vignettes)
    ch = max(v.height for v in vignettes)
    lignes = (len(vignettes) + colonnes - 1) // colonnes
    planche = Image.new("RGBA", (colonnes * (cw + marge) + marge, lignes * (ch + marge) + marge), fond)
    for i, v in enumerate(vignettes):
        x = marge + (i % colonnes) * (cw + marge) + (cw - v.width) // 2
        y = marge + (i // colonnes) * (ch + marge) + (ch - v.height) // 2
        planche.paste(v, (x, y), v)
    return planche


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    pack = Path(sys.argv[1]).resolve()
    sprites_dir = pack / "sprites"
    meta_path = pack / "pack.json"
    if not sprites_dir.is_dir() or not meta_path.exists():
        sys.exit(f"Structure attendue absente : {sprites_dir} et {meta_path}")

    meta = json.loads(meta_path.read_text(encoding="utf-8-sig"))
    sources = sorted(sprites_dir.glob("*.png"))
    if not sources:
        sys.exit(f"Aucun PNG dans {sprites_dir}")

    dist = pack / "dist"
    if dist.exists():
        shutil.rmtree(dist)
    dist.mkdir()

    annee = date.today().year
    slug = pack.name
    zipname = f"{slug}.zip"

    licence = LICENCE.format(titre=meta["titre"], annee=annee, auteur=meta["auteur"])
    readme = README.format(
        titre=meta["titre"], soustrait="=" * len(meta["titre"]), auteur=meta["auteur"],
        annee=annee, description=meta.get("description", ""), n=len(sources),
    )

    images = [Image.open(p).convert("RGBA") for p in sources]
    with zipfile.ZipFile(dist / zipname, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{slug}/LICENSE.txt", licence)
        z.writestr(f"{slug}/README.txt", readme)
        for p, im in zip(sources, images):
            z.write(p, f"{slug}/1x/{p.name}")
            for f in (2, 4):
                tmp = dist / f"_tmp_{f}x_{p.name}"
                upscale(im, f).save(tmp)
                z.write(tmp, f"{slug}/{f}x/{p.name}")
                tmp.unlink()

    planche_contact(images).save(dist / "cover.png")

    ia = meta.get("ia", {})
    ia_ligne = (
        "tag 'AI-Generated' + sous-tags " + ", ".join(ia.get("parties", []) or ["(à préciser)"])
        if ia.get("utilisee") else "aucune IA générative utilisée → cocher 'No'"
    )
    (dist / "CHECKLIST-PUBLICATION.txt").write_text(
        CHECKLIST.format(
            titre=meta["titre"], jour=date.today().isoformat(), prix=meta.get("prix_usd", "?"),
            zipname=zipname, tags=", ".join(meta.get("tags", [])), ia_ligne=ia_ligne,
        ),
        encoding="utf-8",
    )

    print(f"OK : {len(sources)} sprites empaquetés")
    print(f"  {dist / zipname}")
    print(f"  {dist / 'cover.png'}")
    print(f"  {dist / 'CHECKLIST-PUBLICATION.txt'}")


if __name__ == "__main__":
    main()
