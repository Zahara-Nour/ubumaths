# Chantier classiques-tspe-recurrence-limites — grands classiques de « Récurrence et limites de suites » (Tle spé)

## Reprendre ici

_Clos le 2026-12-25._

- **État** : fini. Contenu mergé par #4588, écrit en prod par David le 2026-12-25 : « Grands classiques »
  `0a8d5d40-5657-4707-ac7a-33e7df61646a` et « Pour aller plus loin » `ffedede2-1e4a-45d4-9a64-59341fa2658a`, en brouillon.
- **Contrôle en prod** : 9 exercices, 4 sections, niveaux, thèmes et tags conformes ; 12 PDF (énoncés, réponses et
  corrigés, français et anglais) depuis la base, sans débord.
- **Reste à David** : relire et publier les deux brouillons.
- **Écart complété en route** : V374 (`\varepsilon` fait échouer le PDF, comme `\varphi`).

## Décisions

- Contenu : [liste de Tle spé](../../wip/classiques-liste-tspe.md), en entier, sans ajout. Sources et plan :
  `data/fiches/classiques-tspe-recurrence-limites/`.
- « Les suites adjacentes » sont un approfondissement du programme (TSPE-394). Le script refuse dans « Pour aller plus loin »
  un exercice dont tous les points sont du niveau : l'exercice porte une note, sans point. À confirmer par David à la relecture.

## Relevé en base (prod, 2026-12-25)

- Aucun des neuf titres n'existe. À marquer : « Deux suites pour approcher √2 » `e845fcfc`.
- Notions des fiches : « Raisonnement par récurrence » et « Limites de suites ».

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (4 exercices, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [x] PR mergée
- [x] `--publier` par David, contrôle en base et PDF

## Rendu PDF

- `\varepsilon` fait échouer tout le PDF sans que `check:ubumark` le signale (même famille que V374) : contourné par
  `\epsilon`, inscrit au registre (V374).
- `scripts/fiches/.venv` n'a pas sympy : les deux `assert_all.py` utilisent `Fraction` et `Decimal`.
