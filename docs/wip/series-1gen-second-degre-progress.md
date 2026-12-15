# Chantier `series-1gen-second-degre` — séries « Je vérifie que j'ai compris », le second degré (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-15, composition proposée._

- **État** : 11 points lus, 66 modèles exportés et lus, découpage et composition proposés (page à cocher publiée) ·
  **Prochaine action** : après le « oui » de David, phases 0 du lot (12 neufs) et des erreurs prévues (12 publiés) ·
  **En attente de David** : les 4 questions de la section « Découpage et composition » · **Pièges** : deux nœuds
  « signe » (Second degré, c0113c26 ; Généralités sur les fonctions, 72117e2f) : prendre l'id, jamais le nom ·
  **Worktree** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Trouver un sommet : les fonctions du second degré »**, `3c92b11e-8268-4bf6-9442-74ea904980f0`,
  grades `1_GEN`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court : « 1ère G ».
- 11 points reliés. Arbre : Fonctions (b138aafc) › Second degré (d5dc9b32) › parabole (0bd9281a) : 022, 024, 025,
  052, 053, 054 ; › racines (b428ad5b) : 023, 026 ; › signe (c0113c26) : 027, 055 ; Fonctions › Généralités sur les
  fonctions (acb6a17e) › signe (72117e2f) : 062 (automatisme, signe lu sur une courbe).
- BO (`1_GEN.md`, « Modélisation quadratique ») : ni démonstration ni algorithme ; formes ax², ax² + c,
  a(x − x1)(x − x2) ; pour ax² + bx + c « aucune formule n'est attendue », l'axe se trouve en résolvant f(x) = c ;
  pas de discriminant ; pas de forme canonique. Contextes : mouvement parabolique, pont suspendu et arche, chiffre
  d'affaires selon le prix, population qui croît puis décroît, modèle simple de fiscalité.
- Chapitre voisin déjà fait : `1_SPE-second-degre.json` (1re spé), dont on reprend ce qui ne demande ni discriminant,
  ni forme canonique, ni −b/2a.

## Inventaire (prod, publiés, 2026-12-15)

13 modèles publiés `1_GEN` (tous les points en ont au moins un). 66 candidats exportés (1re G, 1re spé, 1re techno,
2de) et lus variation par variation (scratchpad) ; specs et tirages tous verts (`question:specs --template`).

**Erreurs prévues absentes** (12 modèles retenus, variations retenues, à compléter dans le lot) : f81b8735 (v1 à v3),
493adeb4 (v1, v2), f95f05a0 (v1, v2), 56b1803f (v3), e539088a (v1, v2), 0113c53d (v1 à v4), aab8e41c (v1, v2),
9adefa88 (v1), 82e40d16 (v2, v3), afe51ac4 (v3), 33dffa7a (v2), 5397c20f (v1 à v3).

Manquent : une carte de la parabole sans formule, les Cours de l'axe et du sommet par la symétrie, les Méthodes
(trouver l'axe ; axe par f(x) = c ; signe d'une forme factorisée), les cartes des racines et du signe sans
discriminant, des problèmes dans les contextes du BO (les problèmes de 1re spé donnent ax² + bx + c à factoriser).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-1gen-second-degre-composition.py`](questions/series-1gen-second-degre-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/KmuLdwYnYBjqxzhkEApk3k (capacité `db`).

| Partie              | Groupes · types (questions)                                                                                                                                                     | Séries | À écrire |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. La parabole      | Allure de la parabole C (7 + carte) A (9) · Axe de symétrie et sommet C (3) M (4) A (9) · Tableau de variation A (6) · Modéliser par une parabole P (7) · Bilan (20)            | 8      | 7        |
| 2. Racines et signe | Racines C (5 + carte) A (8) · Signe C (3 + carte) M (4) A (8) · Signe lu sur une courbe A (4) · Signe en situation P (3) · Bilan (16)                                           | 8      | 5        |
| Préparation         | Fonction carré : 88e0b0b9 (carte) · f4fd3a1a ×2 · 602bd8d7 · a1cd5403 ×2 · 71c7933f ; Produit nul et signe d'un produit : 3cf9da89 · bb3b8e76 ×2 · f0163416 · 6bb5ff09 ×2 (2de) | 2      | 0        |

18 séries, 128 questions (script de la composition ; 4 cartes non comptées). **12 modèles à écrire**
(`grades: ['1_GEN']`) : C1 carte de la parabole (sans formule), C2 expression et parabole vrai/faux, C3 axe et
sommet vrai/faux, M1 comment trouver l'axe, M2 axe par f(x) = c (étapes), P1 atteindre un maximum (chiffre
d'affaires, projectile, population), P2 la parabole d'une arche (viaduc, pont suspendu), C4 carte des racines,
C5 carte du signe, C6 signe vrai/faux, M3 signe de a(x − x1)(x − x2) (étapes), P3 quand la grandeur est-elle
positive (bénéfice, projectile, fiscalité).

Rangement : chaque série a la notion de son groupe ; Allure, Axe et sommet, Tableau de variation, Modéliser →
parabole ; « Signe lu sur une courbe » → signe (Généralités sur les fonctions, 72117e2f) ; bilans : parabole,
Fonctions (nœud commun de Second degré et de Généralités, lu en base).

Écartés : discriminant, forme canonique, −b/2a (9f00da01, 56b1803f v1, v2), somme et produit des racines, racine
évidente, et les problèmes de 1re spé qui donnent ax² + bx + c à factoriser (5ca0aac5, 32a83509, 345fb23d).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxAcceptes` : `1_SPE`, `1_TECHNO`, `2` ; Préparation `niveauxPreparation: ["2"]` ? Recommandation : oui.
3. Erreurs prévues des 12 modèles publiés repris : dans ce chantier, avec une phase 0 à part ? Recommandation : oui.
4. « Signe lu sur une courbe » (automatisme 062) en série à part dans la partie 2, ce qui met le bilan 2 sous
   « Fonctions » ? Recommandation : oui (ses courbes ne sont pas toutes des paraboles, et l'élève le révise d'un coup).

## Journal

- 2026-12-15 : chapitre retrouvé, 11 points, 66 modèles exportés et lus ; composition et page publiées.
