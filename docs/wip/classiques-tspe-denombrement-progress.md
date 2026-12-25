# Chantier classiques-tspe-denombrement — grands classiques du dénombrement (Tle spé)

## Reprendre ici

- **État** : les deux fiches sont écrites, relues page par page (FR et EN) ; simulation prod et essai local réussis ; PR ouverte.
- **Prochaine action** : merge, `--publier` par David, puis contrôle en base, PDF (`regen-depuis-base.ts`), clôture du lot.
- **En attente de David** : après le merge, `! pnpm classiques:creer data/fiches/classiques-tspe-denombrement --publier` (dépôt principal, après `git pull`).
- **Pièges** : `data/` est ignoré par git (`git add -f`).
- **Worktree** : `../ubumaths-wt-classiques-tspe-denombrement`, branche `feat/classiques-tspe-denombrement`.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout : huit classiques, cinq sujets « Pour aller plus loin ».
- Combinaisons avec répétition : approfondissement du programme (TSPE-322) → note, sans point, comme dans les chapitres précédents.
- Petit théorème de Fermat : au programme de maths expertes, pas de spécialité → note ; preuve par la seule division euclidienne.
- Titre composé des quatre notions de la branche : « Dénombrement · … ».

## Relevé en base (prod, 2026-12-25)

- Aucun des treize sujets n'existe (titres et énoncés). À marquer : « Le triangle de Pascal » `2555870e`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (8 exercices, 8 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (5 exercices, 5 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## Défauts du générateur PDF relevés (registre)

- V393 : fond de cercle ignoré (collier de perles redessiné).
- V396 : coefficient binomial collé à une lettre (écrit avec `\times`).
