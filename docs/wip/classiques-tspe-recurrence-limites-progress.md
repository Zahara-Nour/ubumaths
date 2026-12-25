# Chantier classiques-tspe-recurrence-limites — grands classiques de « Récurrence et limites de suites » (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : PR #4588 mergée le 2026-12-25 ; rien n'est encore écrit en prod.
- **Prochaine action** : après `--publier`, contrôle en base (9 exercices, 2 sections par fiche, brouillon), PDF par
  `scripts/fiches/regen-depuis-base.ts`, puis clôture du lot (`classiques-lots.md`, journal archivé).
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-tspe-recurrence-limites --publier`, depuis le
  dépôt principal ; puis la relecture des brouillons.
- **Pièges** : premier chapitre de l'année, donc ni continuité, ni logarithme, ni duplication du sinus. L'irrationalité de e
  est déjà écrite en 1re spé : les suites adjacentes s'appliquent aux sommes alternées.
- **Worktree / branche** : retirés après le merge.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout. Sources et plan :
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
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## Rendu PDF

- `\varepsilon` fait échouer tout le PDF sans que `check:ubumark` le signale (même famille que V374) : contourné par
  `\epsilon`, inscrit au registre (V374).
- `scripts/fiches/.venv` n'a pas sympy : les deux `assert_all.py` utilisent `Fraction` et `Decimal`.
