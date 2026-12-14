# Chantier `series-6e-perimetres-aires` — séries « Je vérifie que j'ai compris », périmètres et aires (6e)

## Reprendre ici

_Mis à jour le 2026-12-14, découpage et composition proposés._

- **État** : inventaire fait ; découpage et composition proposés (page à cocher par série publiée) · **Prochaine
  action** : après le « oui » de David, phase 0 du lot (30 modèles neufs) et des erreurs prévues (12 modèles publiés)
  · **En attente de David** : validations 1 et 2 (questions ci-dessous) · **Pièges en cours** : 0 chapitre de classe
  lié ; chapitre 9 (symétrie) encore en cours dans une autre session, celui-ci pris à sa suite · **Worktree /
  branche** : aucun (rien hors `docs/` encore).

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Faire le tour et couvrir : périmètres et aires »**, `d0300d34-8947-4454-82ea-350ec8423009`,
  grades `6`, `draft`. Chapitres de classe liés : **0**. Aucune série rattachée. Six sections, dont « Préparation ».
  Nom court du niveau : « 6e ».
- 12 points reliés : 6-144 (périmètre du carré), 6-199 (du rectangle), 6-145 (périmètre du disque proportionnel au
  diamètre), 6-146 (formule), 6-147 (calcul), 6-148 (figures composées), 6-149 (problèmes de longueurs), 6-150
  (conversions d'aire), 6-151, 6-200 (formules de l'aire du carré, du rectangle), 6-152, 6-201 (calculs).
- Arbre : 6-144, 6-199 → « Grandeurs et mesures › Périmètres › carré / rectangle » ; 6-145 à 6-147 → « Périmètres ›
  disque » (`29609fdb`) ; 6-148 → « Périmètres » (`390f3077`) ; 6-149 → « Longueurs » (`d73c0be5`) ; 6-150 → « Aires ›
  unités et conversions » (`918e4a82`) ; 6-151, 6-152 → « Aires › carré » ; 6-200, 6-201 → « Aires › rectangle ». Nœud
  commun « Grandeurs et mesures » (`101154f4`), trop large : deux parties, Périmètres (`390f3077`) et Aires
  (`8f71054a`), chacune avec son bilan.
- BO (`cycle-3/6-grandeurs.md`, « Les longueurs », « Les aires ») : ni démonstration, ni algorithme, ni
  approfondissement. Les formules « s'installent progressivement », première sensibilisation au calcul littéral :
  substituer une valeur à une lettre. Automatismes des longueurs (préfixes, convertir en mètre) : **aucun point de 6e,
  aucun modèle de 6e** → pris en Préparation (modèle de CM1). L'aire du disque et les aires de figures composées sont
  de 5e.

## Inventaire (prod, publiés, 2026-12-14)

22 modèles de 6e publiés sur les 12 points, lus variation par variation (export dans le scratchpad) ; un seul
brouillon, `3a7a5711` (2026-09, doublon de `059e3fc9`). **Aucun Cours** au sens carte, mais des « À savoir » à
formule ou à phrase (c26b4d4c, 0d55c1de, 533bb8d0, 6aef6255, ccb4f5e5, 4343af4c v2 v4, 57720668) ; **aucune Méthode** ;
6-149 n'a qu'un modèle (côté d'un carré d'après son périmètre).

