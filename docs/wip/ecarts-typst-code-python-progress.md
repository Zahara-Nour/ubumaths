# Chantier `ecarts-typst-code-python` : ligne de Python trop large dans les PDF (V382)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : forme A codée (`generators/code-typst.ts`), tests et doc faits ; PR à ouvrir après la revue.
- **Prochaine action** : CI verte, merger ; puis barrer V382 au registre et clore le lot (skill `prendre-lot`, § 7).
- **En attente de David** : rien.
- **Pièges** : ne jamais envelopper le bloc entier dans `layout` (titre seul en bas de page). Les carnets (`notebook-generator.ts`) ont leur propre bloc de code, non touché, même défaut non vérifié.
- **Worktree** : `../ubumaths-wt-ecarts-typst-code-python`, branche `fix/ecarts-typst-code-python`.

## Relevé

- `generateCodeBlock` écrit une clôture Typst nue : la ligne trop longue est repliée par Typst au bord gauche du bloc.
- Fiche d'essai (2 colonnes, police 10 pt) : `if sqrt((x - xA)**2 + (y - yA)**2) < mini and x > 0:`, dans une boucle, laisse `x > 0:` seul au bord gauche.

## Décision

**Forme A, David, 2026-12-25** : suite en retrait de 2 espaces sous sa ligne, après une flèche grise
« ↪ » ; coupe à la dernière espace possible, sinon au bord ; une ligne qui tient ne change pas.

## Ce qui a été essayé

- `layout` autour du bloc entier : sur 40 hauteurs de départ, 6 à 9 coupures de page différentes du
  bloc nu (titre ou « Question un : » seul en bas). Six autres enveloppes : pareil ou pire.
- Retenu : le bloc reste celui de Typst, chaque ligne trop large est réécrite dans une boîte
  (`show raw.line`). 40 hauteurs sur 40 identiques au bloc nu.
