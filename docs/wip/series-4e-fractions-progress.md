# Chantier `series-4e-fractions` — séries « Je vérifie que j'ai compris », Multiplier des fractions (4e)

## Reprendre ici

_Mis à jour le 2026-12-18._

- **État** : découpage et composition proposés (page à cocher), en attente de validation · **Prochaine action** :
  après le « oui », phase 0 du lot (12 modèles neufs + erreurs prévues de 12 publiés) · **En attente de David** :
  validation du découpage et de la composition, et les 4 questions ci-dessous · **Pièges en cours** : 0 chapitre de
  classe lié · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-18)

- Modèle de chapitre **« Prendre une part d'une part : multiplier des fractions »**,
  `9a4fc290-6429-467e-ac4d-1baae392ac15`, grades `4`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 6 points reliés : **4-005** (simplifier, nœud « simplification » `3e2f28ab`), **4-006** (nombre rationnel) et
  **4-007** (opposé) (nœud « définition » `b8bf2b58`, sous « Fractions : sens et écritures »), **4-008** (produit,
  « multiplication » `ba8077bb`), **4-009** (fraction d'une fraction) et **4-074** (la représenter) (« fraction
  d'une quantité » `30897b1d`, sous « Fractions : calculs »). Nœud commun aux deux parties : « Nombres et calculs ».
- BO : ni démonstration, ni algorithme, ni approfondissement pour ces points. Automatismes : « 7 × 3/7 = 3 » ;
  « prendre la fraction d'un nombre revient à multiplier ».

## Inventaire (prod, publiés, 2026-12-18)

12 modèles de 4e : 4-005 → `d14fe0cf`, `4f4a5c94` (une variation chacun) ; 4-006 → `70c52ae9` ; 4-007 → `b2af6f39` ;
4-008 → `f4e3c18f`, `f705befd`, `25b78a6f`, `4bbe387a` ; sans point (nœud « multiplication ») → `23b29a15`
(relatifs), `e8de8b81` (positifs, doublon) ; 4-009 → `a635df43` ; 4-074 → `63a06b04`. **Aucun Cours, aucune
Méthode de 4e.** Erreurs prévues : aucune sur les 4e, sauf `70c52ae9` v0 et `63a06b04` v0 (coloriage).
Empruntables : 6e (Cours `6ee07e5a`, `b7b0cfb6`, `ece43e92`, cartes `87122074`, `9c28439b` ; `c415d81d`,
`c9c3a8a3`, `6fdcdda1`, `378aa770`, `9293eb9a`, `0be55013`, tous avec erreurs prévues) ; 3e (`47e9210d` Cours,
`90dca27a`, `eede19fb`, `1764d709`). 5e : aucun modèle d'égalité de fractions (chapitre « Fractions » de 5e à faire).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-18)

Données : [`questions/series-4e-fractions-composition.py`](questions/series-4e-fractions-composition.py).
Page unique : https://claude.ai/artifact/RvjAA9WdqZNBGBBAGbKk3A (découpage et composition en tête, puis les 26
modèles publiés retenus).

| Partie                            | Groupe                     | Notion                        | Types                                       |
| --------------------------------- | -------------------------- | ----------------------------- | ------------------------------------------- |
| Simplifier et écrire un rationnel | Simplifier une fraction    | simplification                | Cours · Méthodes · Applications             |
| Simplifier et écrire un rationnel | Nombre rationnel et opposé | définition                    | Cours · Applications                        |
| Simplifier et écrire un rationnel | —                          | Fractions : sens et écritures | Bilan                                       |
| Multiplier des fractions          | Multiplier des fractions   | multiplication                | Cours · Méthodes · Applications             |
| Multiplier des fractions          | Fraction d'une fraction    | fraction d'une quantité       | Cours · Méthodes · Applications · Problèmes |
| Multiplier des fractions          | —                          | Fractions : calculs           | Bilan                                       |

15 séries (14 du bloc, 1 de Préparation), 89 questions et 6 cartes (`--total` ; 4 cartes neuves + 2 de 6e en Préparation). **12 modèles à écrire**
(`grades: ['4']`) : 4 cartes (C1, C3, C6, C8), 5 Cours vrai/faux (C2, C4, C5, C7, C9), 3 Méthodes (M1, M2,
M3). Bilans : 11 et 12 questions. Pas de Démonstrations ni d'Algorithmes (le BO n'en liste pas).

### Questions posées à David

1. Préparation : une série de 6e (« Fractions de 6e : quotient et fraction d'un nombre », 2 cartes + 6 questions),
   `niveauxPreparation: ["6"]` ? Recommandation : oui.
2. `niveauxAcceptes: ["3", "6"]` : 4 modèles de 3e (`47e9210d`, `90dca27a` v0–v1, `eede19fb`, `1764d709`) et 5 de 6e
   dans les séries du bloc ? Recommandation : oui.
3. Erreurs prévues des publiés repris qui n'en ont pas (10 de 4e, `90dca27a` v0, `63a06b04` v1 et v3), dans le même
   lot ? Recommandation : oui.
4. `23b29a15` (facteur manquant avec des relatifs) n'a pas de point : le laisser ainsi (déjà rangé sous
   « multiplication ») ? Recommandation : oui.

## Journal

- 2026-12-18 : chapitre retrouvé (6 points, 0 classe liée), inventaire, découpage et composition proposés (page à
  cocher).
