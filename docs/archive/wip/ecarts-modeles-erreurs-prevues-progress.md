# Chantier `ecarts-modeles-erreurs-prevues`

## Reprendre ici

_Mis à jour le 2026-12-19, lot clos sans code._

- **État** : **lot clos sans code** (David, Q1 = (a), 2026-12-19) : les 5 écarts barrés au registre (faux), phrase
  ajoutée à `docs/pratiques/registre-des-ecarts.md`, branche et worktree retirés.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : écriture en prod = David seul (`update-published-questions --publier`) ; la numérotation des variations
  du registre est parfois décalée (L195 dit « variation 2 », c'est la variation 3 de `e372112e`).
- **Worktree** : `../ubumaths-wt-ecarts-modeles-erreurs-prevues`, branche `fix/ecarts-modeles-erreurs-prevues`.

## Vérification (2026-12-19)

Modèles exportés de la prod (`export-question-templates.ts`, lecture seule). Les collisions décrites existent bien :

| Écart | Modèle, variation      | Erreur prévue qui vaut la bonne réponse                | Quand                                    |
| ----- | ---------------------- | ------------------------------------------------------ | ---------------------------------------- |
| L194  | `679a2e3e` v4          | « Sinus à la place » / « Cosinus à la place »          | m = 3 ou −9 (cos = sin)                  |
| L194  | `679a2e3e` v5          | « Signe du cosinus / sinus »                           | coordonnée nulle (−0 = 0), chaque tirage |
| L195  | `e372112e` v3 (pas v2) | « Images aux bornes seulement », « Borne de x »        | extremum à une borne                     |
| V300  | `65e96f31` v2          | « u₀ et r échangés »                                   | a = r                                    |
| V301  | `7703e625` v6          | « Carré du produit » ; « Carré pris pour un double »   | a = 1 ; k = 2                            |
| V312  | `aab8e41c` v4          | « Coefficient a non cherché » ; « Signes des racines » | a = 1 ; r = −s                           |

Mais **aucun message n'est perdu** : sur ces tirages, l'élève qui fait l'erreur trouve la bonne réponse, il est jugé
juste et n'a pas besoin de message. Le juge le veut ainsi (`src/lib/questions/expected-errors.ts`, phase 0 du
2026-11-21 : « une réponse juste n'est jamais une erreur »). En QCM tiré des erreurs, l'erreur qui vaut la bonne
réponse est retirée des choix (`choice-from-errors.ts`) : pas de deuxième bonne réponse. Mauvaise forme
(`aab8e41c`, forme factorisée exigée) : seule l'erreur écrite telle quelle se déclenche, pas sa valeur.

Le seul effet réel : sur ces tirages, l'erreur de raisonnement ne se voit pas (exemple : avec a = 1, « (a n)² » et
« a n² » donnent le même nombre).

## Q1 (posée le 2026-12-19)

Faut-il retoucher ces 5 modèles publiés ? (a) non : clore les 5 écarts sans code ; (b) oui : retirer des tirages les
cas où l'erreur ne se voit pas (exemple : `7703e625` v6 ne tirerait plus a = 1 ni k = 2).

**Réponse de David (2026-12-19)** : (a), clore sans code, et ajouter la phrase à la doc.
