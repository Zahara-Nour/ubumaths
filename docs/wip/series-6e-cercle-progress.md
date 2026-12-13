# Chantier `series-6e-cercle` — séries « Je vérifie que j'ai compris », le cercle (6e)

## Reprendre ici

_Mis à jour le 2026-12-13, découpage et composition proposés._

- **État** : découpage et composition proposés sur une page à cocher · **Prochaine action** : phase 0 du lot (13
  modèles neufs) et des erreurs prévues (4 modèles repris), après la validation · **En attente de David** :
  validations 1 et 2 (trois questions ci-dessous) · **Pièges en cours** : 0 chapitre de classe lié (aucune
  publication tant qu'une classe n'est pas liée) · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Tracer à distance égale : le cercle »**, `8f1859d2-1577-4b24-b6be-e87e2c4a160b`, grades
  `6`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 5 points reliés : 6-160 (distance entre deux points), 6-161 (milieu), 6-162 (cercle, disque, rayon, diamètre,
  corde), 6-163 (cercle et disque, ensembles de points), 6-164 (problèmes de distances à un point).
- Arbre : les 5 points sont sous le même nœud, « Géométrie › Figures planes › cercle » (`2c566c85`) : toutes les
  séries ont cette notion, chaque groupe a un nom de groupe.
- BO (`cycle-3/6-espace.md`, « Distances » et « Cercles et disques ») : ni démonstration, ni algorithme, ni
  approfondissement.

## Inventaire (prod, publiés, 2026-12-13)

7 modèles de 6e publiés sur les 5 points, lus variation par variation (export dans le scratchpad) ; aucun brouillon.
**Aucun Cours** (sauf deux « À savoir » à choix : b8939937 v3 et v6, 48524505 v5), **aucune Méthode**.

| Point | Modèles publiés (id8)                                                         |
| ----- | ----------------------------------------------------------------------------- |
| 6-160 | 4a86db27 (4 var.)                                                             |
| 6-161 | 3ec74bbc (3 var.)                                                             |
| 6-162 | b8939937 (7 var.), 10d20825 (3, retrouver le programme), c9bc598a (3, tracer) |
| 6-163 | 48524505 (6 var.)                                                             |
| 6-164 | 2f3da9ce (6 var.)                                                             |

Hors points du chapitre : de CM1-CM2, 7d048525 (tracer un segment de longueur donnée), 2e15c33a (tracer un cercle de
rayon donné), f988f07a (cercle, disque, rayon, diamètre, corde, arc) pour la Préparation ; périmètre du disque
(ch. 10) et cercle circonscrit (ch. 12) écartés.

**Erreurs prévues** (`question:specs --file` sur l'export, numéros de variation depuis 1) : 5 cases sans erreur
prévue dans les modèles retenus : 4a86db27 v1 (AB = AC + CB), 3ec74bbc v1 (AI) et v2 (AB), b8939937 v2 (rayon ↔
diamètre), 2f3da9ce v3 (nombre de points à a de A et b de B). f988f07a v4 aussi, mais non retenue. Les autres cases
sont à choix ou à tracer (erreurs déjà prévues sur les tracés).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-6e-cercle-composition.py`](questions/series-6e-cercle-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/R6NMzvCfUh2DJywNYdJRxm (capacité `db`).

| Partie              | Groupes (rangement `cercle`) · types                                                                                          | Séries | À écrire |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Distances        | Distance entre deux points C M A · Milieu d'un segment C M A · Bilan (9)                                                      | 7      | 7        |
| 2. Cercle et disque | Vocabulaire du cercle C M A · Cercle et disque : ensembles de points C A · Problèmes de distances à un point M P · Bilan (13) | 8      | 6        |
| Préparation         | Le cercle au CM2 : 7d048525, 2e15c33a, f988f07a v1 et v3 (numérotation depuis 1)                                              | 1      | 0        |

16 séries, **13 modèles à écrire** (`grades: ['6']`) : 4 cartes (distance, milieu, vocabulaire du cercle, cercle et
disque comme ensembles de points), 3 vrai/faux (distance, milieu, vocabulaire), 6 Méthodes (C sur [AB] ?, prouver un
milieu, placer un milieu, tracer le cercle de diamètre [AB], ouverture du compas pour un diamètre donné, que tracer
pour « à a de A et à b de B »). Pas de Méthodes pour « ensembles de points » : pas de démarche à choisir que la
série Applications ne fasse déjà.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Le cercle au CM2 », `niveauxPreparation: ["CM2"]` ? Recommandation : oui.
3. Erreurs prévues des 4 modèles repris (5 cases) : les compléter dans ce chantier, en phase 0 à part ?
   Recommandation : oui.

## Journal

- 2026-12-13 : chapitre retrouvé, 5 points, 7 modèles exportés et lus ; composition et page publiées.
