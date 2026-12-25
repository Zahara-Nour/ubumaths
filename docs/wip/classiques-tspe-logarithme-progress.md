# Chantier classiques-tspe-logarithme — grands classiques de « Fonction logarithme » (Tle spé)

## Reprendre ici

- **État** : contenu fini, relu page à page (français et anglais), simulation et essai local réussis ; #4605 mergée le 2026-12-25.
- **Prochaine action** : après l'écriture par David, contrôle en base (10 exercices, 4 sections, brouillon) et PDF, clôture du lot.
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-tspe-logarithme --publier`, depuis le dépôt principal.
- **Pièges** : `\varepsilon`, `\varphi` font échouer le PDF ; `\lfloor` en toutes lettres (V386) ; log décimal et a^b à définir dans l'énoncé.
- **Worktree** : retiré ; la suite se fait depuis le dépôt principal.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout : six classiques, quatre sujets « Pour aller plus
  loin ». Sources et plan : `data/fiches/classiques-tspe-logarithme/`.
- La limite de (1 + x/n)ⁿ est un approfondissement du programme (TSPE-452) : note, sans point, comme dans les chapitres précédents.
- Stirling sans intégrale : la convergence se démontre, la valeur √(2π) de la constante est admise.
- Longueur signalée à David : C02 et C05 guidés, P03 et P04 ; la question 6 de P04 (balance) se retire sans rien casser.

## Relevé en base (prod, 2026-12-25)

- Aucun des dix sujets n'existe. À marquer : `a5c517f8` (méthode de Briggs, bac).
- Plus grand nombre premier connu, vérifié le 2026-12-25 : 2^136 279 841 − 1.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (6 exercices, 6 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (4 exercices, 3 variantes autonomes), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4605)
- [ ] `--publier` par David, contrôle en base et PDF
