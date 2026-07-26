# ACTIONS — Checklist ordonnée des actions manuelles à ta charge

Dans l'ordre. Les cases d'une phase se cochent avant de passer à la suivante.
(Établi le 2026-07-19 — les liens et règles ont été vérifiés à cette date.)

## Phase 0 — Vérifications bloquantes (30–60 min)

- [x] **Contrat de travail** *(validé le 2026-07-19)* : relire et chercher (1) clause d'exclusivité — si temps
  plein, elle existe peut-être, mais l'art. L.1222-5 du code du travail la rend
  inopposable pendant 1 an à compter de la création d'entreprise — (2) clause de
  non-concurrence, (3) clause de propriété intellectuelle, (4) la convention
  collective (Syntec ?) pour toute stipulation sur le cumul. **Note le périmètre
  d'activité exact de ton employeur** : tout ce que tu vendras doit en être loin.
  En cas de doute réel → question écrite à un avocat ou aux RH, avant de vendre.
- [x] **Revolut** *(vérifié le 2026-07-19 : IBAN FR)* : vérifier dans l'app que ton IBAN commence par **FR** (les vieux
  comptes ont un IBAN lituanien LT, refusé par certaines plateformes ; la migration
  se fait dans l'app). Règle d'hygiène : les CGU du compte personnel excluent l'usage
  commercial — prévois d'ouvrir **Revolut Pro** (gratuit, dans l'app) au moment de G2.
- [ ] **PayPal** : créer/vérifier un compte PayPal France et le lier au compte Revolut
  (IBAN FR + micro-dépôts). C'est le rail de paiement de TeePublic, Redbubble,
  itch.io et Adobe Stock.

## Phase 1 — Comptes et identité (S1, ~2 h, rien de monétisé)

- [x] Nom de créateur choisi le 2026-07-19 : **Poupix**. Aucun conflit de marque
  indexé (vérifié par recherche web) ; TikTok et TeePublic semblent libres ;
  itch.io et Redbubble n'ont pas pu être vérifiés automatiquement (anti-robots) —
  la confirmation définitive se fait en 2 secondes à la création de chaque compte.
  Si « poupix » est pris quelque part : fallback cohérent type « poupix-studio »
  partout, plutôt qu'un nom différent par plateforme.
- [ ] Créer le compte **itch.io** ; dans Settings → Seller, demander l'accès vendeur
  et choisir le mode **« Collected by itch.io, paid later »** (PAS « Direct to you »).
- [ ] Créer les comptes **X** et/ou **TikTok** de la vitrine (20 min/semaine ensuite).
- [ ] Publier le **pack gratuit** (produit avec `build_pack.py`) sur itch.io — licite
  sans statut car non monétisé, et ça amorce followers/collections.
- [ ] **Piste 4 (YouTube)** : créer la chaîne « Poupix » (anglais), bannière + photo,
  et filmer la 1re vidéo (sujet = le pack gratuit). `python nouvelle_video.py <slug>`
  génère le dossier (script, description avec lien itch en 1re ligne, checklist).
  La chaîne peut exister sans statut tant qu'elle n'est pas monétisée (YPP). Micro
  correct conseillé, mais téléphone + bonnette suffit au début (0 €).

## Phase 2 — G2 : immatriculation (quand TU décides ; 1 à 4 semaines de délai)

- [ ] Déclarer la micro-entreprise sur **procedures.inpi.fr** (gratuit, ~45 min).
  Activité : « création et exploitation de contenus numériques (graphismes,
  illustrations, ressources pour jeux vidéo) ». Régime micro-BNC + option BIC si
  besoin ; déclaration URSSAF **trimestrielle** (moins de charge mentale).
- [ ] À réception du SIRET : créer l'espace **autoentrepreneur.urssaf.fr** et
  l'espace pro **impots.gouv.fr**.
- [ ] Demander le **numéro de TVA intracommunautaire** au SIE (gratuit, obligatoire
  dès le premier échange B2B avec l'UE — AdSense, commissions de plateformes).
  Tu restes en **franchise de TVA** (seuil 37 500 €) : tu ne factures pas de TVA,
  mais tu devras autoliquider la TVA sur les commissions des plateformes
  étrangères (CA3 — vois RISQUES.md §fiscal).
- [ ] Ouvrir **Revolut Pro** (ou un second compte dédié) et y faire pointer tous
  les payouts. Obligatoire seulement si CA > 10 000 €/an 2 ans de suite, mais
  le faire tout de suite simplifie tout.
- [ ] Avant le 31/12 de l'année de création : déposer la déclaration initiale de
  **CFE** (formulaire 1447-C) — exonération année 1 automatique.

## Phase 3 — Mise en vente (la semaine où le SIRET arrive)

- [ ] itch.io : passer le pack 2 en payant + remplir l'interview fiscale (W-8BEN,
  avec ton NIF français — sinon retenue US de 30 %).
