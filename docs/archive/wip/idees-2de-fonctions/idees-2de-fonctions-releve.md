# Relevé « Fonctions » de Seconde (2026-11-29)

Chantier [`idees-2de-fonctions`](idees-2de-fonctions-progress.md). Il porte sur les 38 exercices 2F de l’autre
plateforme (2F13 à 2F42, sans les `-old`). 2F21-11 n’est qu’un relais vers 3F20-2, un exercice de 3e, lu lui aussi. Ils ont été
lus dans la copie locale par trois agents (notes brutes : [`idees-2de-fonctions/`](idees-2de-fonctions/)), puis
comparés à nos modèles de prod (MCP, lecture seule). J'ai relu en prod les variations des modèles dont le verdict
n'était tiré que du titre ; les verdicts ci-dessous sont ceux d'après cette relecture.

Bornes : [`bornes/lycee/2de.md`](../systeme/programmes/bornes/lycee/2de.md). Trois décisions comptent ici :

- **l2-2** : racine carrée et cube servent seulement à résoudre f(x) = k et f(x) < k. Ailleurs, les fonctions
  de référence sont les affines, la valeur absolue, le carré et l'inverse.
- **l2-1** : avec la valeur absolue, seulement |x| = k et |x| < k.
- Pas de second degré général.

## Ce que la relecture en prod a changé

