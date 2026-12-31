# Lot d'écarts `ecarts-modeles-textes`

## Reprendre ici

_Mis à jour le 2026-12-30, avant toute PR._

- **État** : phase 0 validée pour V440, V441, V432 ; les quatre écarts sont corrigés dans les fichiers, migration `20261231222502_questions_ecarts_modeles_textes_contenu.sql` prête, test d'intégration vert.
- **Prochaine action** : PR, merge, `db:migrate`, relire les trois modèles en prod, puis clore le lot (registre, `ecarts-lots.md`, archive).
- **En attente de David** : après le merge, l'écriture de la série Bilan en prod (V432), commande `--retoucher` ci-dessous.
- **Pièges** : une variation publiée ne se retire ni ne se déplace ; `migration-contenu.ts` lit la PROD (`.env`) ; écriture d'une série en prod = David.
- **Worktree** : `../ubumaths-wt-ecarts-modeles-textes`, branche `fix/ecarts-modeles-textes`.

## Constats (prod lue le 2026-12-30)

| Écart | Modèle                | Constat                                                                                                                                                                                                                                        | Suite                                                    |
| ----- | --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| V433  | e2ccbd07, variation 3 | « tous les mains […] ceux »                                                                                                                                                                                                                    | « toutes les mains […] celles » : corrigé, sans question |
| V440  | e34f863d, variation 2 | « son discriminant Δ » en mauvais choix et dans la correction (1re générale)                                                                                                                                                                   | phase 0                                                  |
| V441  | b752e9ac, variation 3 | 7/9 et 5/6 : le rapport convient aussi, compté faux                                                                                                                                                                                            | phase 0                                                  |
| V432  | 3fa3af6c, variation 2 | eˣ ≥ 1 + x. Le modèle est voulu dans l'objectif « inégalité […] qui contient une exponentielle » du chapitre Fonction exponentielle ; il n'est de trop que dans la série « Variations et extremums · Bilan » du chapitre Dérivation (d7809d6a) | phase 0                                                  |

## Phase 0 (propositions ; validées seulement si c'est écrit)

- **V440** (✅ validé par David le 2026-12-31, fait dans les fichiers) : mauvais choix « la valeur de f(0) » à la place du discriminant ; correction : « f(0) ne donne le signe qu'en 0 ».
- **V441** (✅ validé par David le 2026-12-31, les deux variations, fait dans les fichiers) : à la place de « calculer le rapport », le mauvais choix « comparer seulement les numérateurs » (7 > 5, et pourtant 7/9 < 5/6). Même défaut à la variation 4 (3 × 10⁸ et 4 × 10⁹ : la différence convient aussi) : « comparer seulement 3 et 4 », avec 3 × 10⁹ et 4 × 10⁸ pour que ce soit une erreur.
- **V432** (✅ validé par David le 2026-12-31, fait dans le fichier de la série) : modèle inchangé (voulu dans le chapitre Fonction exponentielle) ; dans la série Bilan, `"variations": [0, 2]` sur 3fa3af6c (degré 3 et a²/x, plus jamais eˣ). Moyen : `scripts/series/chapitres/1_SPE-derivation.json`, puis `creer-series-chapitre.ts --retoucher d7809d6a-… --publier`, lancé par David. Le 2026-12-11, David avait gardé 3fa3af6c, variation eˣ comprise, dans les séries de la dérivation : la question revient sur ce choix.
