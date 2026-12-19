# Chantier `series-4e-inverse` — séries « Je vérifie que j'ai compris », Diviser par une fraction (4e)

## Reprendre ici

_Mis à jour le 2026-12-19 : découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés (page à cocher) · **Prochaine action** : après le
  « oui » de David, phase 0 du lot (12 modèles neufs + erreurs prévues de 10 publiés) · **En attente de David** :
  validation du découpage et de la composition, questions 1 à 4 · **Pièges** : titres « Enchaîner des calculs » et
  « Diviser » déjà pris au chapitre 1 (groupes renommés) · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Diviser par une fraction : l'inverse »**, `b2e6aae7-5556-4825-bfb4-0649622e9d8b`, grades `4`,
  `draft`. Chapitres de classe liés : **0**. Aucune série.
- 5 points reliés : **4-010** (définir l'inverse, sa notation) et **4-011** (inverse d'une fraction), nœud « inverse »
  `c3aa972a` ; **4-012** (diviser des fractions), nœud « division » `90a65a19` ; **4-013** (expressions à plusieurs
  opérations) et **4-014** (problèmes avec toutes les opérations), nœud « Fractions : calculs » `20b2daba` (parent de
  « inverse » et « division »).
- BO : ni démonstration, ni algorithme, ni approfondissement pour ces points.

## Inventaire (prod, publiés, 2026-12-19)

| Série visée                  | Publiés de 4e                                                                     | Empruntables                                                                            | Manque                    |
| ---------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | ------------------------- |
| Inverse d'un nombre          | `62eae788` (4-010, 3 var., v2 choix), `4115768c` (4-011, 3 var.)                  | `65110463` (3e, a^(−1) : écarté)                                                        | Cours, Méthodes, négatifs |
| Diviser des fractions        | `30a906e7`, `2cefbf89`, `3527eaae`, `9c8d35a9`, `a395f569` (4-012, 1 var. chacun) | `7b4a0268` (2de : écarté)                                                               | Cours, Méthodes, signes   |
| Calculs avec des fractions   | `a270c7aa` (4-013, 4 var., sans division)                                         | `c8b439d7` (3e, une opération : écarté)                                                 | Cours, Méthodes, division |
| Problèmes avec des fractions | `05818fa0` (4-014, 3 var.)                                                        | 3e : `13c81b90`, `845e4c44`, `92d75bb7` (Méthodes), `93998734`, `ac63bdae`              | —                         |
| Préparation                  | —                                                                                 | 6e : carte `eff1e5f7` ; 5e : `71ee6212`, `ae988cc8`, `e100ea6c`, `2af592ca`, `176e619d` | —                         |

**Aucun Cours, aucune Méthode de 4e.** Erreurs prévues (`question:specs --template`) : aucune sur les 10 publiés de 4e
retenus ni sur `93998734` v0–v1 (3e) ; `ac63bdae` en a.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-4e-inverse-composition.py`](questions/series-4e-inverse-composition.py).
Page unique : https://claude.ai/artifact/XHFffGesYJsrs4jteFKZbX (découpage et composition en tête, puis les 20
modèles publiés retenus).

| Partie                                  | Groupe                       | Notion              | Types                           |
| --------------------------------------- | ---------------------------- | ------------------- | ------------------------------- |
| L'inverse et la division                | Inverse d'un nombre          | inverse             | Cours · Méthodes · Applications |
| L'inverse et la division                | Diviser des fractions        | division            | Cours · Méthodes · Applications |
| L'inverse et la division                | —                            | Fractions : calculs | Bilan                           |
| Calculer et résoudre avec des fractions | Calculs avec des fractions   | Fractions : calculs | Cours · Méthodes · Applications |
| Calculer et résoudre avec des fractions | Problèmes avec des fractions | Fractions : calculs | Méthodes · Problèmes            |
| Calculer et résoudre avec des fractions | —                            | Fractions : calculs | Bilan                           |

14 séries (13 du bloc, 1 de Préparation), 85 questions et 4 cartes (`--total`). **12 modèles à écrire**
(`grades: ['4']`) : 3 cartes (C1, C3, C5), 3 Cours vrai/faux (C2, C4, C6), 3 Méthodes (M1, M2, M3), 3 Applications
(A1 inverse des négatifs, A2 division avec signes, A3 expressions avec une division). Bilans : 12 et 11 questions.

### Questions posées à David

1. Préparation « Additionner et soustraire des fractions » (carte de 6e + 5 questions de 5e),
   `niveauxPreparation: ["5", "6"]` ? Recommandation : oui.
2. `niveauxAcceptes: ["3"]` : 5 modèles de 3e (`13c81b90`, `845e4c44`, `92d75bb7`, `93998734`, `ac63bdae`) dans les
   séries Problèmes ? Recommandation : oui.
3. Erreurs prévues des publiés repris qui n'en ont pas (10 modèles), dans le même lot ? Recommandation : oui.
4. Trois Applications neuves (A1, A2, A3) pour les négatifs et la division dans les expressions, que l'existant ne
   tire jamais ? Recommandation : oui.

## Journal

- 2026-12-19 : chapitre retrouvé (5 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher).
