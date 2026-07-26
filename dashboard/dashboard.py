#!/usr/bin/env python3
"""Tableau de bord local : revenus, coûts, temps, rentabilité.

Usage :
    python dashboard.py            # résumé console + génère rapport.html
    python dashboard.py --no-html  # résumé console uniquement

Données lues dans data/ :
    revenus.csv : date,source,montant_eur,note
    couts.csv   : date,poste,montant_eur,note
    temps.csv   : date,piste,heures,note

Aucune dépendance externe (stdlib uniquement).
"""
import csv
import json
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"


def lire_csv(nom, colonnes):
    chemin = DATA / nom
    lignes = []
    if not chemin.exists():
        return lignes
    with open(chemin, newline="", encoding="utf-8-sig") as f:
        for i, ligne in enumerate(csv.DictReader(f), start=2):
            manquantes = [c for c in colonnes if not (ligne.get(c) or "").strip()]
            if manquantes:
                print(f"[AVERTISSEMENT] {nom}:{i} colonnes vides {manquantes}, ligne ignorée")
                continue
            lignes.append(ligne)
    return lignes


def mois(d):
    return d[:7]  # 'AAAA-MM-JJ' -> 'AAAA-MM'


def eur(x):
    return f"{x:,.2f} €".replace(",", " ").replace(".", ",")


def main():
    config = json.loads((BASE / "config.json").read_text(encoding="utf-8-sig"))
    objectif = config.get("objectif_mensuel_eur", 0)
    taux = config.get("taux_cotisations", {})
    cat_par_source = config.get("categorie_fiscale_par_source", {})
    cat_defaut = cat_par_source.get("_defaut", "BNC")

    revenus = lire_csv("revenus.csv", ["date", "source", "montant_eur"])
    couts = lire_csv("couts.csv", ["date", "poste", "montant_eur"])
    temps = lire_csv("temps.csv", ["date", "piste", "heures"])

    # Agrégats par mois
    rev_mois = defaultdict(float)          # mois -> €
    rev_mois_source = defaultdict(float)   # (mois, source) -> €
    cot_mois = defaultdict(float)          # mois -> € de cotisations estimées
    for r in revenus:
        m, src, mt = mois(r["date"]), r["source"], float(r["montant_eur"])
        rev_mois[m] += mt
        rev_mois_source[(m, src)] += mt
        cat = cat_par_source.get(src, cat_defaut)
        cot_mois[m] += mt * taux.get(cat, 0)

    cout_mois = defaultdict(float)
    for c in couts:
        cout_mois[mois(c["date"])] += float(c["montant_eur"])

    heures_mois = defaultdict(float)
    heures_mois_piste = defaultdict(float)
    for t in temps:
        m, h = mois(t["date"]), float(t["heures"])
        heures_mois[m] += h
        heures_mois_piste[(m, t["piste"])] += h

    tous_mois = sorted(set(rev_mois) | set(cout_mois) | set(heures_mois))
    sources = sorted({s for (_, s) in rev_mois_source})
    pistes = sorted({p for (_, p) in heures_mois_piste})

    # ----- Console -----
    print(f"=== Tableau de bord — généré le {date.today().isoformat()} ===")
    if not tous_mois:
        print("Aucune donnée. Ajoute des lignes via log.py ou dans data/*.csv")
        return

    lignes_html = []
    total_net = 0.0
    for m in tous_mois:
        brut = rev_mois.get(m, 0)
        cot = cot_mois.get(m, 0)
        cout = cout_mois.get(m, 0)
        net = brut - cot - cout
        h = heures_mois.get(m, 0)
        th = net / h if h else None
        total_net += net
        atteint = "OK" if net >= objectif else f"{net / objectif * 100:.0f} %" if objectif else "-"
        print(f"\n--- {m} ---")
        print(f"  Revenus bruts        : {eur(brut)}")
        for s in sources:
            v = rev_mois_source.get((m, s))
            if v:
                print(f"    - {s:<20}: {eur(v)}")
        print(f"  Cotisations estimées : {eur(cot)}  (URSSAF, estimation)")
        print(f"  Coûts                : {eur(cout)}")
        print(f"  NET estimé           : {eur(net)}   Objectif {eur(objectif)} → {atteint}")
        print(f"  Heures passées       : {h:.1f} h" + (f"  ({eur(th)}/h net)" if th else ""))
        for p in pistes:
            v = heures_mois_piste.get((m, p))
            if v:
                print(f"    - {p:<20}: {v:.1f} h")
        lignes_html.append((m, brut, cot, cout, net, h, th))

    cout_total = sum(cout_mois.values())
    print(f"\n=== Cumul : NET {eur(total_net)} | coûts totaux {eur(cout_total)} | "
          f"seuil de rentabilité {'atteint' if total_net >= 0 else 'NON atteint (' + eur(-total_net) + ' restants)'} ===")

    if "--no-html" in sys.argv:
        return

    # ----- HTML -----
    def tr(m, brut, cot, cout, net, h, th):
        cls = "pos" if net >= 0 else "neg"
        return (f"<tr><td>{m}</td><td>{eur(brut)}</td><td>{eur(cot)}</td><td>{eur(cout)}</td>"
                f"<td class='{cls}'>{eur(net)}</td><td>{h:.1f} h</td>"
                f"<td>{eur(th) + '/h' if th else '-'}</td></tr>")

    detail_sources = "".join(
        f"<tr><td>{m}</td><td>{s}</td><td>{eur(v)}</td></tr>"
        for (m, s), v in sorted(rev_mois_source.items())
    )
    html = f"""<meta charset="utf-8">
<title>Tableau de bord revenus</title>
<style>
 body {{ font-family: system-ui, sans-serif; max-width: 900px; margin: 2rem auto; padding: 0 1rem; }}
 table {{ border-collapse: collapse; width: 100%; margin: 1rem 0 2rem; }}
 th, td {{ border: 1px solid #ccc; padding: .4rem .7rem; text-align: right; }}
 th, td:first-child {{ text-align: left; }}
 .pos {{ color: #0a7a0a; font-weight: 600; }} .neg {{ color: #b00020; font-weight: 600; }}
 caption {{ text-align: left; font-weight: 700; margin-bottom: .5rem; }}
 footer {{ color: #666; font-size: .85rem; }}
</style>
<h1>Tableau de bord — {date.today().isoformat()}</h1>
<p>Objectif mensuel : <b>{eur(objectif)}</b> net. Cumul net : <b class="{'pos' if total_net >= 0 else 'neg'}">{eur(total_net)}</b>.</p>
<table>
<caption>Par mois</caption>
<tr><th>Mois</th><th>Revenus bruts</th><th>Cotisations est.</th><th>Coûts</th><th>Net</th><th>Heures</th><th>Taux horaire net</th></tr>
{"".join(tr(*l) for l in lignes_html)}
</table>
<table>
<caption>Détail revenus par source</caption>
<tr><th>Mois</th><th>Source</th><th>Montant</th></tr>
{detail_sources}
</table>
<footer>Cotisations = estimation (taux dans config.json), la vérité est sur autoentrepreneur.urssaf.fr.
Généré par dashboard.py — données dans data/*.csv.</footer>
"""
    (BASE / "rapport.html").write_text(html, encoding="utf-8")
    print(f"Rapport écrit : {BASE / 'rapport.html'}")


if __name__ == "__main__":
    main()