- [ ] Créer **TeePublic** puis **Redbubble** (profils complets, PayPal lié) ;
  uploader les 10 premiers designs exportés par `export_pod.py`.
- [ ] Créer **Freepik Contributor** (payout : SEPA vers IBAN FR) et **Adobe Stock
  Contributor** (W-8BEN, payout PayPal) ; uploader les 2 premiers lots préparés
  par `gen_metadata.py`.
- [ ] Noter chaque compte + date dans un gestionnaire de mots de passe, **activer
  la 2FA partout** (un compte perdu = la piste meurt, cf. RISQUES.md).

## Phase 4 — M4-M6

- [ ] Ouvrir le compte vendeur **Fab.com** (vérification « trader » DSA avec le SIRET).
- [ ] **Ouvrir Gumroad** comme vitrine additionnelle des mêmes packs (rejet rouvert :
  merchant of record depuis 01/2025, multi-produit ×5,7 de CA médian). ~30 min.
- [ ] Premier payout de chaque plateforme reçu sur Revolut → le noter dans le
  dashboard (`python log.py revenu ...`).
- [ ] **Micro-intégration écriture** (voir GUIDE-ECRITURE.md) : publier un guide PDF
  pixel art sur itch.io, bundlé avec un pack payant. Republier les scripts de vidéos
  en articles gratuits (dev.to/Medium) — uniquement s'ils existent déjà.

## Phase 5 — Piste 4, jalons de décision (ne pas laisser la chaîne dévorer ton temps)

Rappel stratégie (révisée 2026-07-19) : **UNE seule chaîne**, 2-3 concepts adjacents en
sondes (playlists/formats, pas 5-6 chaînes séparées), puis on double sur le gagnant.
Jamais d'empire faceless 100 % IA dupliqué (= profil supprimé par YouTube en 01/2026).

- [ ] **M3** (≈8 vidéos, 2-3 concepts testés) : identifier le concept qui prend (clics
  vers itch.io dans Analytics + meilleures vues/rétention). Si 0 signal : changer de
  format, pas de niche.
- [ ] **M3-M6** : réallouer 70-80 % du temps sur le concept gagnant, tuer le reste.
- [ ] **M6** : 500 abonnés + 3 000 h (accès anticipé YPP) OU une vidéo > 5 000 vues.
  Sinon revoir titres/miniatures (YouTube Studio), pas tout arrêter.
- [ ] **M9-M12** : 1 000 abonnés + 4 000 h → **activer la monétisation directe** (AdSense),
  démarcher les 1ers sponsors nano (25-500 $/collab), préparer l'offre récurrente
  (Patreon/itch : 1-2 packs + 1 tutoriel/mois). Sinon → dégrader en timelapse, 2 h/sem.
- [ ] **M12+** : chaîne #2 (ex. lofi pixel art) UNIQUEMENT si #1 dégage du cash pour
  déléguer un monteur. Envisager la piste 5 (outil productisé) — voir sa PISTE.md.
- [ ] Si le total (7-10 h/sem) devient intenable : dégrader la piste 4, **jamais** les
  pistes 1-3 (elles sont réellement passives).

## Récurrent

| Quand | Quoi | Durée |
|---|---|---|
| Hebdo (dimanche 18h, automatique) | Le rapport s'ouvre tout seul — le lire | 5 min |
| Hebdo | Production pistes 1-3 selon PLAN.md | ~1h30 |
| Hebdo | Piste 4 : montage/publication + Shorts + communauté | 5-8 h |
| À chaque paiement reçu | `python log.py revenu <source> <montant>` | 1 min |
| À chaque session de travail | `python log.py temps <piste> <heures>` (pour le taux horaire réel) | 1 min |
| Trimestre | Déclaration CA sur autoentrepreneur.urssaf.fr (même si 0 €) | 15 min |
| Année (mai-juin) | Déclaration 2042-C-PRO (revenus micro) avec ta déclaration IR | 20 min |
| Année (décembre) | Vérifier l'avis de CFE sur impots.gouv.fr | 10 min |

## Décisions qui restent les tiennes (je ne peux pas les prendre)

1. **Quand déclencher G2** — tout est prêt pour que ce soit « quand tu veux », mais
   avant la première vente, sans exception.
2. Le **nom de créateur**.
3. Le **périmètre vs ton employeur** (Phase 0) — seul toi connais son activité.
4. Publier ou non en anglais (tu ne l'as pas exclu ; tous les canaux retenus sont
   anglophones par défaut — les titres/tags produits par les scripts le supposent).
   La piste 4 (YouTube) suppose l'anglais pour l'audience et les sponsors (2-4×).
5. **Visage/voix sur YouTube** : tu as accepté les trois niveaux. La voix réelle
   convertit nettement mieux que la voix IA (rétention, politique YPP) ; le timelapse
   sans voix est le fallback faceless sûr. À toi de choisir ton niveau de confort.
