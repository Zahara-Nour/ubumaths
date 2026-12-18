# Chantier `series-1gen-exponentielles` — séries « Je vérifie que j'ai compris », les fonctions exponentielles (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-18, découpage et composition proposés._

- **État** : inventaire fait (45 candidats lus, 20 retenus), composition et page à cocher proposées · **Prochaine
  action** : après le « oui » de David, phase 0 du lot (11 neufs) et des erreurs prévues (8 publiés) · **En attente
  de David** : les 5 questions de « Questions posées à David » · **Pièges** : aucun pour l'instant · **Worktree** :
  aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-18)

- Modèle de chapitre **« Évoluer en continu au même taux : les fonctions exponentielles »**,
  `3962d3c0-575d-4db0-af9f-369f490f87f5`, grades `1_GEN`, brouillon. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court : « 1ère G ».
- 11 points reliés. Arbre : Fonctions (b138aafc) › Fonction exponentielle (ea762fa7) › fonctions x ↦ aˣ (c185c955) :
  032 à 036, 042, 059 ; › croissance et décroissance exponentielles (9e567f65) : 043 ; Proportionnalité (57453fce) ›
  Évolutions (704c7760) › taux d'évolution moyen (2872ee83) : 037, 040 ; Suites (bfe69202) › Modèles d'évolution
  (2e8fffa8) › seuil (a751dbea) : 060.
- BO (`1_GEN.md`, « Variation exponentielle », partie continue) : x ↦ aˣ pour a > 0 et **x ⩾ 0** (prolongement des
  suites géométriques), propriétés algébriques admises par extension des puissances entières, variations, courbe,
  exposant 1/n, taux moyen de n évolutions ; ordres de grandeur ; seuil sur la courbe. Ni e, ni exposant négatif, ni
  logarithme ; ni démonstration ni algorithme. Situations : fraction d'annuité d'un capital, noyaux au bout d'une
  fraction de demi-vie, médicament, Malthus, rumeur, R0.

## Inventaire (prod, publiés, 2026-12-18)

45 candidats exportés (1re G, Tle techno, 1re spé, 3e, 2de) et lus variation par variation (scratchpad) ; 20 retenus.
Chaque point a un modèle de 1re G publié (11 modèles), **aucun avec des erreurs prévues**.

**Erreurs prévues absentes** (modèles retenus, cases à saisir) : e4e65a69, 60971c9a, 3a8ef5f7, f84e23a3 (v1 à v3),
a439df84, 4de7638a, 1a82af47 (v1, v2), fc27769e. Les autres retenus sont à choix, à associer ou à placer.

Manquent : tous les Cours (définition, propriétés, variations et courbe, exposant 1/n, taux moyen, discret ou
continu), toutes les Méthodes (règle de calcul, lecture de la courbe, calcul du taux moyen, suite ou fonction, seuil
sur la courbe en étapes).

Écartés : e^(kt) (1re spé) ; aˣ sur ℝ, exposants négatifs (Tle techno : 94b1dbf6, 5d8a7865, f6805041, 069c1a53,
b14f7169, a5b2c4fa, e52d93b4, ebefd0a9, 5e810e16) ; points intercalés 7a37a3e1 (approche facultative du BO, abscisses
négatives, une variation en Python) ; seuil discret et suites (ch. 4) ; seuil par le logarithme (Terminale).

Écart relevé : `cf4468c3` (3e, « Puissance d'une puissance ») sans point → **D57** au registre ; remplacé en
Préparation par `a1ae1558` (2de).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-18)

Données : [`questions/series-1gen-exponentielles-composition.py`](questions/series-1gen-exponentielles-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/CtTSK654krFE5DYMJ336o8 (capacité `db`).

| Partie                              | Groupes · types (questions)                                                                                                                                                                        | Séries | À écrire |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Les fonctions x ↦ aˣ             | Définition et propriétés algébriques C (4 + carte) M (3) A (5) · Sens de variation et courbe C (4) M (2) A (10) · Exposant 1/n C (3) A (3) · Taux d'évolution moyen C (3) M (3) A (7) · Bilan (16) | 12     | 8        |
| 2. Modéliser une évolution continue | Reconnaître et modéliser C (6) M (3) A (2) P (6) · Ordres de grandeur A (3) · Seuil sur la courbe M (2) A (3) · Bilan (10)                                                                         | 8      | 3        |
| Préparation                         | Puissances et évolutions répétées : 3ec2075b (carte) · 50c3bc2f ×2 · 31f959ed ×2 · 78029184 · a1ae1558 (3e, 2de) · 8b59ca4b ×2 (2de)                                                               | 1      | 0        |

21 séries, 106 questions (script de la composition ; 2 cartes non comptées). **11 modèles à écrire** (`grades:
['1_GEN']`) : K1 carte de x ↦ aˣ ; C1 vrai/faux définition et propriétés ; M1 quelle règle (exposants réels) ; C2
variations et courbe ; M2 que lire sur la courbe ; C3 exposant 1/n ; C4 taux moyen vrai/faux ; M3 quel calcul pour
un taux moyen ; C5 discret ou continu ; M4 suite géométrique ou fonction k × aˣ ; M5 seuil sur la courbe (étapes).

Titres : `1ère G · <partie courte> · <groupe> · <type>`, parties courtes « Fonctions aˣ » et « Évolution continue »
(« Reconnaître et modéliser » existe déjà au ch. 1 et au ch. 4).

Rangement : partie 1 → fonctions x ↦ aˣ (les quatre groupes et le bilan) ; partie 2 → croissance et décroissance
exponentielles (les trois groupes et le bilan).

### Questions posées à David (2026-12-18)

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation `niveauxPreparation: ["3", "2"]` (puissances de 3e et 2de) ? Pas de `niveauxAcceptes` : les modèles des
   séries typées sont tous `1_GEN`. Recommandation : oui.
3. Erreurs prévues des 8 publiés repris : dans ce chantier, avec une phase 0 à part ? Recommandation : oui.
4. « Taux d'évolution moyen » rangé sous « fonctions x ↦ aˣ » (son point est sous Proportionnalité › Évolutions) :
   le BO le range dans les fonctions exponentielles (exposant 1/n), et le bilan 1 garde ainsi une notion.
   Recommandation : oui.
5. « Seuil sur la courbe » rangé sous « croissance et décroissance exponentielles » (son point est sous Suites ›
   Modèles d'évolution › seuil) : le bilan 2 garde ainsi une notion. Recommandation : oui.

## Journal

- 2026-12-18 : chapitre retrouvé (11 points, 0 série, 0 chapitre lié) ; 45 modèles exportés et lus, 20 retenus ;
  composition et page à cocher proposées ; écart D57 inscrit.
