---
title: Écarts, lot typst-mise-en-page (V400, V401)
date: 2026-12-25
status: code fini, revue et PR
---

# Lot `typst-mise-en-page` : calculs coupés et résultats maigres au PDF

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : V400 et V401 corrigés (PDF et écran), tests verts, rendu relu ; doc à jour.
- **Prochaine action** : revue `code-reviewer`, PR, merge ; puis clore V400 et V401 au registre.
- **En attente de David** : rien (police grasse à 36 validée le 2026-12-25).
- **Pièges** : Typst (version du site) ignore `stroke` sur une formule ; `bold()` ne touche que lettres et
  chiffres ; `set text(weight: "bold")` prend la police mathématique grasse, s'il y en a une.
- **Worktree** : `../ubumaths-wt-ecarts-typst-mise-en-page`, branche `fix/ecarts-typst-mise-en-page`.

## Phase 0 : comportements proposés (posée et validée par David le 2026-12-25)

- **V400, nominal** : un calcul sur plusieurs lignes n'est jamais coupé ; s'il ne tient pas en bas
  de colonne, il passe entier dans la suivante, avec la phrase qui l'annonce (« Donc : »).
- **V400, limite** : un calcul trop long pour tenir dans une colonne se coupe encore, comme aujourd'hui.
- **V401, nominal** : dans `**…**`, les lettres et les chiffres d'une formule sont en gras, formule
  seule comprise.
- **V401, signes** : =, +, flèches, parenthèses et barres de fraction en gras aussi (David, 2026-12-25).
- **V401, écran** : même gras à l'écran qu'au PDF (David, 2026-12-25).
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
- Essai d'une police Chiphre Math grasse (tracés de `ChiphreMath.ttf` épaissis de 46 unités par
  `skia-pathops`, 365 Ko) : signes, parenthèses, flèches, racines et barres de fraction en gras.
  New Computer Modern (police de la fiche) a déjà sa version grasse dans le compilateur du site.
- Épaisseur retenue : 36 (essais 24, 36, 46). Premier essai trop noir : lettres et chiffres, déjà
  gras dans la police maigre, avaient été épaissis deux fois.
- Fiche de référence après correctif : aucun calcul coupé, aucun débord, corrigé de 13 à 14 pages.
- Règle existante gardée (2026-11-09) : en fin de colonne, la phrase d'annonce reste en bas et le
  calcul commence en haut de la colonne suivante ; en fin de page, ils partent ensemble.
- Cellule de tableau, au PDF, gras qui contient une formule (`**$27$**`, `**total $27$**`) : astérisques imprimées, comme avant ; aucun cas réel dans le dépôt,
  pas d'écart inscrit.
- Revue `code-reviewer` : trait de `\cancel` en gras illisible (corrigé, test) ; seuil de 12 lignes
  qui débordait en paysage ou en grande taille (remplacé par une mesure, test) ; gras autour d'un
  texte coloré dans une cellule, maigre au PDF (corrigé, test).
