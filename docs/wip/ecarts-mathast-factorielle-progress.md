---
title: Lot d'écarts mathast-factorielle
date: 2026-12-25
status: en cours — phase 0 posée à David (V392)
---

# Lot `mathast-factorielle`

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : V392 vérifié, toujours vrai, et plus large qu'inscrit (voir « Sonde »). Aucun code.
- **Prochaine action** : réponse de David à la phase 0, puis tests rouges, puis correctif.
- **En attente de David** : la règle de lecture de `4!=24` (voir « Phase 0 »).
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

## Phase 0 (posée le 2026-12-25)

Proposé : dans une formule **affichée** (`~…~` d'une fiche, `$…$` d'une question), un nombre écrit en
chiffres collé à `!=` est une factorielle. Une lettre ou une parenthèse devant : « différent de », comme
aujourd'hui. Conditions, réponses d'élève et Atelier : inchangés. `check:ubumark` signale
`~n!=n*(n-1)!~` (lettre ou parenthèse devant, factorielle à droite), qui reste lu « différent de ».

Coût : `~3!=0~` voulu « 3 ≠ 0 » s'afficherait « 3! = 0 » (aucun cas trouvé) ; il s'écrit `~3 != 0~`.
