# Projet0 — Système de revenu récurrent

Infrastructure locale d'un système de revenu récurrent, légal et aussi automatisé
que possible. Versements vers Revolut (IBAN FR). Construit le 2026-07-19.

## Documents

| Fichier | Contenu |
|---|---|
| [PLAN.md](PLAN.md) | Les 4 pistes retenues, justification des rejets, calendrier S1→M24, fourchettes de revenus |
| [ACTIONS.md](ACTIONS.md) | Checklist ordonnée des actions manuelles à ta charge |
| [RISQUES.md](RISQUES.md) | Dépendances plateformes, fiscalité, points d'échec, plafond réel du système |
| [CHEMIN-10K.md](CHEMIN-10K.md) | Trajectoire factuelle vers 10 k€/mois (top ~1 %, 4-10 ans) — sourcée, sans promesse |
| [GUIDE-ECRITURE.md](GUIDE-ECRITURE.md) | Verdict sur l'écriture en ligne : pas une piste, 2 micro-usages qui recyclent |

## Arborescence

```
Projet0/
├── dashboard/        Tableau de bord local (revenus, coûts, temps, rentabilité)
│   ├── dashboard.py  → python dashboard.py  (résumé console + rapport.html)
│   ├── log.py        → python log.py revenu itchio 12.50 "pack tileset"
│   ├── config.json   Objectif mensuel + taux de cotisations URSSAF
│   └── data/         revenus.csv, couts.csv, temps.csv
├── pistes/
│   ├── 01-assets-pixel-art/   Packs itch.io/Fab — PISTE.md + outils/build_pack.py
│   ├── 02-pod/                TeePublic/Redbubble — PISTE.md + outils/export_pod.py
│   ├── 03-stock/              Freepik/Adobe Stock — PISTE.md + outils/gen_metadata.py
│   ├── 04-youtube/            Chaîne monétisée (haut plafond) — PISTE.md + outils/nouvelle_video.py
│   └── 05-outil-productise/   Outil/micro-SaaS productisé (surcouche M12+) — PISTE.md
└── outils/
    └── rapport_hebdo.ps1      Lancé chaque dimanche 18h (tâche planifiée
                               "Projet0-Rapport-Hebdo" ; suppression :
                               schtasks /delete /tn "Projet0-Rapport-Hebdo" /f)
```

Les dossiers `packs/demo-gems`, `designs/demo-gem.png` et `lots/lot-demo` sont des
**démos de test des pipelines** — à remplacer par tes vrais assets, ne pas publier.

## Suivi hebdomadaire (le tracking prend ≈ 5 min ; le travail lui-même, voir PLAN.md)

```powershell
cd dashboard
python log.py revenu <source> <montant> "<note>"   # à chaque paiement reçu
python log.py temps <piste> <heures> "<note>"      # temps réellement passé
python dashboard.py                                 # état des lieux
```

Sources de revenu suggérées : `itchio`, `fab`, `teepublic`, `redbubble`, `freepik`,
`adobe-stock`, `youtube-adsense`, `youtube-sponsor`, `patreon`. Pistes pour le temps :
`pixel-art`, `pod`, `stock`, `youtube`, `admin`.
