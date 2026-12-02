# Chantier `series-tspe-continuite` — séries « Je vérifie que j'ai compris », Continuité (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-02, découpage validé, composition proposée._

- **État** : découpage validé ; inventaire fait ; page à cocher de la composition publiée : https://claude.ai/artifact/EfvMcJYjFaWw7ehmkWLRTD (verdicts dans la collection `verdicts`).
- **Prochaine action** : après validation 2, phase 0 du lot (~35 modèles), worktree `series-tspe-continuite`.
- **En attente de David** : validation de la composition (page à cocher).
- **Pièges en cours** : modèle de chapitre sans chapitre de classe lié (0 diffusion tant qu'une classe ne le prend pas). La page à cocher est tirée des JSON du dépôt, pas de la prod.
- **Worktree / branche** : pas encore.

## Chapitre (prod, lecture seule, 2026-12-02)

- Modèle de chapitre **« Continuité »**, `361aad6a-afa7-4ac7-bfa1-23daad057502`, grades `T_SPE`.
- Chapitres de classe liés (non détachés) : **0**.
- Plan : Préparation · Le cours · Les exercices · Méthodes · Résumé · Bilan. Aucune série rattachée ;
  aucune série typée en T_SPE.
- Nom court du niveau : « Term Spé ».

## Points du programme (prod)

| Code                 | Point                                                                     | Nœud                            |
| -------------------- | ------------------------------------------------------------------------- | ------------------------------- |
| TSPE-425             | Continuité en un point (limites), sur un intervalle                       | continuité en un point          |
| TSPE-426             | Toute fonction dérivable est continue                                     | continuité en un point          |
| TSPE-437             | Prolongement par continuité (approfondissement)                           | continuité en un point          |
| TSPE-427             | Image d'une suite convergente par une fonction continue                   | point fixe (Suites récurrentes) |
| TSPE-432             | Suite u(n+1) = f(u(n)), f continue d'un intervalle dans lui-même          | Suites récurrentes              |
| TSPE-428             | Théorème des valeurs intermédiaires                                       | valeurs intermédiaires          |
| TSPE-429             | Cas des fonctions continues strictement monotones                         | valeurs intermédiaires          |
| TSPE-430             | Solutions de f(x) = k : existence, unicité                                | valeurs intermédiaires          |
| TSPE-435             | Démonstration par dichotomie du TVI (approfondissement)                   | valeurs intermédiaires          |
| TSPE-431             | Encadrer les solutions de f(x) = k                                        | encadrement d'une solution      |
| TSPE-433 / 434 / 592 | Dichotomie / Newton / sécante (algorithmes, approfondissement)            | encadrement d'une solution      |
| TSPE-436             | Fonctions continues telles que f(x + y) = f(x) + f(y) (approfondissement) | Continuité                      |

Aucune démonstration [D] listée par le BO pour ce chapitre.

## Découpage proposé (validation 1)

| Partie                 | Groupe                                                            | Rangement                              | Types                                       |
| ---------------------- | ----------------------------------------------------------------- | -------------------------------------- | ------------------------------------------- |
| Continuité             | Continuité en un point (dont dérivable ⇒ continue, prolongement)  | sous-notion continuité en un point     | Cours · Méthodes · Applications             |
| Continuité             | Suites et fonctions continues (TSPE-427, 432)                     | notion Suites récurrentes              | Cours · Applications                        |
| Continuité             | Bilan                                                             | —                                      | Bilan                                       |
| Valeurs intermédiaires | Théorème des valeurs intermédiaires (TVI, cas monotone, f(x) = k) | sous-notion valeurs intermédiaires     | Cours · Méthodes · Applications · Problèmes |
| Valeurs intermédiaires | Encadrer une solution (balayage, dichotomie)                      | sous-notion encadrement d'une solution | Applications · Algorithmes                  |
| Valeurs intermédiaires | Bilan                                                             | —                                      | Bilan                                       |

13 séries. Pas de Démonstrations (aucune [D]). Pas de Méthodes pour l'encadrement ni pour les suites
(une seule démarche). Algorithmes : dichotomie seulement (Newton, sécante : approfondissements laissés).

## Réponses de David (2026-12-02)

- Découpage validé tel quel.
- TSPE-436 (f(x + y) = f(x) + f(y)) : hors séries ; « n'a rien à faire dans [un] modèle, c'est plus
  un vrai exercice ». Le modèle publié `1c4204c4` n'est pas touché (à trancher par David s'il faut
  le dépublier ou en faire un exercice).

## Inventaire des modèles existants (prod, publiés, 2026-12-02)

| Série                                        | Modèles existants                                                    | Manque (proposition) |
| -------------------------------------------- | -------------------------------------------------------------------- | -------------------- |
| Continuité en un point · Cours               | `7ea93a82` dérivable ⇒ continue (choix)                              | ≈ 5                  |
| Continuité en un point · Méthodes            | aucun                                                                | ≈ 5                  |
| Continuité en un point · Applications        | `10393ff9` courbe, `a94acfec` par morceaux, `ec4fa70f` prolongement  | 1 (paramètre)        |
| Suites et fonctions continues · Cours        | aucun                                                                | ≈ 4                  |
| Suites et fonctions continues · Applications | `3603141b` limite de f(uₙ), `667a3618` escalier, `57063ada` ℓ = f(ℓ) | 1                    |
| TVI · Cours                                  | `c10096eb` hypothèse du TVI, `fe7f5218` cas monotone                 | ≈ 3                  |
| TVI · Méthodes                               | aucun                                                                | ≈ 5                  |
| TVI · Applications                           | `bb7dc033` équation donnée, `2491dd75` nombre de solutions           | 2                    |
| TVI · Problèmes                              | aucun                                                                | ≈ 4                  |
| Encadrer une solution · Applications         | `d3ae0f61` tableau de valeurs                                        | ≈ 3                  |
| Encadrer une solution · Algorithmes          | `641e5a83` faire tourner, `a48f550e` écrire (progression)            | 1 (nombre d'étapes)  |

Laissés : `1c4204c4` (David), `3c6d8ed7` démontrer le TVI par dichotomie (approfondissement, pas [D]),
Newton / sécante (`85a3aec6`, `f8d3aff1`, `3bc7b3c9`, `f310b803`), `87044276` Héron et `f64ab8f3`
(point fixe, chapitre Suites). Bilans : un modèle par notion, pris dans les séries. ≈ 35 à écrire.

## Journal

- 2026-12-02 : chapitre retrouvé, points relevés, découpage proposé puis validé ; inventaire ;
  composition publiée en page à cocher.
