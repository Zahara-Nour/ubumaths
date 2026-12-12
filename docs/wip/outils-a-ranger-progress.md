# Chantier `outils-a-ranger` — un outil neuf prend son lot tout seul

## Reprendre ici

_Mis à jour le 2026-12-12, PR à ouvrir._

- **État** : code, tests et skills prêts sur la branche · **Prochaine action** : PR, CI, merge ; puis
  `pnpm outils lancer 121` crée et ouvre le lot de l'outil n° 121 · **En attente de David** : rien · **Pièges en
  cours** : aucun · **Worktree / branche** : `ubumaths-wt-outils-a-ranger`, `feat/outils-a-ranger`.

---

## Pourquoi (2026-12-12)

L'outil n° 121 (ranger une série en Préparation, chantier `series-tspe-suites`) a été ajouté à
`outils-manquants.md` § 1 sans lot : `pnpm outils` ne lisait que `outils-lots.md`, et les skills qui ajoutent un
outil (`idees-rubrique`, `couvrir-niveau`, `series-chapitre`) ne parlaient pas du lot. David : « pourquoi les outils
ajoutés ne sont pas mis automatiquement dans un lot ? » → les trois corrections validées (« oui »).

## Ce qui change

- `pnpm outils` : liste aussi « À ranger » les outils du § 1 qu'aucun lot ne cite (colonne « Outils »).
- `pnpm outils lancer` / `reserver` : chacun de ces outils prend un lot neuf, nommé par son numéro (`121` → session
  `outil-121`), libre, module « à préciser en phase 0 », après le dernier lot, dans le commit de la réservation
  (poussé même si aucun lot n'est pris). Un lot du même nom existe déjà → refus, rangement à la main.
- Skills `couvrir-niveau`, `idees-rubrique`, `series-chapitre` : une ligne au § 1 suffit, ne rien écrire à la main
  dans `outils-lots.md`.
- Essai sur les vrais fichiers (`--essai`) : `pnpm outils` signale 121 ; `lancer --essai` crée le lot `121` et le
  prend.
