---
title: Modèles « construis l'étape suivante » (bloc ```motif) pour 6-143, CM1-066, CM2-069
date: 2026-11-29
status: ouvert, phase 0 à écrire
---

# Chantier `motifs-construire`

## Reprendre ici

_Mis à jour le 2026-11-29, ouverture._

- **État** : chantier ouvert, rien codé. Demandé par David le 2026-11-29 (« oui », après la clôture de l'outil n° 72).
- **Prochaine action** : relevé des modèles existants des trois points (`/dev/modeles?point=6-143`, `CM1-066`, `CM2-069`), puis **phase 0** : quels modèles ou variations neufs « construis l'étape suivante » (jetons, allumettes, cubes selon le niveau), chacun avec un exemple d'élève, et la question : modèle neuf ou variations d'un modèle publié ? Attendre la réponse de David.
- **En attente de David** : rien encore (la phase 0 n'est pas écrite).
- **Pièges en cours** : la règle de lot (gros lot, tout d'un coup, cf. mémoire « gros lots de modèles ») ; relecture dans `/dev/modeles` (série de relecture), pas la page à cocher seule.
- **Worktree / branche** : `../ubumaths-wt-motifs-construire`, `feat/motifs-construire`.

## Contexte

L'outil n° 72 est livré (#3354 jetons et allumettes, #3361 cubes ; journal
`docs/archive/wip/outil-motif-suivant-progress.md`, syntaxe dans `docs/systeme/ubumark.md` § Motif à
continuer, fiche `/aide-ecriture/blocs/motif`). Règle 5 d'`outils-lots.md` : les modèles qui s'en
servent reviennent aux sessions de contenu.

Modèles déjà là (aucun ne fait construire l'étape) :

- **6-143** (chantier `idees-6e-algebre`, archivé) : F6 b407006d « Motif répétitif », F8 048246da
  « Ce nombre est-il dans la suite ? », F7 39bafe0e « Motif évolutif : trouver la régularité ».
- **CM1-066** (`questions-cm1`, archivé, lignes 6t-7, 6t-8) : « Motif évolutif : les trois étapes
  suivantes », « Motif évolutif : choisir la règle ».
- **CM2-069** (`questions-cm2`, archivé, ligne 12-3) : « Motif évolutif : les étapes suivantes ».

Démarche : skill `couvrir-niveau` (brouillons en prod, nœud + tag par migration, relecture dans
`/dev/modeles`, publication).
