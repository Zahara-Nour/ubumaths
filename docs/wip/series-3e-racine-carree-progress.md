# Chantier `series-3e-racine-carree` — séries « Je vérifie que j'ai compris », Racine carrée et fonction carré (3e)

## Reprendre ici

_Mis à jour le 2026-12-15 : découpage et composition proposés._

- **État** : découpage et composition publiés sur une seule page (validations 1 et 2) · **Prochaine action** : réponse
  de David, puis phase 0 du lot (13 modèles neufs, 11 publiés à compléter) · **En attente de David** : « oui » ou
  remarques sur la page et les 5 questions · **Pièges en cours** : aucun · **Worktree / branche** : aucun (ouvert au
  premier fichier hors `docs/`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Résoudre x² = a : racine carrée et fonction carré »**, `4cdc72a5-0938-48ea-93f0-d570232dfb8b`,
  grades `3`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 5 points reliés :

| Point | Contenu                                           | Nœud                            | Notion (parent)                                |
| ----- | ------------------------------------------------- | ------------------------------- | ---------------------------------------------- |
| 3-008 | Résoudre analytiquement x² = a                    | x² = a `56e495a5`               | Équations : produit et quotient (Algèbre)      |
| 3-053 | Résoudre graphiquement x² = a                     | x² = k, x² < k `b43e40ab`       | Fonction carré `fef2a93e` (Fonctions)          |
| 3-009 | Résoudre des problèmes utilisant la racine carrée | techniques de calcul `3a66f13e` | Racines carrées : calculs (Nombres et calculs) |
| 3-046 | Représenter la fonction carré                     | définition et courbe `9f59bc2b` | Fonction carré                                 |
| 3-049 | Utiliser une boucle conditionnelle                | boucle non bornée `04da83a6`    | Boucles                                        |

- BO (3-nombres.md, « Racine carrée ») : automatisme « carrés des entiers de 0 à 12 » (sans point) ; prolongements :
  parabole et foyer, **algorithmes d'extraction de racines carrées** (→ série Algorithmes).
- « x² = a » (Algèbre) et « techniques de calcul » (Nombres et calculs) n'ont **aucun nœud commun** (deux racines).

## Inventaire (prod, publiés, 2026-12-15)

`question:specs` lancé sur chacun (tous verts ; avertissements d'erreurs prévues ci-dessous, variations depuis 0).

| Modèle     | Niv. | Var. | Point | Contenu                                    | Sans erreur prévue |
| ---------- | ---- | ---- | ----- | ------------------------------------------ | ------------------ |
| `3806ee3d` | 3    | 5    | 3-008 | Résoudre x² = a (`S = {…}`)                | v0 à v4            |
| `70449b92` | 3    | 4    | 3-009 | Côté d'un carré d'aire donnée              | v0 à v3            |
| `d9eb247d` | 3    | 3    | 3-009 | Agrandir une aire, rayon d'un disque       | v2                 |
| `b14419e7` | 3    | 3    | 3-009 | Échelle, écran (Pythagore)                 | v1, v2             |
| `9fa43ab4` | 3    | 3    | 3-009 | Droite et cercle (corde)                   | —                  |
| `7407f328` | 3    | 3    | 3-046 | Courbe, tableau, point sur la courbe       | v1                 |
| `8cb2cdfd` | 3    | 3    | 3-053 | x² = a graphiquement                       | v0 (2 cases), v1   |
| `4ce8eb3c` | 3    | 7    | 3-049 | Boucle « répéter jusqu'à » (faire tourner) | v0 à v3            |
| `ee87b7b1` | 3    | 3    | 3-049 | Boucle en blocs (écrire)                   | — (bloc `calcul`)  |
| `be35cd63` | 5    | 1    | 5-029 | Carrés de 0 à 12                           | v0                 |
| `99f5a54a` | 4    | 1    | 4-019 | √ d'un carré parfait                       | v0                 |
| `ce6c3465` | 4    | 2    | 4-019 | (√a)², √a × √a                             | v0, v1             |
| `ee4e4979` | 4    | 8    | 4-019 | Une racine existe-t-elle ? (choix)         | —                  |
| `207d451a` | 4    | 3    | 4-020 | Encadrer √n                                | v0, v1             |

Aucun Cours ni Méthode de 3e. Aucun modèle de ces notions rangé sous un autre chapitre. Écartés : `4df558f0`, `8919c37b`
(4e, doubles), `f702d75c`, `8def23f0` (chapitres 8 et 4), modèles de 2de (`ac9579d6`, `0d18da49`, `37f39db3`…).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-3e-racine-carree-composition.py`](questions/series-3e-racine-carree-composition.py).
Page unique : https://claude.ai/artifact/28gpppuzN87xAcTkMVokwU

| Partie                | Groupe                      | Notion               | Types                           |
| --------------------- | --------------------------- | -------------------- | ------------------------------- |
| Équation x² = a       | Résoudre x² = a             | x² = a               | Cours · Méthodes · Applications |
| Équation x² = a       | Racine carrée en situation  | techniques de calcul | Méthodes · Problèmes            |
| Équation x² = a       | —                           | x² = a (question 2)  | Bilan                           |
| Fonction carré        | La fonction carré           | définition et courbe | Cours · Applications            |
| Fonction carré        | Résoudre graphiquement      | x² = k, x² < k       | Méthodes · Applications         |
| Fonction carré        | —                           | Fonction carré       | Bilan                           |
| Boucle conditionnelle | Approcher une racine carrée | boucle non bornée    | Algorithmes                     |

12 séries du bloc + 1 de Préparation (« Carrés et racines carrées », niveaux 4 et 5) : 62 questions et 2 cartes
(`--total` du script). **13 modèles à écrire** : C1–C5 (2 cartes), M1–M4, P1, A1, ALG1, ALG2. **11 publiés à
compléter** (erreurs prévues) : voir `COMPLETER` dans le script.

### Questions posées à David

1. Trois parties et leurs groupes, rangements ci-dessus, Algorithmes sans bilan ? Recommandation : oui.
2. Bilan de « Équation x² = a » sous « x² = a » (aucun nœud commun à ses deux groupes) ? Recommandation : oui.
3. `3806ee3d` répond `S = {…}` (forme du lycée) : le garder tel quel, erreurs prévues dans cette forme, et signaler
   la question au chantier `corrections-modeles` ? Recommandation : oui.
4. Préparation en une série (6 q.), `niveauxPreparation` `["4", "5"]`, erreurs prévues de ses modèles dans le lot ;
   `niveauxAcceptes` vide ? Recommandation : oui.
5. Pas de « Pour aller plus loin » ; le balayage de √a en Algorithmes ? Recommandation : oui.

## Journal

- 2026-12-15 : chapitre retrouvé (5 points), 14 modèles exportés et lus variation par variation, `question:specs` sur
  chacun ; découpage et composition publiés sur une seule page.
