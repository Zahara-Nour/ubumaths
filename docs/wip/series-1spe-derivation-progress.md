# Chantier `series-1spe-derivation` — séries « Je vérifie que j'ai compris », La dérivation (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-11, découpage proposé._

- **État** : découpage proposé (validation 1), rien d'écrit hors de ce journal.
- **Prochaine action** : après validation, inventaire des modèles publiés (tous niveaux) série par série.
- **En attente de David** : validation du découpage (un seul chapitre tranché ; Newton et dérivabilité à confirmer).
- **Pièges en cours** : le modèle de chapitre n'a encore aucun chapitre de classe lié : les séries n'iront
  dans une classe qu'après ce lien.
- **Worktree / branche** : aucun (ouvert au premier fichier hors `docs/`, `../ubumaths-wt-series-1spe-derivation`).

## Chapitre (prod, lecture seule, 2026-12-11)

- Modèle de chapitre **« La dérivation »**, `ce84363c-18c1-43ac-a4da-fca91a9326c8`, grades `1_SPE`, créé le
  2026-12-11.
- Chapitres de classe liés (non détachés) : **0**.
- Plan : Préparation · Le cours · Les exercices · Méthodes · Résumé · Bilan. Aucune série rattachée.
- Nom court du niveau : « 1ère Spé ».
- Chapitres déjà faits en 1re spé : probabilités, suites. Pas de modèle de chapitre « Variations » à part.

## Points du programme (prod)

Tous sous la notion **Dérivation** (branche Fonctions), sauf mention.

| Sous-notion                       | Points                                                                                                                                            |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| taux de variation                 | 259 taux, 388 sécantes, 268 calculer un taux, 397 pente d'une sécante, 279 [algo] liste des pentes                                                |
| nombre dérivé                     | 260 nombre dérivé f′(a), 269 interpréter en contexte, 270 lire graphiquement                                                                      |
| tangente                          | 261 tangente, pente · 389 équation · 271 construire · 272 déterminer l'équation · 275 [D] · 288 [algo] Newton                                     |
| approximation affine              | 262 fonction affine tangente, 390 f(a + h) ≈ f(a) + f′(a)h, 273 valeur approchée                                                                  |
| dérivabilité en un point          | 267 valeur absolue en 0, 276 [D] √x non dérivable en 0                                                                                            |
| fonctions dérivées                | 263 dérivable, dérivée · 264 carré · 391 cube · 392 inverse · 393 racine · 266 xⁿ · 277, 398 [D] carré, inverse                                   |
| opérations sur les dérivées       | 265 somme, 394 produit, 395 inverse, 396 quotient, 274 calculer, 278 [D] produit                                                                  |
| variations et extremums           | 281 signe de f′ et variations, 400 fonctions constantes, 282 extrémum et tangente, 283 variations, 401 extrémums, 284 optimisation, 285 inégalité |
| position relative de deux courbes | 286                                                                                                                                               |
| notion Second degré               | 287, 402, 403 (parabole) : variations, extrémum, allure par la dérivation                                                                         |
| hors chapitre                     | 280, 399 parité (notion Généralités sur les fonctions) ; 295, 302, 405 (exponentielle)                                                            |

Démonstrations [D] du BO : équation de la tangente ; √x non dérivable en 0 ; dérivées du carré et de
l'inverse ; dérivée d'un produit. Algorithmes : liste des pentes des sécantes ; méthode de Newton.

## Découpage proposé (validation 1)

| Partie                  | Groupe                                         | Rangement                               | Types                                                                |
| ----------------------- | ---------------------------------------------- | --------------------------------------- | -------------------------------------------------------------------- |
| Nombre dérivé           | Taux de variation (sécantes)                   | sous-notion taux de variation           | Cours · Applications · Algorithmes (liste des pentes)                |
| Nombre dérivé           | Nombre dérivé                                  | sous-notion nombre dérivé               | Cours · Méthodes · Applications · Problèmes (vitesse, coût marginal) |
| Nombre dérivé           | Dérivabilité en un point (valeur absolue, √x)  | sous-notion dérivabilité en un point    | Cours · Démonstrations                                               |
| Nombre dérivé           | Tangente                                       | sous-notion tangente                    | Cours · Méthodes · Applications · Démonstrations                     |
| Nombre dérivé           | Approximation affine                           | sous-notion approximation affine        | Cours · Applications                                                 |
| Nombre dérivé           | Bilan                                          | —                                       | Bilan                                                                |
| Fonction dérivée        | Dérivées des fonctions usuelles                | sous-notion fonctions dérivées          | Cours · Applications · Démonstrations (carré, inverse)               |
| Fonction dérivée        | Opérations sur les dérivées                    | sous-notion opérations sur les dérivées | Cours · Méthodes · Applications · Démonstrations (produit)           |
| Fonction dérivée        | Bilan                                          | —                                       | Bilan                                                                |
| Variations et extremums | Variations et extremums                        | sous-notion variations et extremums     | Cours · Méthodes · Applications                                      |
| Variations et extremums | Optimisation (groupe nommé)                    | sous-notion variations et extremums     | Problèmes                                                            |
| Variations et extremums | Inégalités et position de deux courbes (nommé) | notion Dérivation                       | Méthodes · Applications                                              |
| Variations et extremums | Second degré et dérivation (nommé)             | notion Second degré                     | Applications                                                         |
| Variations et extremums | Méthode de Newton (nommé)                      | sous-notion tangente                    | Algorithmes                                                          |
| Variations et extremums | Bilan                                          | —                                       | Bilan                                                                |

33 séries. Les Démonstrations n'ont que 1 ou 2 questions (une par [D]). Pas de Méthodes là où il n'y a
qu'une démarche (taux, approximation, fonctions usuelles, second degré). Parité (280, 399) laissée : elle est
rangée sous « Généralités sur les fonctions ».

## Réponses de David (2026-12-11)

- **Un seul chapitre** : la partie Variations et extremums y est.
- Recommandations à confirmer (proposées le 2026-12-11, sans réponse encore) : **Newton** dans la partie
  Variations, comme le BO (il demande f′ calculée par les formules de la partie 2) ; **dérivabilité en un
  point** dans la partie Nombre dérivé, juste après le groupe Nombre dérivé (taux de variation, aucune formule).
