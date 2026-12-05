# Chantier `series-1spe-suites` — séries « Je vérifie que j'ai compris », Suites (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-05, découpage validé, cartes de `cours-suites` réparties._

- **État** : découpage validé (36 séries) ; les 30 brouillons de `cours-suites` répartis dans les séries
  (§ « Cartes de cours-suites ») · **Prochaine action** : inventaire des modèles publiés (tous niveaux), qui
  peut combler une partie des manques, puis composition (validation 2) · **En attente de David** : avis sur les
  4 retouches proposées · **Pièges en cours** : les 30 cartes sont en **brouillon** ; elles seront relues et
  publiées avec le lot des modèles manquants de ce chantier (le chantier `cours-suites` s'y fond) · les cartes
  de cours (non évaluables) ne vont pas dans les Bilans (Contrôle blanc) · **Worktree / branche** : aucun.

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
