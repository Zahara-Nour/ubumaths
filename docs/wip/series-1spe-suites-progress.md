# Chantier `series-1spe-suites` — séries « Je vérifie que j'ai compris », Suites (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-05, composition proposée._

- **État** : découpage validé (36 séries) ; inventaire fait ; **composition proposée** (§ « Composition »), page
  à cocher par série publiée : https://claude.ai/artifact/Duws8KBfVZzRjRnpwnpgNs (183 fiches, verdicts dans la
  collection `verdicts`, id `sNN-<id8>`) · **En attente de David** : validation 2 (la page, ou « je valide tes
  recos ») · **Prochaine action** : lire les verdicts, puis phase 0 du lot (23 modèles à écrire + les 4 retouches)
  · **Pièges en cours** : les 30 cartes sont en **brouillon**, relues et publiées avec le lot (le chantier
  `cours-suites` s'y fond) · les cartes de cours (non évaluables) ne vont pas dans les Bilans · page générée par
  `scratchpad/compo/{composition,construire}.py` (jetable) : la liste ci-dessous fait foi · **Worktree / branche** :
  aucun.

## Chapitre (prod, lecture seule, 2026-12-05)

- Modèle de chapitre **« Modéliser un phénomène discret : les suites »**, `8a9cb8f3-8f01-467f-ae02-67f90f3bc9e1`,
  grades `1_SPE`.
- Chapitres de classe liés (non détachés) : **2** (1SPE 1, 1SPE 2).
- Plan : Préparation · Le cours · Les exercices · Méthodes · Résumé · Bilan. Aucune série rattachée.
- Nom court du niveau : « 1ère Spé ».

## Points du programme (prod)

| Rangement dans l'arbre                     | Points                                                                                                                     |
| ------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
| notion Généralités sur les suites          | 212 notations · 369 par un algorithme · 370 motifs géométriques · 435 modéliser une situation                              |
| sous-notion explicite ou par récurrence    | 211 · 368 · 375 langage naturel → algébrique · 222 / 376 motif → explicite / récurrence · 223 / 377 / 378 calcul de termes |
| sous-notion représentation graphique       | 221                                                                                                                        |
| sous-notion sens de variation              | 219                                                                                                                        |
| Limites de suites > sous-notion définition | 220 limite intuitive · 231 conjecturer une limite                                                                          |
| notion Suites arithmétiques                | 214 accroissements constants · 372 lien affine · 228 sens de variation                                                     |
| sous-notion définition (arith.)            | 213                                                                                                                        |
| sous-notion terme général (arith.)         | 371 · 224 · **232 [D]**                                                                                                    |
| sous-notion somme des termes (arith.)      | 215 · 226 · **234 [D]**                                                                                                    |
| notion Suites géométriques                 | 217 taux constant · 229 sens de variation                                                                                  |
| sous-notion définition (géom.)             | 216                                                                                                                        |
| sous-notion terme général (géom.)          | 373 · 225 · **233 [D]**                                                                                                    |
| sous-notion somme des termes (géom.)       | 218 · 227 · **235 [D]**                                                                                                    |
| notion Modèles d'évolution                 | 230 croissance linéaire · 379 croissance exponentielle · 242 emprunt (approf.)                                             |
| sous-notion seuil                          | 237 (algorithme)                                                                                                           |
| algorithmes (notion Généralités)           | 236 termes · 380 sommes · 239 Syracuse, Fibonacci                                                                          |
| approfondissements                         | 240 Hanoï · 241 / 381 carrés, cubes · 242 emprunt                                                                          |

BO : démonstrations = terme général (arith., géom.), 1 + 2 + ⋯ + n, 1 + q + ⋯ + qⁿ. Algorithmes = termes,
sommes, seuil, factorielle (aucun point dans l'arbre), Syracuse, Fibonacci.

## Découpage proposé (validation 1)

| Partie                     | Groupe (nom de groupe si besoin)                                                                  | Rangement                                  | Types                                       |
| -------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------ | ------------------------------------------- |
| Généralités sur les suites | **Modes de génération** (explicite, récurrence, algorithme, motif ; notations ; calcul de termes) | notion Généralités sur les suites          | Cours · Méthodes · Applications · Problèmes |
| Généralités sur les suites | Représentation graphique                                                                          | sous-notion représentation graphique       | Applications                                |
| Généralités sur les suites | **Sens de variation**                                                                             | sous-notion sens de variation              | Cours · Méthodes · Applications             |
| Généralités sur les suites | **Notion de limite** (intuition, conjecturer)                                                     | sous-notion définition (Limites de suites) | Cours · Applications                        |
| Généralités sur les suites | Généralités sur les suites (termes, sommes, Syracuse, Fibonacci, factorielle)                     | notion Généralités sur les suites          | Algorithmes                                 |
| Généralités sur les suites | (bilan)                                                                                           | notion Généralités sur les suites          | Bilan                                       |
| Suites arithmétiques       | **Définition et sens de variation** (213, 214, 372, 228)                                          | notion Suites arithmétiques                | Cours · Méthodes · Applications             |
| Suites arithmétiques       | Terme général                                                                                     | sous-notion terme général                  | Cours · Applications                        |
| Suites arithmétiques       | Somme des termes                                                                                  | sous-notion somme des termes               | Cours · Applications                        |
| Suites arithmétiques       | Suites arithmétiques (232, 234)                                                                   | notion Suites arithmétiques                | Démonstrations                              |
| Suites arithmétiques       | (bilan)                                                                                           | notion Suites arithmétiques                | Bilan                                       |
| Suites géométriques        | même découpage que les arithmétiques (216, 217, 229 · 373, 225 · 218, 227 · 233, 235)             | idem                                       | idem                                        |
| Modéliser une évolution    | **Arithmétique ou géométrique ?** (230, 379)                                                      | notion Modèles d'évolution                 | Cours · Méthodes · Problèmes                |
| Modéliser une évolution    | **Seuil**                                                                                         | sous-notion seuil                          | Applications · Algorithmes                  |
| Modéliser une évolution    | (bilan)                                                                                           | notion Modèles d'évolution                 | Bilan                                       |

**36 séries** (12 + 9 + 9 + 6). Méthodes : explicite ou récurrence pour calculer un terme ; signe de uₙ₊₁ − uₙ,
rapport, fonction associée pour le sens de variation ; différence ou quotient constant pour reconnaître une suite ;
arithmétique ou géométrique pour modéliser. Pas de Méthodes pour terme général, somme, graphique, seuil (une seule
démarche). La partie est écrite sur chaque série (la limite n'est pas dans la notion Généralités).

Questions :

1. **Approfondissements** (Hanoï, carrés, cubes, emprunt) : hors séries, comme pour la Continuité ?
2. **Démonstrations** : une série par partie (2 démonstrations chacune, 1 modèle publié par démonstration
   aujourd'hui → modèles à écrire pour atteindre 5) ; ou une seule série pour le chapitre, sans partie ?
3. **Cartes de cours** : les 30 brouillons de `cours-suites` sont la base des séries Cours. Faut-il finir leur
   relecture (série temporaire `501be155`) dans ce chantier ?

## Réponses de David (2026-12-05)

- « je valide tout » : découpage validé tel quel (36 séries, une série Démonstrations par partie) ;
  approfondissements hors séries.
- Les cartes de `cours-suites` : « étudie bien ces cartes pour voir celles que l'on peut utiliser / modifier
  pour le plan ». Leur relecture et leur publication passent dans ce chantier.

## Cartes de cours-suites → séries (2026-12-05)

Prod identique aux fichiers `scripts/questions/1spe-cours-suites/` (seule B11 modifiée, le 2026-11-14).
Carte = carte de cours (non évaluable, jamais en Bilan). Une même carte peut aller dans deux séries.

| Série                                                | Cartes retenues                                  | Il manque (avant inventaire)                     |
| ---------------------------------------------------- | ------------------------------------------------ | ------------------------------------------------ |
| Généralités · Modes de génération · Cours            | A1 carte, A2, A3, A4                             | 1 (motif, algorithme : aucun cours sur 369, 370) |
| Généralités · Modes de génération · Méthodes         | —                                                | 5                                                |
| Généralités · Sens de variation · Cours              | E26 carte, E28                                   | 3 (définition croissante / décroissante)         |
| Généralités · Sens de variation · Méthodes           | E27 (choisir la méthode), E29 (trouver l'erreur) | 3                                                |
| Généralités · Notion de limite · Cours               | F30, F31                                         | 3 (cartes « tend vers +∞ », « converge vers ℓ ») |
| Arithmétiques · Définition et sens · Cours           | B5 carte, B9 (v1, v4), B10, B12                  | 1                                                |
| Arithmétiques · Définition et sens · Méthodes        | B7 (étapes à ranger), B8                         | 3                                                |
| Arithmétiques · Terme général · Cours                | B6, B9 (v2, v3)                                  | 3                                                |
| Arithmétiques · Somme des termes · Cours             | D20, D22a carte, D23                             | 2                                                |
| Géométriques · Définition et sens · Cours            | C13 carte, C16, C17, C18                         | 1                                                |
| Géométriques · Définition et sens · Méthodes         | C15 (étapes à ranger), C19 (trouver l'erreur)    | 3                                                |
| Géométriques · Terme général · Cours                 | C14                                              | 4                                                |
| Géométriques · Somme des termes · Cours              | D21, D22b carte, D23                             | 2                                                |
| Modéliser · Arithmétique ou géométrique ? · Cours    | B11 (associer), C16                              | 3                                                |
| Modéliser · Arithmétique ou géométrique ? · Méthodes | —                                                | 5                                                |

Les 30 cartes servent toutes. B7, B8, C15, C19, E27, E29 sont des **Méthodes** (choisir ou ordonner une
démarche sans calcul), pas des Cours. Aucune ne sert aux Démonstrations (B7, C15 = « démontrer qu'une suite
est arithmétique », pas une démonstration du BO).

Retouches proposées (brouillons, donc sans risque) :

1. **B9 coupé en deux** : v1, v4 (définition) restent ; v2, v3 (u₁₀ − u₄ = 6r, uₙ = u₁ + nr) deviennent un
   modèle « vrai ou faux sur le terme général », pour la série Terme général.
2. **Titres des 6 Méthodes** : « Méthode : … » au lieu de « Cours : … » (le marqueur « question de cours »
   reste : CONTEXT.md y range les méthodes).
3. **C17 v1** : « est croissante » → « est **forcément** croissante » (réponse Faux : la phrase actuelle piège
   plus qu'elle n'enseigne).
4. **B11** rangée sous 1SPE-214 (accroissements constants) alors qu'elle mêle les deux types : la ranger sous
   1SPE-379 ou 1SPE-230 (modéliser) ? Sans effet sur les séries, seulement sur l'arbre.

David (2026-12-05) : « go » sur les 4 retouches recommandées (B9 coupé, titres « Méthode : … », C17 v1
« forcément », B11 rangée sous 1SPE-379). Elles se font dans le lot des modèles manquants.

## Inventaire des modèles existants (prod, publiés, 2026-12-05)

Publiés, utilisables en 1re spé (`1_SPE` dans les niveaux) sauf mention. Ids courts. Brouillons de
`cours-suites` : voir § précédent. Approfondissements (Hanoï `77a5b60b`, carrés `96d19805`, cubes `9eac8754`,
emprunt `061e83b5`) écartés.

| Série                                                 | Modèles publiés                                                                                                                                                                                                           | Manque                                   |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| Généralités · Modes · Cours                           | (A1–A4)                                                                                                                                                                                                                   | 1                                        |
| Généralités · Modes · Méthodes                        | aucun                                                                                                                                                                                                                     | 5                                        |
| Généralités · Modes · Applications                    | `7703e625` `79d69593` `1239554b` `f36ce3ff` calculer un terme, `4a51f887` termes donnés par un algorithme, `81322162` suite que génère un algorithme, `158ecaa4` exprimer le terme suivant                                | —                                        |
| Généralités · Modes · Problèmes                       | `05edc72b` motif → explicite, `41100a51` motif → récurrence, `89594aa7` motif : nombre d'éléments, `45da9678` de l'énoncé à l'expression                                                                                  | 1 (1SPE-435 : 0 modèle)                  |
| Généralités · Représentation graphique · Applications | `b2aead94` placer les premiers termes, `a430a698` lire un terme, `4f8f420a` associer formule et nuage, `baefb288` lire un terme sur l'escalier, `8d4e5302` lire premier terme et raison                                   | —                                        |
| Généralités · Sens de variation · Cours               | (E26, E28)                                                                                                                                                                                                                | 3                                        |
| Généralités · Sens de variation · Méthodes            | (E27, E29)                                                                                                                                                                                                                | 3                                        |
| Généralités · Sens de variation · Applications        | `1bbfa5f2` différence de deux termes, `ecba8a9e` signe de uₙ₊₁ − uₙ, `cdb5a1cf` quotient, `bf3e3211` conjecturer sur un nuage, `63791bb6` rang à partir duquel monotone                                                   | —                                        |
| Généralités · Notion de limite · Cours                | (F30, F31)                                                                                                                                                                                                                | 3                                        |
| Généralités · Notion de limite · Applications         | `849aabbc` conjecturer la limite, `146a7c79` comportement sur l'escalier                                                                                                                                                  | 3                                        |
| Généralités · Algorithmes                             | `47213fe6` terme en Python, `31a77ba9` valeur renvoyée (terme), `e4eaaf16` somme avec Python, `e3835833` écrire une somme, `cb9886cf` `025ad9fa` Syracuse / Fibonacci, `ff3a3a15` `1534a5f4` factorielle (1SPE-238)       | —                                        |
| Arithmétiques · Définition et sens · Cours            | (B5, B9, B10, B12)                                                                                                                                                                                                        | 1                                        |
| Arithmétiques · Définition et sens · Méthodes         | (B7, B8)                                                                                                                                                                                                                  | 3                                        |
| Arithmétiques · Définition et sens · Applications     | `d2943133` `f63408c5` `61e2ac1f` `55bb8507` reconnaître (explicite, récurrence, termes, nuage), `1315d326` `c23840b6` raison, `98c3f740` accroissement constant, `bd27e002` fonction affine, `5cb7f6ce` sens de variation | —                                        |
| Arithmétiques · Terme général · Cours                 | (B6, B9 coupé)                                                                                                                                                                                                            | 3                                        |
| Arithmétiques · Terme général · Applications          | `7247dbb0` `337d31c3` `a8b51d16` `8ed02829` calculer un terme, `373fc5b4` `65e96f31` terme général, `0af4bf32` deviner le terme général                                                                                   | — (4 « calculer un terme » : doublons ?) |
| Arithmétiques · Somme · Cours                         | (D20, D22a, D23)                                                                                                                                                                                                          | 2                                        |
| Arithmétiques · Somme · Applications                  | `44b32cad` termes consécutifs, `ef807ee9` premiers entiers                                                                                                                                                                | 3                                        |
| Arithmétiques · Démonstrations                        | `a81c4c9f` terme général, `5fbb9a04` 1 + 2 + ⋯ + n                                                                                                                                                                        | 3                                        |
| Géométriques · Définition et sens · Cours             | (C13, C16, C17, C18)                                                                                                                                                                                                      | 1                                        |
| Géométriques · Définition et sens · Méthodes          | (C15, C19)                                                                                                                                                                                                                | 3                                        |
| Géométriques · Définition et sens · Applications      | `84114cb2` `cea65372` `fcf1057e` `d1010214` reconnaître, `85afd455` `349e1be5` raison, `b6753dff` taux constant, `5042401b` `2938b16b` sens de variation, `8b59ca4b` évolution répétée (2de + 1re spé)                    | —                                        |
| Géométriques · Terme général · Cours                  | (C14)                                                                                                                                                                                                                     | 4                                        |
| Géométriques · Terme général · Applications           | `ab4d55f7` `279cf28f` `727fb88a` `cf51cb93` calculer un terme, `eca755e6` `e67b1cbd` terme général, `95c38330` `fc921674` deviner                                                                                         | —                                        |
| Géométriques · Somme · Cours                          | (D21, D22b, D23)                                                                                                                                                                                                          | 2                                        |
| Géométriques · Somme · Applications                   | `b72fae4a` termes consécutifs, `e7cfe442` 1 + q + ⋯ + qⁿ                                                                                                                                                                  | 3                                        |
| Géométriques · Démonstrations                         | `acaeb02a` terme général, `b554a47f` 1 + q + ⋯ + qⁿ                                                                                                                                                                       | 3                                        |
| Modéliser · Arith. ou géom. · Cours                   | (B11, C16)                                                                                                                                                                                                                | 3                                        |
| Modéliser · Arith. ou géom. · Méthodes                | aucun                                                                                                                                                                                                                     | 5                                        |
| Modéliser · Arith. ou géom. · Problèmes               | `aeb1389d` évolution en % et suite géométrique, `f3100c29` `70e682f9` `c90fa022` intérêts simples ou composés, `103cf8d9` `27d77564` valeur d'un placement, `d2067413` arith. ou géom. sur un nuage                       | —                                        |
| Modéliser · Seuil · Applications                      | `eb9517ed` seuil arith. par le calcul, `0b686e01` seuil géom. avec un tableau                                                                                                                                             | 3 (1 avec la 1re gén.)                   |
| Modéliser · Seuil · Algorithmes                       | `44196bc2` écrire un algorithme de seuil, `19961e67` valeur renvoyée (seuil)                                                                                                                                              | 3                                        |

Hors 1re spé, candidats : **1re gén.** `7314d829` seuil exponentiel par le calcul, `1a82af47` seuil sur un graphique ;
**1re techno** `0e64a8b0`, `28d1c03e` « Cours : sens de variation d'une suite arithmétique / géométrique » (doublons
probables de B10, C17, C18) ; **2de** `e12e58cb` `d98aa53a` trouver le coefficient multiplicateur (déjà couvert par C16).

**Bilan** : Applications, Problèmes et Algorithmes des Généralités sont couverts. À écrire, environ **60 modèles** :
~21 Cours, 19 Méthodes, 12 Applications (limite, sommes, seuil), 6 Démonstrations, 3 Algorithmes (seuil), 1 Problème.

David (2026-12-05) : « je valide tout » → `niveauxAcceptes` : **1_GEN** pour `7314d829` et `1a82af47` (seuil) ;
1re techno et 2de non.

## Démonstrations : 2 modèles par partie (question à David, 2026-12-05)

Chaque partie n'a que 2 démonstrations au BO, donc 2 modèles publiés (`a81c4c9f`, `5fbb9a04` ; `acaeb02a`,
`b554a47f`), et chacun a **4 variations** (étapes à compléter, étapes à ranger). Le tirage d'une série répartit
les variations à parts égales sans répéter une question (`src/lib/questions/series-draw.ts`). Recommandation :
`quantity: 3` sur chaque modèle → 6 questions, 3 variations différentes de chaque démonstration, **aucun modèle à
écrire** (au lieu de 6). Écart au gabarit du skill (`quantity: 1`), d'où la question.

## Plus de minimum par série (David, 2026-12-05)

« d'où vient cette contrainte d'au moins 5 questions par série ? c'est contre-productif : ça nous force à remplir
avec des questions qui risquent d'être inintéressantes. il faut aussi étudier les différentes variations des
questions si on veut vraiment meubler. » La règle « 5 à 10 questions » venait du journal `bilan-chapitre`
(2026-12-01), reprise dans le skill et appliquée ici comme un minimum. Désormais : pas de minimum (skill mis à jour). Les colonnes « Manque » ci-dessus comptaient pour atteindre 5 : **elles ne valent plus**. À la
composition, chaque série dit ce que ses modèles et leurs variations vérifient, et on n'écrit que ce qui manque
vraiment au BO (une notion sans aucune question). Démonstrations : 2 modèles par partie, `quantity` à fixer selon
les variations.

Précision de David (2026-12-05) : « 10 est un ordre de grandeur, pour ne pas avoir une série trop longue, mais pas
une limite absolue » ; quelques cartes de plus bien choisies valent mieux qu'un arrêt à 10.

## Composition (validation 2, proposée le 2026-12-05)

Page à cocher par série : https://claude.ai/artifact/Duws8KBfVZzRjRnpwnpgNs (export de la prod en lecture seule,
`page-a-cocher.ts`, puis rangement par série). `× n` = `quantity` (variations différentes au tirage). **282
questions, 23 modèles à écrire** (contre ~60 avant l'abandon du minimum). Écrits ici : les retenus, les écartés et
les manques.

| #   | Série                                                 | Modèles (× quantité)                                                                                                                                                                              | À écrire                                                                                                                 |
| --- | ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| 1   | Généralités · Modes · Cours                           | A1 carte ×1, A2 ×2, A3 ×3, A4 ×3 (9)                                                                                                                                                              | —                                                                                                                        |
| 2   | Généralités · Modes · Méthodes                        | —                                                                                                                                                                                                 | 3 : terme lointain (explicite / proche en proche), énoncé → récurrence ou explicite, motif (étapes)                      |
| 3   | Généralités · Modes · Applications                    | `7703e625` ×2, `1239554b` ×2, `f36ce3ff`, `158ecaa4` ×2, `4a51f887`, `81322162` ×2 (10) ; **écarté `79d69593`** (u₁, contenu dans u₂)                                                             | —                                                                                                                        |
| 4   | Généralités · Modes · Problèmes                       | `89594aa7`, `05edc72b` ×2, `41100a51` ×2, `45da9678` ×4 (9)                                                                                                                                       | — (1SPE-435 couvert par `45da9678` : tag à ajouter ?)                                                                    |
| 5   | Généralités · Représentation graphique · Applications | `b2aead94` ×2, `a430a698` ×2, `4f8f420a` ×2, `baefb288` ×2, `8d4e5302` (9)                                                                                                                        | —                                                                                                                        |
| 6   | Généralités · Sens de variation · Cours               | E26 carte, E28 ×4                                                                                                                                                                                 | 1 : définition croissante / décroissante                                                                                 |
| 7   | Généralités · Sens de variation · Méthodes            | E27 ×3, E29 ×2                                                                                                                                                                                    | 1 : étapes à ranger (différence, quotient)                                                                               |
| 8   | Généralités · Sens de variation · Applications        | `1bbfa5f2` ×2, `ecba8a9e` ×2, `cdb5a1cf` ×2, `bf3e3211`, `63791bb6`                                                                                                                               | 1 : par la fonction associée                                                                                             |
| 9   | Généralités · Notion de limite · Cours                | F30 ×3, F31 ×4                                                                                                                                                                                    | 1 carte : « tend vers +∞ », « converge vers ℓ »                                                                          |
| 10  | Généralités · Notion de limite · Applications         | `849aabbc` ×4, `146a7c79` ×2                                                                                                                                                                      | 1 : conjecturer sur un tableau ou un nuage (231)                                                                         |
| 11  | Généralités · Algorithmes                             | `31a77ba9`, `47213fe6`, `e4eaaf16`, `e3835833`, `025ad9fa`, `cb9886cf`, `ff3a3a15`, `1534a5f4` (8, paires lire → écrire)                                                                          | —                                                                                                                        |
| 12  | Généralités · Bilan                                   | 19 modèles ×1 (sans carte, sans Python à écrire)                                                                                                                                                  | + modèles neufs évaluables                                                                                               |
| 13  | Arithmétiques · Définition et sens · Cours            | B5 carte, B9 (v1, v4) ×2, B10 ×3, B12 ×3 (9)                                                                                                                                                      | —                                                                                                                        |
| 14  | Arithmétiques · Définition et sens · Méthodes         | B7 ×2, B8 ×3                                                                                                                                                                                      | 1 : montrer qu'une suite n'est PAS arithmétique (contre-exemple)                                                         |
| 15  | Arithmétiques · Définition et sens · Applications     | `d2943133`, `f63408c5`, `61e2ac1f`, `55bb8507`, `1315d326`, `c23840b6`, `98c3f740`, `bd27e002`, `5cb7f6ce` ×2 (10)                                                                                | —                                                                                                                        |
| 16  | Arithmétiques · Terme général · Cours                 | B6 ×3, B9b (coupe de B9, v2, v3) ×2                                                                                                                                                               | 1 carte : formule du terme général                                                                                       |
| 17  | Arithmétiques · Terme général · Applications          | `a8b51d16` ×2, `65e96f31` ×2, `373fc5b4` ×2, `0af4bf32` (7) ; **écartés `7247dbb0`, `337d31c3`** (terme suivant / précédent = définition), **`8ed02829`** (terme proche, contenu dans `a8b51d16`) | —                                                                                                                        |
| 18  | Arithmétiques · Somme · Cours                         | D20 ×2, D22a carte, D23 ×2                                                                                                                                                                        | 1 : formule de la somme, à compléter                                                                                     |
| 19  | Arithmétiques · Somme · Applications                  | `44b32cad` ×4, `ef807ee9` ×2                                                                                                                                                                      | 1 : somme en situation                                                                                                   |
| 20  | Arithmétiques · Démonstrations                        | `a81c4c9f` ×4, `5fbb9a04` ×4 (les démonstrations entières)                                                                                                                                        | —                                                                                                                        |
| 21  | Arithmétiques · Bilan                                 | 21 modèles ×1                                                                                                                                                                                     | + modèles neufs évaluables                                                                                               |
| 22  | Géométriques · Définition et sens · Cours             | C13 carte, C17 ×3, C18 ×2, C16 ×2 (8)                                                                                                                                                             | —                                                                                                                        |
| 23  | Géométriques · Définition et sens · Méthodes          | C15 ×2, C19 ×2                                                                                                                                                                                    | 1 : montrer qu'une suite n'est PAS géométrique                                                                           |
| 24  | Géométriques · Définition et sens · Applications      | `84114cb2`, `cea65372`, `fcf1057e`, `d1010214`, `85afd455`, `349e1be5`, `b6753dff`, `5042401b`, `2938b16b` (9) ; **écarté `8b59ca4b`** (évolution répétée, 2de : `b6753dff` v3, v4)               | —                                                                                                                        |
| 25  | Géométriques · Terme général · Cours                  | C14 ×3                                                                                                                                                                                            | 2 : carte formule ; vrai ou faux (pendant de B9b)                                                                        |
| 26  | Géométriques · Terme général · Applications           | `727fb88a` ×2, `cf51cb93` ×2, `e67b1cbd` ×2, `eca755e6` ×2, `fc921674`, `95c38330` (10) ; **écartés `ab4d55f7`, `279cf28f`**                                                                      | —                                                                                                                        |
| 27  | Géométriques · Somme · Cours                          | D21 ×2, D22b carte, D23 ×2                                                                                                                                                                        | 1 : formule de la somme, à compléter                                                                                     |
| 28  | Géométriques · Somme · Applications                   | `b72fae4a` ×4, `e7cfe442` ×2                                                                                                                                                                      | 1 : somme en situation                                                                                                   |
| 29  | Géométriques · Démonstrations                         | `acaeb02a` ×4, `b554a47f` ×4                                                                                                                                                                      | —                                                                                                                        |
| 30  | Géométriques · Bilan                                  | 21 modèles ×1                                                                                                                                                                                     | + modèles neufs évaluables                                                                                               |
| 31  | Modéliser · Arith. ou géom. · Cours                   | B11 ×2, C16 ×3                                                                                                                                                                                    | 2 : croissance linéaire / exponentielle (choix) ; carte accroissement / taux constant                                    |
| 32  | Modéliser · Arith. ou géom. · Méthodes                | —                                                                                                                                                                                                 | 3 : différences ou quotients sur un tableau ; étapes pour modéliser ; seuil par le calcul ou par un tableau / algorithme |
| 33  | Modéliser · Arith. ou géom. · Problèmes               | `aeb1389d` ×2, `c90fa022` ×2, `103cf8d9`, `27d77564`, `d2067413` ; **écartés `f3100c29`, `70e682f9`** (mêmes placements que `c90fa022`, qui demande la nature)                                    | 1 : comparer +a € par an et +t % par an                                                                                  |
| 34  | Modéliser · Seuil · Applications                      | `eb9517ed` ×2, `0b686e01` ×2, `7314d829` ×2, `1a82af47` ×2 (1_GEN accepté)                                                                                                                        | —                                                                                                                        |
| 35  | Modéliser · Seuil · Algorithmes                       | `19961e67` ×3, `44196bc2` ×2                                                                                                                                                                      | —                                                                                                                        |
| 36  | Modéliser · Bilan                                     | 12 modèles ×1                                                                                                                                                                                     | + modèles neufs évaluables                                                                                               |

Démonstrations : `quantity: 4` (les 4 variations = la démonstration entière), au lieu de 3 proposé plus haut.
