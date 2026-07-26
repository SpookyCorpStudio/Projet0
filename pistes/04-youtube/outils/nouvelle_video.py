#!/usr/bin/env python3
"""Crée le dossier projet d'une nouvelle vidéo YouTube.

Usage :
    python nouvelle_video.py <slug> [--type tuto|concept|short]

Crée videos/<slug>/ avec :
    SCRIPT.md          plan de la vidéo (hook, sections, appel final vers itch.io)
    DESCRIPTION.txt    description YouTube pré-remplie (lien itch en 1re ligne)
    CHECKLIST.txt      checklist de publication
"""
import argparse
import json
from datetime import date
from pathlib import Path

VIDEOS = Path(__file__).resolve().parent.parent / "videos"

STORYBOARD = {
    "titre": "",
    "resolution": [1920, 1080],
    "fps": 30,
    "musique": "",
    "_aide": "Remplis 'segments'. 'visuel' = chemin relatif vers un PNG dans assets/. "
             "'texte' = narration (voix). 'sous_titre' facultatif (sinon = texte). "
             "Pipeline : gen_voix.py <slug> --voix ... puis assemble_video.py <slug>.",
    "segments": [
        {"visuel": "assets/plan1.png", "texte": "Écris ici la narration du premier plan."},
        {"visuel": "assets/plan2.png", "texte": "Narration du deuxième plan."}
    ],
}

SCRIPT = """# {slug} — script ({type_video})
Date de création : {jour}

## Hook (0-15 s — la rétention se joue ici)
- Montrer le résultat final AVANT de commencer.
- Phrase d'accroche :

## Sections
1.
2.
3.

## Fin (appel produit, pas « like & subscribe »)
- Montrer le pack lié : « the full pack is on itch.io, link below — first one's free »
- Rappeler l'asset gratuit du jour.

## Notes production
- Format cible : {format_note}
- Assets utilisés (à lister pour la description) :
"""

DESCRIPTION = """<LIEN ITCH.IO DU PACK — TOUJOURS EN 1RE LIGNE>

<résumé 1-2 phrases en anglais avec les mots-clés de recherche>

FREE asset pack: <lien pack gratuit>
All my packs: https://poupix.itch.io

Chapters:
00:00
Tools: Aseprite
#pixelart #gamedev #aseprite
"""

CHECKLIST = """CHECKLIST PUBLICATION — {slug}  ({jour})

Avant export
[ ] Hook < 15 s, résultat final montré d'entrée
[ ] Audio propre (pas de souffle), musique libre de droits (YouTube Audio Library)
[ ] Aucun asset/musique sous copyright tiers

Upload
[ ] Titre : bénéfice + mot-clé cherché (pas de clickbait vide)
[ ] Miniature lisible en 120px (tester en petit)
[ ] Description : lien itch.io en 1re ligne + chapitres
[ ] Divulgation « contenu modifié/synthétique » UNIQUEMENT si visuels réalistes générés
    (un tutoriel pixel art normal n'en a pas besoin)
[ ] Fin d'écran → vidéo suivante + lien chaîne

Après publication
[ ] Extraire 1-2 Shorts timelapse de la vidéo
[ ] Post itch.io devlog avec le lien de la vidéo (maintient les packs dans les feeds)
[ ] Noter la vidéo dans le dashboard : python log.py temps youtube <heures>
"""

FORMATS = {
    "tuto": "8-15 min, tutoriel utilisant TES assets (le tutoriel est la démo du pack)",
    "concept": "8-12 min, concept ludique à contrainte (format reach)",
    "short": "< 60 s, timelapse propre et rythmé, vertical 9:16",
}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("slug")
    p.add_argument("--type", choices=FORMATS, default="tuto")
    args = p.parse_args()

    dossier = VIDEOS / args.slug
    if dossier.exists():
        raise SystemExit(f"Existe déjà : {dossier}")
    dossier.mkdir(parents=True)

    jour = date.today().isoformat()
    (dossier / "SCRIPT.md").write_text(
        SCRIPT.format(slug=args.slug, type_video=args.type, jour=jour,
                      format_note=FORMATS[args.type]), encoding="utf-8")
    (dossier / "DESCRIPTION.txt").write_text(DESCRIPTION, encoding="utf-8")
    (dossier / "CHECKLIST.txt").write_text(
        CHECKLIST.format(slug=args.slug, jour=jour), encoding="utf-8")
    (dossier / "assets").mkdir(exist_ok=True)
    sb = dict(STORYBOARD, titre=args.slug)
    (dossier / "storyboard.json").write_text(
        json.dumps(sb, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK : {dossier}")
    print("  SCRIPT.md, DESCRIPTION.txt, CHECKLIST.txt, storyboard.json, assets/ créés")
    print("  Pipeline : remplir storyboard.json + assets/, puis")
    print(f"    python gen_voix.py {args.slug} --voix silence")
    print(f"    python assemble_video.py {args.slug}")


if __name__ == "__main__":
    main()
