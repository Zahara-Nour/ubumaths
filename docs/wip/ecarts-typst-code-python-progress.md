# Chantier `ecarts-typst-code-python` : ligne de Python trop large dans les PDF (V382)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : défaut reproduit au compilateur de la prod, deux formes maquettées, phase 0 posée. Aucun code.
- **Prochaine action** : après la réponse de David, tests rouges puis `generateCodeBlock` (`src/lib/ubumark/generators/typst-generator.ts`).
- **En attente de David** : la forme de la suite d'une ligne repliée, A (flèche grise ↪ et petit retrait, recommandée) ou B (grand retrait de 8 espaces, sans marque).
- **Pièges** : sans réponse, ne pas prendre la recommandation. Les carnets (`notebook-generator.ts`, `renderCodeBlock`) ont leur propre bloc de code : même défaut non vérifié.
- **Worktree** : `../ubumaths-wt-ecarts-typst-code-python`, branche `fix/ecarts-typst-code-python`.

## Relevé

- `generateCodeBlock` écrit une clôture Typst nue : la ligne trop longue est repliée par Typst au bord gauche du bloc.
- Fiche d'essai (2 colonnes, police 10 pt) : `if sqrt((x - xA)**2 + (y - yA)**2) < mini and x > 0:`, dans une boucle, laisse `x > 0:` seul au bord gauche.

## Maquette (compile avec `compile-prod.mjs`)

Le PDF mesure la largeur de la colonne (`layout`) et celle d'un caractère, puis coupe lui-même la
ligne à la dernière espace possible (au caractère près s'il n'y en a pas). Suite = retrait de la
ligne + 2 espaces + `↪ ` (A), ou + 8 espaces (B). Une ligne qui tient n'est pas touchée.

- Fonction à poser dans `PDF_READABILITY_HEADER`, appelée autour de la clôture.
- À régler : l'espace sous le bloc grandit d'environ 1 mm dans la maquette (`layout` autour du
  bloc) ; vérifier aussi les coupures de page et le titre d'exercice collé (chantier `coupures-pdf`).
- À prévoir : colonne très étroite (retrait plus large que la place), ligne sans espace.
