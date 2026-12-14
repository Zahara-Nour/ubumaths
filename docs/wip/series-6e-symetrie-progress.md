# Chantier `series-6e-symetrie` — séries « Je vérifie que j'ai compris », médiatrice et symétrie axiale (6e)

## Reprendre ici

_Mis à jour le 2026-12-14, composition proposée._

- **État** : découpage et composition proposés (page à cocher publiée) · **Prochaine action** : réponse de David aux
  3 questions ci-dessous, puis phase 0 du lot (20 modèles neufs) et des erreurs prévues (3 cases) · **En attente de
  David** : validation de la composition · **Pièges en cours** : 0 chapitre de classe lié (séries publiées nulle part
  tant qu'une classe n'est pas liée) · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Construire en miroir : médiatrice et symétrie axiale »**,
  `83723d23-7e58-4882-905b-e78916866a9a`, grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Six sections, dont « Préparation ». Nom court du niveau : « 6e ».
- 5 points reliés : 6-165 (définition de la médiatrice), 6-166 (propriété caractéristique), 6-167 (problèmes avec la
  médiatrice), 6-179 (définition du symétrique d'un point), 6-180 (propriétés de la symétrie axiale, constructions).
- Arbre : 6-165 à 6-167 → « Géométrie › Figures planes › médiatrice et bissectrice » (`4f60ebf4`) ; 6-179, 6-180 →
  « Géométrie › Symétrie axiale » (`4ca0318e`). Nœud commun « Géométrie », trop large : deux parties, chacune avec un
  bilan dont la notion est le nœud de sa partie.
- BO (`cycle-3/6-espace.md`, « Médiatrice d'un segment », « Symétrie axiale ») : ni démonstration, ni
  approfondissement, ni algorithme. Supports variés : quadrillé, pointé, uni. Les médiatrices concourantes et le
  cercle circonscrit sont au ch. 12 (triangles).

## Inventaire (prod, publiés, 2026-12-14)

12 modèles de 6e publiés sur les 5 points, lus variation par variation (export dans le scratchpad) ; aucun brouillon.
**Aucun Cours** (sauf des « À savoir » à choix : 15f9d78b v2, 9e90342c v4, 9e83ea34 v1, e9b966de v4), **aucune
Méthode**.

| Point | Modèles publiés (id8)                                                                                                          |
| ----- | ------------------------------------------------------------------------------------------------------------------------------ |
| 6-165 | 15f9d78b (2 var., définition), c52b5ea3 (3, tracer sur quadrillage)                                                            |
| 6-166 | ed444b1d (2, construire), 9e90342c (7, propriété caractéristique)                                                              |
| 6-167 | eadf2049 (3, calculer), 1b2ed3a5 (3, problèmes)                                                                                |
| 6-179 | 9e83ea34 (2, symétrique d'un point)                                                                                            |
| 6-180 | 62f506d2 (6, placer des symétriques), 59694d66 (5, construire), 5110b71f (2), 44b44f53 (4, pavage), e9b966de (4), e781301f (3) |

Préparation, de CM1-CM2 : 54c0f87f (perpendiculaires ?), 66b4d4ed (tracer une perpendiculaire), f521ccf8 (axes des
figures usuelles), 74e6d19d (compléter une figure symétrique), 0cb5aa4f (symétrique, axe sur une diagonale).
Écartés : modèles de CE2 (b307a9f9, 79e8e279, 49b8dc0b), 452b9a91 (doublé par 0cb5aa4f), 13908afe (2de, ch. 12).

**Erreurs prévues** (`question:specs --file` sur l'export, variations depuis 1) : retenus sans erreur prévue :
eadf2049 v1, v2, v3 (périmètres) et 9e90342c v1 (MB = MA, réponse recopiée). Hors composition : b307a9f9 v1,
f521ccf8 v1. Les autres cases sont à choix, à tracer ou à relier.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-6e-symetrie-composition.py`](questions/series-6e-symetrie-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés ; `python3` le fichier donne les comptes). Page à
cocher par série : https://claude.ai/artifact/YA9WU3szzm9UWBPDFfNCgy (capacité `db`).

| Partie                        | Groupes · types                                                                                                                    | Séries | À écrire |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. La médiatrice d'un segment | Définition et construction de la médiatrice C M A · Propriété de la médiatrice C M A · Problèmes avec la médiatrice P · Bilan (18) | 8      | 11       |
| 2. La symétrie axiale         | Symétrique d'un point C M A · Construire le symétrique d'une figure M A · Propriétés de la symétrie axiale C M A · Bilan (16)      | 9      | 9        |
| Préparation                   | La symétrie axiale au CM1 et au CM2 : 54c0f87f v1 · 66b4d4ed v1 · f521ccf8 v3, v4 · 74e6d19d v1 · 0cb5aa4f v1                      | 1      | 0        |

18 séries, **104 questions** (64 dans les groupes, 18 + 16 dans les bilans, 6 en Préparation). **20 modèles à écrire**
(`grades: ['6']`) : 4 cartes (médiatrice, propriété de la médiatrice, symétrique d'un point, ce que conserve la
symétrie), 4 vrai/faux, 11 Méthodes (reconnaître la médiatrice, la construire au compas, à la règle et l'équerre,
pourquoi le compas marche, savoir si un point est sur la médiatrice, trouver MB, construire un symétrique à
l'équerre, compter sur quadrillage, symétrique d'un triangle, d'un cercle, longueur ou angle conservé), 1 Problème
(trésor : médiatrice et cercle). Notion des séries : le nœud de leur groupe, rangement tel quel dans l'arbre.
« Construire le symétrique d'une figure · Applications » fait 10 questions : les 5 constructions de 59694d66 vont du
quadrillage au papier uni, comme le BO le demande.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « La symétrie axiale au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]` ? Recommandation : oui.
3. Erreurs prévues des 3 cases de eadf2049 dans ce chantier (phase 0 à part) ; 9e90342c v1 gardé sans erreur
   (réponse recopiée, aucune erreur d'élève réelle) ? Recommandation : oui.

## Journal

- 2026-12-14 : chapitre retrouvé, 5 points, 12 modèles de 6e et 8 de CE2-CM2 exportés et lus ; composition et page
  publiées.