- **9723b1e4** (ensemble de définition d'un quotient) a déjà un dénominateur produit (v3 : (x − p)(x − q)). Il
  manque seulement x² − a², x² + a² et le polynôme (ℝ).
- **0f673c27**, **95ee57c8** et **7f82d15a** sont tagués sur un point de Seconde (2-328, 2-448, 2-349), mais ils
  n'ont que les niveaux de 1re : la Seconde ne les voit pas. Il suffit de leur ajouter le niveau 2.
  **5397c20f** (signe lu sur une courbe) n'a que des points de 1re, et le BO de 2de n'a pas de point « signe
  lu sur une courbe ».
- **08c059b8** : les quatre sens sont tirés (`s = 0..3`), mais k ∈ {1, 4, 9}, des carrés parfaits seulement.
  **bcfbf5f8** : `w` tire « sur la courbe » ou « décalé de ±1 à ±3 » ; l'abscisse est toujours entière.
- **37f39db3** et **2a249385** : k est toujours construit pour avoir des solutions (r² + c). Il n'y a ni ∅, ni
  ±√k avec k non carré.
- **0d43f797** (3e) a les coefficients fractionnaires a/c, mais pas de √. **9414e0a3** (3e) a déjà c(ax + b) et
  ax + b + cx ; il manque ax + b + c et (ax + b)/c.
- **8725107f** (3e, 2de) n'a que des pentes entières. **b213f446** (3e) n'a ni a = 0 ni dénominateur 3.
- **7c0ee046** ne fait que choisir « croissante / décroissante » : il n'a pas de tableau sur [c ; d].
- Le bloc `variation` sait faire la double barre (`||`) et les limites infinies : 2F40-1 (valeur interdite) ne
  demande pas d'outil.

## Les exercices

| Id      | Ce qu'on demande (plages lues dans le code)                                                                                       | Forme chez eux               | Nos modèles                                                | Verdict                                                       | Fiche                                            |
| ------- | --------------------------------------------------------------------------------------------------------------------------------- | ---------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------ |
| 2F13-5  | Images ou antécédents par une affine, un degré 2, a/x + b, a/(x + b) + c ; antécédents de ax² + c avec 0, 1 ou 2 solutions, ±√n   | saisie, liste « ; » ou ∅     | 7c7b7593 (3e), d49de3f3, 37f39db3, ddc60d24                | 🟡 a/x + b, ∅ et ±√n manquent                                 | V3, V4                                           |
| 2F13-6  | f(n + 1), f(an + b) pour f affine ou du second degré, à développer et réduire                                                     | expression réduite en n      | aucun                                                      | ❌ (prépare les suites)                                       | N4                                               |
| 2F15-1  | Ensemble de définition lu sur une courbe : [a ; b], extrémité ouverte, asymptote verticale (réunion), demi-droite (borne infinie) | QCM à distracteurs           | 345beb60 (3 var. : intervalles bornés)                     | 🟡 borne infinie et réunion manquent                          | V2                                               |
| 2F15-2  | Ensemble de définition : polynôme, dénominateur affine, produit, x² − a², x² + a²                                                 | réunion d'intervalles        | 9723b1e4 (affine, produit)                                 | 🟡 x² − a², x² + a², polynôme                                 | V1                                               |
| 2F21-1  | Reconnaître une affine (9 formes, dont √c·x et c(ax + b))                                                                         | Oui / Non / Je ne sais pas   | 0d43f797 (3e, 9 var.), 1c5bce2c                            | ✅                                                            | R                                                |
| 2F21-2  | Coefficient directeur et ordonnée à l'origine, 12 formes (à réduire, fractions, √)                                                | deux cases                   | 9414e0a3 (3e, 6 var.), 09f0c9ec, ae0ad163                  | 🟡 ax + b + c et (ax + b)/c                                   | V14                                              |
| 2F21-3  | Représenter une affine, a ∈ [−4 ; 4] (0 compris) ou p/d, d ≤ 5                                                                    | tracé de droite              | b213f446 (3e)                                              | 🟡 a = 0, dénominateur 3                                      | V15                                              |
| 2F21-4  | Expression d'une affine lue sur sa droite (pente jusqu'à /5)                                                                      | f(x) = …                     | 51a8db37 (3e, /2)                                          | ✅                                                            | R                                                |
| 2F21-5  | Affine connaissant deux images (pente entière ou rationnelle), ou deux points A, B                                                | f(x) = …                     | 8725107f (pentes entières)                                 | 🟡 pente fractionnaire, énoncé « deux points »                | V13                                              |
| 2F21-6  | Sens de variation d'une affine ; tableau sur [c ; d] avec les images aux bornes                                                   | QCM ; tableau                | 7c0ee046 (8 var., choix)                                   | 🟡 le tableau sur [c ; d]                                     | V12                                              |
| 2F21-7  | Tableau de signes d'une affine (racine fractionnaire possible)                                                                    | tableau à compléter          | 0f673c27 (1re seulement), bba95c2d                         | 🟡 0f673c27 n'a pas le niveau 2                               | G1                                               |
| 2F21-8  | Sens de variation déduit d'un tableau de signes ; comparer deux images                                                            | rédaction                    | 6670b161, 4f887f53                                         | ✅ pour ce qui se corrige                                     | R                                                |
| 2F21-9  | Une affine : images, antécédents, tableau de signes, la bonne droite parmi 4                                                      | composite                    | 15ddcc75, d49de3f3, 0f673c27, 27ac630c (brouillon 3e)      | 🟡 couvert par morceaux                                       | G1, R                                            |
| 2F21-10 | Cinq situations à rédiger (justifier, f(a) × f(b), tableau justifié)                                                              | papier                       | 8725107f, b213f446, bba95c2d                               | 🟡 la rédaction ne se corrige pas                             | R                                                |
| 2F21-11 | Relais de 3F20-2 : image, antécédent, expression par expression, valeurs ou graphique (affine ou linéaire)                        | saisie                       | 15ddcc75, d49de3f3, 8725107f, 51a8db37, cc88ebd3, 17809937 | ✅                                                            | R                                                |
| 2F22-1  | Image par carré, inverse, valeur absolue (cube, racine en option) ; inverse d'un décimal (1/0,25)                                 | saisie                       | 602bd8d7, b44e582b, 1048e462                               | 🟡 inverse d'un décimal                                       | V17                                              |
| 2F22-3  | Quelle courbe représente f ?                                                                                                      | 4 courbes                    | 1048e462, 602bd8d7, b44e582b (v1)                          | ✅ (cube et racine : l2-2)                                    | R                                                |
| 2F22-4  | Quelle expression pour cette courbe ?                                                                                             | 4 expressions                | 5eec6d7d (brouillon : carré, valeur absolue)               | 🟡 inverse absent                                             | V16                                              |
| 2F22-5  | Quel tableau de variations (carré,                                                                                                | x                            | , inverse ; cube, racine)                                  | 4 tableaux                                                    | a1cd5403, 752c6c5e                               | 🟡 inverse absent                                 | V17 |
| 2F22-6  | Comparer f(x₁) et f(x₂) sans calcul : affine, carré, inverse,                                                                     | x                            | ; valeurs très proches (3,142² et 3,14²)                   | listes déroulantes                                            | 4f887f53 (6 var., dixièmes)                      | 🟡 affine, nombres proches, écriture « a² et b² » | V11 |
| 2F23-1  | f(x) = k, directe ou indirecte, k < 0, k = 0, k non carré                                                                         | ensemble                     | 2a249385, 37f39db3, 05e8453d, e7b37987, 62b99aa7, 419887ff | 🟡 ∅ et ±√k absents ; a                                       | x                                                | + b = c hors bornes (l2-1)                        | V3  |
| 2F23-2  | Résoudre graphiquement x² < a (4 sens), 1/x,                                                                                      | x                            | , √x, x³                                                   | intervalle                                                    | 08c059b8, cbf00ce7, 2d4c0b35, a371b402, 52e58bd6 | 🟡 x² < k avec k non carré                        | V6  |
| 2F30-1  | A appartient-il à la courbe ? affine, degré 2, a/x + b ; abscisse entière ou fractionnaire                                        | rédaction                    | bcfbf5f8 (abscisse entière), 7c07749c (3e)                 | 🟡 abscisse fractionnaire, a/x + b                            | V5                                               |
| 2F30-2  | Ordonnée d'un point d'abscisse donnée, abscisses d'un point d'ordonnée donnée (affine, degré 2, ax² + c, a/x + b)                 | liste « ; » ou ∅             | ddc60d24 (3 var.)                                          | 🟡 a/x + b dans les deux sens                                 | V4                                               |
| 2F30-3  | Six lectures sur une courbe : min, max, image, plus petit / plus grand antécédent, nombre d'antécédents                           | saisie, tolérance de lecture | 39154ac5, cc88ebd3, 17809937                               | 🟡 nombre d'antécédents                                       | V7                                               |
| 2F31-1  | Modéliser une situation (12 contextes) : expression, image, équation, interprétation                                              | rédaction                    | aucun en 2de (2-495 sans modèle)                           | ❌                                                            | N3                                               |
| 2F32-1  | Nombre de solutions de f(x) = k ; ensemble solution (∅ possible) ; trouver un k qui donne n solutions                             | trois cases                  | 17809937 (ensemble seulement)                              | 🟡 nombre de solutions, ∅ ; « trouver un k » demande un outil | V7, O1                                           |
| 2F32-2  | f(x) = g(x) ou f(x) < g(x), 9 couples (constante, affine, degré 2, degré 3)                                                       | ensemble, réunion            | 406fd9a8 (1 var.), 7efd2e76 (2 var.) : parabole et droite  | 🟡 deux droites, constante                                    | V8                                               |
| 2F32-3  | Tableau de signes lu sur une courbe                                                                                               | Oui / Non sur un tableau     | 5397c20f (1re seulement)                                   | ❌ en 2de, pas de point                                       | R                                                |
| 2F32-4  | f(x) = k puis f(x) ⋄ k sur la même courbe                                                                                         | ensemble, réunion            | 17809937, 95ee57c8 (1re seulement)                         | 🟡 95ee57c8 n'a pas le niveau 2                               | G1                                               |
| 2F33-1  | Formes d'un polynôme du second degré, choisir la forme adaptée                                                                    | rédaction                    | 45e47034, f900ea05… (1re)                                  | ❌ hors bornes (second degré)                                 | R                                                |
| 2F40-1  | Tableau de variations lu sur une courbe (borné, ±∞, sur ℝ, valeur interdite)                                                      | papier                       | 7f82d15a (1re seulement), 3810a06c                         | 🟡 7f82d15a n'a pas le niveau 2                               | G1                                               |
| 2F41-1  | Comparer a² et b², 1/a et 1/b (fractions, décimaux proches), cube, racine                                                         | papier                       | 4f887f53                                                   | 🟡 comme 2F22-6                                               | V11                                              |
| 2F41-2  | « Si 2 < x < 5 alors … < x² < … » : carré (5 cas), inverse, racine, cube                                                          | trous et symboles            | aucun                                                      | ❌ (carré dans les bornes ; racine et cube non, l2-2)         | N2                                               |
| 2F41-3  | Comparer deux images avec un tableau de variations : même intervalle, encadrements disjoints, ou « on ne peut pas savoir »        | QCM à 3 choix                | aucun                                                      | ❌                                                            | N1                                               |
| 2F41-4  | Encadrer (mx + p)², 1/(mx + p), √(mx + p) par étapes                                                                              | cascade de 6 cases           | aucun                                                      | ❌ déborde (chaîne d'encadrements, racine)                    | R                                                |
| 2F42-1  | Max, min et leurs abscisses sur une courbe à plusieurs extremums                                                                  | 4 cases                      | 39154ac5 (parabole seulement)                              | 🟡 extremum local qui n'est pas global, extremum au bord      | V9                                               |
| 2F42-2  | Extremums lus sur un tableau ; encadrer f(x) sur un sous-intervalle                                                               | papier                       | e372112e, 9e35f8ba                                         | 🟡 l'encadrement m ⩽ f(x) ⩽ M                                 | V10                                              |

## Décompte

38 exercices 2F relevés (3F20-2 lu au travers de 2F21-11) : ✅ 5 · 🟡 26 · ❌ 7.

## Ce que leur format fait et pas le nôtre

- **« Donne une valeur de k qui convient »** (2F32-1 c) : la réponse est juste si elle a une propriété (f(x) = k a
  exactement n solutions), pas si elle égale une valeur. Chez nous, une case attend une valeur, à une tolérance
  près. Si les k qui conviennent forment un seul intervalle ouvert, on pourrait tricher avec la tolérance, mais
  ce n'est pas propre. Outil O1, à ajouter à `outils-manquants.md`.
- **Mélange d'une série** : plusieurs questions sur la même fonction (2F21-9, 2F30-3). Chez nous, un modèle donne
  une question ; on ne le reprend pas.
- **Correction animée** sur le graphique (2F32-2) : pas chez nous. Elle ne manque pas : notre corrigé trace déjà
  la droite y = k et les solutions.
- **Lecture approchée** (2F30-3) : la tolérance de lecture existe chez nous (`precision: tolerance`) ; ce n'est
  pas un outil manquant.