| Point | Modèles publiés (id8, nb de variations)                                                                |
| ----- | ------------------------------------------------------------------------------------------------------ |
| 6-144 | 060086c8 (9, calcul), c26b4d4c (3, formule)                                                            |
| 6-199 | 66f9abbf (9, calcul), 0d55c1de (3, formule)                                                            |
| 6-145 | 4343af4c (4)                                                                                           |
| 6-146 | ccb4f5e5 (4)                                                                                           |
| 6-147 | cfb4c692 (5)                                                                                           |
| 6-148 | 60f165a8 (6, figures composées), 8ac28cf5 (3, portions de disque), 84648b3b (3, comparer sans mesurer) |
| 6-149 | 00e255ee (7)                                                                                           |
| 6-150 | 82748db8 (8, conversions), 57720668 (4, relations m², dm², cm²)                                        |
| 6-151 | 533bb8d0 (3, formule), 9f33998e (7, côté d'après l'aire)                                               |
| 6-152 | 01e205ed (9)                                                                                           |
| 6-200 | 6aef6255 (3, formule), 3e3c05d6 (3, rectangles accolés), 059e3fc9 (7, largeur d'après l'aire)          |
| 6-201 | 36b7d2e8 (3, quadrillage), 7a8294a4 (3, aire et périmètre), fdd849f5 (12)                              |

Aussi : 9c9c7081 (CM2 et 6e, comparer des aires sans mesurer). Les vieux modèles (060086c8, 66f9abbf, 01e205ed,
fdd849f5, 00e255ee, 9f33998e, 059e3fc9) ont 7 variations qui ne changent que l'unité, de mm à km, sans erreur
prévue : une seule retenue (cm), les variations récentes (figure, décimaux) en ont.

**Erreurs prévues** (`question:specs --file` sur l'export, variations depuis 1) : 12 modèles retenus ont des cases
sans erreur prévue — liste dans `ERREURS_A_ECRIRE` du fichier de composition (dont 4 de CM1 : d6633d24, 3a6017c8,
da2e705f, 31d64c00). Les cases à choix n'en prennent pas.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-6e-perimetres-aires-composition.py`](questions/series-6e-perimetres-aires-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, erreurs à écrire, écartés ; `python3` le fichier
donne les comptes). Page à cocher par série : https://claude.ai/artifact/9JJvyo3CMSwYMtt9MHpD6u (capacité `db`).

| Partie      | Groupes · types (rangement)                                                                                                                                                                        | Séries | À écrire |
| ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| Périmètres  | Périmètre du carré et du rectangle C M A (Périmètres) · Périmètre du disque C M A (disque) · Périmètres de figures composées M A (Périmètres) · Problèmes de longueurs P (Périmètres) · Bilan (24) | 10     | 15       |
| Aires       | Mesurer une aire C A (Aires) · Conversions d'aire C M A (unités et conversions) · Aire du carré et du rectangle C M A (Aires) · Problèmes d'aires P (Aires) · Bilan (21)                           | 10     | 15       |
| Préparation | Périmètres et aires au CM1 et au CM2 : a43667e9 v1 · 3a6017c8 v2, v4 · da2e705f ×2 (v1, v4, v5) · 31d64c00 v1, v2 · 087df1a4                                                                       | 1      | 0        |

21 séries, **149 questions**. **30 modèles à écrire** (`grades: ['6']`) : 4 cartes, 5 vrai/faux, 13 Méthodes (choix
de la démarche), 1 Application (conversions m² ↔ cm², aucun modèle de 6e ne saute une unité), 7 Problèmes (portail,
roue, ruban, unités mélangées ; carrelage, peinture, prix d'un terrain). Tous les groupes ont un nom de groupe (le
nœud seul afficherait « disque » ou « Périmètres » en minuscule ou en double avec la partie).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. « Problèmes de longueurs » rangé sous **Périmètres** (et non « Longueurs », où est le point 6-149) : ce sont des
   problèmes de périmètre, et le bilan de la partie reste sous « Périmètres » ? Recommandation : oui.
3. Modèles de CM1 dans les séries de 6e (d6633d24 : côté manquant d'après le périmètre, en Applications et
   Problèmes), donc `niveauxAcceptes: ["CM1"]` ? Recommandation : oui.
4. Préparation « Périmètres et aires au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]`, avec les conversions
   de longueurs (automatisme de 6e sans point ni modèle de 6e) ? Recommandation : oui.
5. Erreurs prévues des 12 modèles publiés retenus (dont 4 de CM1) dans ce chantier, phase 0 à part ? Recommandation :
   oui.
