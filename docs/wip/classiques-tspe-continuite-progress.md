# Chantier classiques-tspe-continuite — grands classiques de « Continuité » (Tle spé)

## Reprendre ici

_2026-12-25._

- **État** : les deux fiches sont rédigées et relues (80 pages de PDF, deux langues) ; simulation et essai local réussis ; PR
  ouverte.
- **Prochaine action** : après le merge, David lance `--publier` ; puis contrôle en base et PDF depuis la base.
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-tspe-continuite --publier`, après le merge.
- **Pièges** : `\varepsilon` et `\varphi` font échouer tout le PDF ; `scripts/fiches/.venv` n'a pas sympy.
- **Worktree** : `../ubumaths-wt-classiques-tspe-continuite`, branche `feat/classiques-tspe-continuite`.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout. Sources et plan :
  `data/fiches/classiques-tspe-continuite/`.
- La démonstration du théorème des valeurs intermédiaires et l'équation f(x + y) = f(x) + f(y) sont des approfondissements du programme
  (TSPE-435, TSPE-436) : note et aucun point, comme « Les suites adjacentes » du chapitre précédent.
- Table bancale : modèle par la hauteur du sol sous les quatre pieds, où tout se démontre, au lieu des deux fonctions admises
  de la version habituelle.

## Relevé en base (prod, 2026-12-25)

- Aucun des huit titres n'existe. À marquer : `95703ab7` et `f0b8d4c6`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (3 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## Rendu PDF

- `\lfloor` et `\rfloor` s'impriment en toutes lettres (V386) : contourné par les caractères ⌊ et ⌋.
- Déclarer une lettre dans `generic.txt` annule la liste par défaut : `P03: D,f,g`, sinon `g'(0)` ne se lit plus.
