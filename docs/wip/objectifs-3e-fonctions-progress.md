---
title: Objectifs du chapitre « Décrire une dépendance : la notion de fonction » (3e)
date: 2026-12-31
status: étape 3, 19 brouillons rangés en prod (#4953), relecture de David en cours
---

# Objectifs de `3e-fonctions`

## Reprendre ici

- **État** : liste et paquets validés par David le 2026-12-31. Les 19 modèles sont en brouillon en prod, rangés (#4953,
  migration `20261231132231` appliquée) ; la simulation de `publier-lot.ts` passe pour les cinq groupes.
- **Prochaine action** : lire les verdicts (`question_template_reviews`), corriger dans les JSON (ne plus relancer les scripts
  Python, ils effacent l'`id`), faire publier ; puis étape 4 : `docs/wip/questions/objectifs-3e-fonctions/objectifs.py` écrit
  `scripts/objectifs/chapitres/3-fonctions.json` (essayé : seuls refus, les 19 brouillons).
- **En attente de David** : la relecture, puis la publication (`publier-lot.ts --publier`, cinq dossiers
  `scripts/questions/3e-objectifs-fonctions-{images,tableaux,courbes,grandeurs,blocs}`). Adresses :
  - fonctions (15) : `https://www.chiph.re/dev/modeles?noeud=3~acb6a17e-fce8-4647-86bc-972dfdad0c8f&statut=draft`
  - blocs (4) : `https://www.chiph.re/dev/modeles?noeud=3~262c14e2-07ed-4a8f-bf2d-f565351f07cf&statut=draft`
- **Pièges** : presque tous les modèles « cas 1, 2… » du sujet sont de Seconde (`grades` = 2) : ne pas les prendre sans
  le dire ; `6897aa8b`, `21340b60`, `cb545bd7`, `4e2defd2` servent aussi aux objectifs de Seconde, donc rien à y
  découper ni à y retoucher sur place.
- **Pièges du lot** : tableau d'énoncé en largeur, quatre valeurs au plus (à cinq, 15 px rognés ; mesure :
  `largeur-enonce.ts`) ; après une formule, l'espace insécable ne retient ni « € » ni « km » : écrire l'unité en lettres.
- **Worktree** : retiré au merge de #4953 ; en rouvrir un depuis `origin/main` pour l'étape 4.

## Le chapitre

- Un seul modèle de chapitre de 3e sur ce sujet : `c6382096` (brouillon, aucune classe liée).
- Points reliés : 3-039 (représentations d'une fonction), 3-040 (vocabulaire image, antécédents), 3-050 (structurer des
  programmes). Tous attendus.
- Séries : `scripts/series/chapitres/3-fonctions.json`.
- Ailleurs dans l'année : fonctions linéaires (ch. 7), affines (ch. 10), fonction carré (ch. 12).

## Liste validée par David (2026-12-31)

**Images et antécédents**

1. Traduire une égalité comme f(2) = 5 avec les mots « image » et « antécédent »
2. Calculer une image avec la formule d'une fonction
3. Calculer l'antécédent d'un nombre avec la formule d'une fonction
4. Dire si une question demande une image ou un antécédent

**Tableaux de valeurs**

5. Lire une image dans un tableau de valeurs
6. Trouver les antécédents d'un nombre dans un tableau de valeurs
7. Compléter un tableau de valeurs avec la formule d'une fonction
8. Trouver la formule qui correspond à un tableau de valeurs

**Courbes**

9. Lire une image sur une courbe
10. Lire les antécédents d'un nombre sur une courbe
11. Placer des points de la courbe d'une fonction à partir de sa formule
12. Dire si un point est sur la courbe d'une fonction

**Une grandeur en fonction d'une autre**

13. Exprimer une grandeur en fonction d'une autre
14. Traduire un programme de calcul par une fonction
15. Interpréter la courbe d'une situation concrète
16. Résoudre un problème concret avec une fonction

**Blocs personnalisés en Scratch**

17. Prévoir ce que fait un programme qui utilise un bloc personnalisé
18. Compléter un bloc personnalisé pour qu'il fasse ce qu'on veut

## Paquets (validation 2)

### Images et antécédents — validé par David (2026-12-31), reprise des cinq modèles de Seconde comprise

E = « M'entraîner », T = « Me tester ». (2de) = modèle de Seconde, repris tel quel, sans y toucher.

| Objectif | Modèle                                                                        | Paquets | État    |
| -------- | ----------------------------------------------------------------------------- | ------- | ------- |
| 1        | `6897aa8b` Traduire f(a) = b avec image et antécédent                         | E       | existe  |
| 1        | `15bffb49` Écrire une égalité f(a) = b à partir d'une phrase (2de)            | E, T    | existe  |
| 1        | O1a : compléter « … est l'image de … », « … est un antécédent de … »          | E, T    | à créer |
| 2        | `21340b60` Méthode : calculer une image, les étapes                           | E       | existe  |
| 2        | O2a : formule du premier degré, nombre négatif                                | E       | à créer |
| 2        | `b0e71751` Calculer une image avec la formule d'une fonction : cas 1 (2de)    | E, T    | existe  |
| 2        | `6bbd1e37` Calculer une image avec la formule d'une fonction : cas 2 (2de)    | E, T    | existe  |
| 2        | O2b : formule produit de deux parenthèses                                     | E, T    | à créer |
| 3        | `f12528c8` Calculer l'antécédent d'un nombre : fonction affine (2de)          | E, T    | existe  |
| 3        | `e5ef7fc4` Calculer l'antécédent d'un nombre : formule avec parenthèses (2de) | E       | existe  |
| 4        | `c94c0a9d` Méthode : image ou antécédent, quel calcul ?                       | E       | existe  |
| 4        | O4a : question concrète, cas 1 (image)                                        | E, T    | à créer |
| 4        | O4b : question concrète, cas 2 (antécédent), mêmes choix que O4a              | E, T    | à créer |

Écarté : `7c7b7593` mélange images et antécédents ; il reste dans la série Bilan. `6897aa8b` n'est pas dans T : une de ses
variations demande un calcul.

### Tableaux de valeurs — validé par David (2026-12-31)

| Objectif | Modèle                                                                            | Paquets | État    |
| -------- | --------------------------------------------------------------------------------- | ------- | ------- |
| 5, 6     | `c519d0b8` Méthode : lire une image ou des antécédents dans un tableau de valeurs | E       | existe  |
| 5        | O5a : lire une image, le nombre cherché figurant aussi dans la ligne de f(x)      | E, T    | à créer |
| 6        | O6a : antécédents, cas 1 (deux ou trois antécédents)                              | E, T    | à créer |
| 6        | O6b : antécédents, cas 2 (un seul, ou aucun)                                      | E, T    | à créer |
| 7        | O7a : compléter un tableau, cas 1 (premier degré, nombres négatifs)               | E, T    | à créer |
| 7        | O7b : compléter un tableau, cas 2 (formule avec x²)                               | E, T    | à créer |
| 8        | O8a : choisir la formule, cas 1 (premier degré)                                   | E, T    | à créer |
| 8        | O8b : choisir la formule, cas 2 (avec x²)                                         | E, T    | à créer |

Écartés : `d820232a` et `6ad254b4` mélangent formule, tableau et courbe ; ils restent dans la série Bilan. `e678f1d0`,
`7be3e611` (4e) mélangent aussi. Énoncés O6a et O6b identiques. Tableaux à vérifier à l'écran sur téléphone.

### Courbes — validé par David (2026-12-31), reprise des cinq modèles de Seconde comprise

| Objectif | Modèle                                                                          | Paquets | État    |
| -------- | ------------------------------------------------------------------------------- | ------- | ------- |
| 9, 10    | `354e327c` Méthode : lire une image ou des antécédents sur une courbe (3e)      | E       | existe  |
| 9        | `a399d3c0` Lire une image sur une courbe : cas 1 (2de)                          | E, T    | existe  |
| 9        | `a03dec0a` Lire une image sur une courbe : cas 2 (2de)                          | E, T    | existe  |
| 10       | `4b80957a` Lire les antécédents d'un nombre sur une courbe : cas 1 (2de)        | E, T    | existe  |
| 10       | `c2882548` Lire les antécédents d'un nombre sur une courbe : cas 2 (2de)        | E, T    | existe  |
| 11       | O11a : placer les points d'un tableau de valeurs déjà rempli                    | E       | à créer |
| 11       | `4aaa75c0` Calculer des images puis placer les points de la courbe              | E, T    | existe  |
| 12       | O12a : formule du premier degré, calculer f(2) puis dire si A(2 ; 5) est dessus | E       | à créer |
| 12       | `b941b068` Repérer les points de la courbe d'une fonction : cas 1 (2de)         | E, T    | existe  |

Écartés : `67bbbc20` (quotients), `effef972` (x³, position au-dessus ou en dessous), `7c07749c` (dit « fonction affine »,
vue au ch. 10).

### Une grandeur en fonction d'une autre — validé par David (2026-12-31), reprise des modèles de 2de et de 4e comprise

| Objectif | Modèle                                                                    | Paquets | État    |
| -------- | ------------------------------------------------------------------------- | ------- | ------- |
| 13       | `2c7c2bc1` Méthode : écrire une formule à partir d'une situation (4e)     | E       | existe  |
| 13       | `cb545bd7` Produire une formule (4e)                                      | E       | existe  |
| 13       | `0b8bc905` Exprimer une grandeur en fonction d'une autre : cas 1 (2de)    | E, T    | existe  |
| 13       | `8b0c4cbd` Exprimer une grandeur en fonction d'une autre : cas 2 (2de)    | E       | existe  |
| 13       | `cf57d03f` Exprimer une grandeur en fonction d'une autre : cas 3 (2de)    | E, T    | existe  |
| 14       | `e75e03f3` Méthode : traduire un programme de calcul (4e)                 | E       | existe  |
| 14       | `15dd2a0f` Programme de calcul et lettre (4e)                             | E       | existe  |
| 14       | `7948c26b` Traduire un programme de calcul par une fonction : cas 1 (2de) | E, T    | existe  |
| 14       | `5d405174` Traduire un programme de calcul par une fonction : cas 2 (2de) | E, T    | existe  |
| 15       | `4e2defd2` Problème : hauteur d'une balle lue sur sa courbe (3e)          | E       | existe  |
| 15       | `d7283f95` Interpréter la courbe d'une situation : cas 1 (2de)            | E, T    | existe  |
| 15       | `ee6c678b` Interpréter la courbe d'une situation : cas 2 (2de)            | E, T    | existe  |
| 16       | `f287422e` Problème : aire d'un rectangle de périmètre fixé (3e)          | E       | existe  |
| 16       | `4bada881` Résoudre un problème avec une fonction : cas 1 (2de)           | E, T    | existe  |
| 16       | O16a : aire d'un rectangle lue sur sa courbe, trouver toutes les largeurs | E, T    | à créer |

Écartés : `aea05f77`, `2067e731` (réponses en intervalles, notation de Seconde), `1250978f` (dit « fonction affine », vue au
ch. 10), `1101af87` (trois questions, doublon des cas 1 et 2 de l'objectif 15).

### Blocs personnalisés en Scratch — validé par David (2026-12-31)

| Objectif | Modèle                                                                          | Paquets | État    |
| -------- | ------------------------------------------------------------------------------- | ------- | ------- |
| 17       | `0a470416` Bloc personnalisé (3e)                                               | E       | existe  |
| 17       | `b723a630` Bloc personnalisé qui calcule une image (3e)                         | E       | existe  |
| 17       | O17a : cas 1, un bloc qui calcule, appelé avec un nombre                        | E, T    | à créer |
| 17       | O17b : cas 2, un bloc qui dessine, appelé plusieurs fois : longueur tracée      | E, T    | à créer |
| 18       | O18a : cas 1, compléter un bloc qui calcule un prix ou une image                | E, T    | à créer |
| 18       | O18b : cas 2, compléter un bloc qui dessine un polygone régulier (tours, angle) | E, T    | à créer |

`0a470416` reste dans E seulement : une de ses variations fait compléter un bloc (objectif 18). `b723a630` a des nombres
fixes, donc pas dans T.
