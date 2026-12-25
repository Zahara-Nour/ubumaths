---
title: Écarts, lot typst-mise-en-page (V400, V401)
date: 2026-12-25
status: phase 0 posée, attend David
---

# Lot `typst-mise-en-page` : calculs coupés et résultats maigres au PDF

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : V400 et V401 reproduits et vrais ; causes trouvées ; aucun code écrit.
- **Prochaine action** : après la réponse de David, tests rouges puis correction des deux.
- **En attente de David** : la phase 0 ci-dessous (question : gras au PDF seul, ou à l'écran aussi).
- **Pièges** : Typst (version du site) ignore `stroke` sur une formule ; seul `bold()` marche.
- **Worktree** : `../ubumaths-wt-ecarts-typst-mise-en-page`, branche `fix/ecarts-typst-mise-en-page`.

## Phase 0 : comportements proposés (posée le 2026-12-25, pas encore validée)

- **V400, nominal** : un calcul sur plusieurs lignes n'est jamais coupé ; s'il ne tient pas en bas
  de colonne, il passe entier dans la suivante, avec la phrase qui l'annonce (« Donc : »).
- **V400, limite** : un calcul trop long pour tenir dans une colonne se coupe encore, comme aujourd'hui.
- **V401, nominal** : dans `**…**`, les lettres et les chiffres d'une formule sont en gras, formule
  seule comprise.
- **V401, limite** : les signes (=, +, flèches, parenthèses, barres de fraction) restent fins.
- **Inchangé** : une formule hors du gras.

## Causes (lues dans le code, 2026-12-25)

- V400 : `generateAlignedGrid` et `generateSimpleAlignGrid` (`typst-generator.ts`) rendent une
  `#grid` sans bloc insécable : Typst coupe entre deux lignes.
- V401 : `parseInlineContent` (`markdown-parser.ts`) ne reporte pas `bold` sur le nœud
  `math-inline`. L'information est perdue avant le PDF, donc aussi à l'écran.

## Mesures (2026-12-25)

- `classiques-tspe-espace-vecteurs/classiques` rendue par `pnpm fiche:verifier` : calcul coupé
  entre les deux colonnes de la page 1, et entre les pages 2 et 3.
- Essai dans les polices du corrigé : `bold()` met en gras lettres, chiffres et lettres grecques ;
  `stroke` ne change rien.
