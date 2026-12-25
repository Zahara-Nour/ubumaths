---
title: Lot d'écarts mathast-factorielle
date: 2026-12-25
status: en cours — PR (V392)
---

# Lot `mathast-factorielle`

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : PR #4635 ouverte, code relu, rendu vérifié à l'écran. CI rouge deux fois sur un test de
  `CorrectionCard` (question à figure, L272) : l'énoncé attend un chargement à la demande, délai du test
  porté de 1 s à 15 s dans cette PR.
- **Prochaine action** : merger au vert, puis clore le lot (V392 et L272 au registre, `ecarts-lots.md`,
  archivage du journal).
- **En attente de David** : rien.
- **Pièges** : `x!=2` est « x ≠ 2 » par convention écrite et testée (`convention-equivalence.md`, § Notation
  combinatoire), très employé dans les fiches ; les conditions des modèles (`{{if:c!=2|…}}`, `conditions`)
  passent par le même parseur : ne pas changer le tokenizer pour tous ses appelants.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-factorielle`, `fix/ecarts-mathast-factorielle`.

## Sonde du 2026-12-25

Rendu des fiches (`expressionToLatex`, syntaxe maison) et des questions (`resolveMarkdownContent`) :

| Écrit                   | Affiché                | Voulu                      |
| ----------------------- | ---------------------- | -------------------------- |
| `~4!=24~`, `~0!=1~`     | 4 ≠ 24, 0 ≠ 1          | factorielle                |
| `$3!=6$` (question)     | 3 ≠ 6                  | factorielle                |
| `$6!=6\times5!=720$`    | laissé tel quel, juste | (le `\times` n'est pas lu) |
| `~n!=n*(n-1)!~`         | n ≠ n × (n − 1)!       | factorielle                |
| `~x!=2~`, `~q^n!=0~`    | x ≠ 2, qⁿ ≠ 0          | inchangé                   |
| `~4! = 24~`, `$3!\,=6$` | juste                  | inchangé                   |

Usages relevés :

- dépôt (`data/`, `docs/`) : `!=` entre `~…~` précédé d'une lettre 30 fois, toutes « différent de » ;
  précédé d'un chiffre, seulement dans des notes qui décrivent ce défaut ;
- modèles en prod (MCP, lecture seule) : hors conditions, `!=` est toujours une factorielle (6 formules,
  5 modèles). Une seule est de la forme qui s'affiche mal : 0671ee48 « Permutations en Python » (publié),
  `${{eval:n}}!={{eval:factorial(n)}}$`, donc `$4!=24$` une fois les nombres tirés.

## Phase 0 (tranchée par David, 2026-12-25)

- Entre dollars dans une question, `!=` collé est toujours une factorielle suivie d'un égal (LaTeX : ≠ s'écrit
  `\neq`).
- Entre tildes, `!=` reste « différent de » (convention inchangée) ; `check:ubumark` signale `~4!=24~` et
  `~n!=n*(n-1)!~`.
- Conditions, réponses d'élève et Atelier : inchangés.

Écarté : « un nombre collé à `!=` est une factorielle » partout (règle à deux cas, `n!=…` resterait faux).

Pourquoi `$…$` est lu en syntaxe maison dans une question : `e8731b6cd` (2026-02-03), les valeurs tirées
s'insèrent en syntaxe maison, la formule entière est relue pour les convertir. À revoir : ligne ajoutée à
`futurs-chantiers.md` à la demande de David.
