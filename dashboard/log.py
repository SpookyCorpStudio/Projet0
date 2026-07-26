#!/usr/bin/env python3
"""Saisie rapide dans les CSV du tableau de bord.

Exemples :
    python log.py revenu itchio 12.50 "pack tileset dungeon"
    python log.py cout "nom de domaine" 9.99 "renouvellement annuel"
    python log.py temps pixel-art 2.5 "création pack #3"
    python log.py revenu adsense 71.00 --date 2026-08-21

Le montant est en euros, le temps en heures.
"""
import argparse
import csv
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"

FICHIERS = {
    "revenu": ("revenus.csv", ["date", "source", "montant_eur", "note"]),
    "cout": ("couts.csv", ["date", "poste", "montant_eur", "note"]),
    "temps": ("temps.csv", ["date", "piste", "heures", "note"]),
}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("type", choices=FICHIERS)
    p.add_argument("cible", help="source / poste de coût / piste")
    p.add_argument("valeur", type=float, help="montant en € ou heures")
    p.add_argument("note", nargs="?", default="")
    p.add_argument("--date", default=date.today().isoformat(), help="AAAA-MM-JJ (défaut : aujourd'hui)")
    args = p.parse_args()

    nom, colonnes = FICHIERS[args.type]
    DATA.mkdir(parents=True, exist_ok=True)
    chemin = DATA / nom
    nouveau = not chemin.exists()
    with open(chemin, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if nouveau:
            w.writerow(colonnes)
        w.writerow([args.date, args.cible, f"{args.valeur:.2f}", args.note])
    print(f"Ajouté dans {nom} : {args.date} | {args.cible} | {args.valeur} | {args.note}")


if __name__ == "__main__":
    main()
