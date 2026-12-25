# Chantier `ecarts-typst-code-python` : ligne de Python trop large dans les PDF (V382)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : clos. #4598 mergée le 2026-12-25, V382 barré, pas encore en prod.
- **Prochaine action** : aucune.
- **Versé** : `docs/systeme/ubumark.md` (« Ligne de code trop large ») et `docs/systeme/fiches-et-pdf.md`.
- **Suite (2026-12-25)** : même défaut confirmé dans le PDF des carnets Python (cellules de code et tests), corrigé à la demande de David, branche `fix/carnets-code-replie`.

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
