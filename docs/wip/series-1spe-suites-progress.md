# Chantier `series-1spe-suites` — séries « Je vérifie que j'ai compris », Suites (1re spé)

## Reprendre ici

_Mis à jour le 2026-12-05, découpage proposé._

- **État** : découpage proposé (validation 1), rien d'autre · **Prochaine action** : après validation,
  inventaire des modèles publiés (tous niveaux) · **En attente de David** : validation du découpage, 3 questions
  ci-dessous · **Pièges en cours** : les 30 cartes « Cours : … » du chantier
  [`cours-suites`](cours-suites-progress.md) sont encore en **brouillon** (relecture en attente) : les séries Cours
  en dépendent · **Worktree / branche** : aucun (journal sur `main`).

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
