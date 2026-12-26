# Relevé — automatismes du lycée, bloc « probabilités »

> Chantier `automatismes-lycee-probabilites` ([journal](automatismes-lycee-probabilites-progress.md)). Relevé du
> 2026-12-02 : prod en lecture seule (MCP) et exercices `1A-P01` à `1A-P06` de l'autre plateforme (les 27, copie
> locale, lus par 2 agents ; verdicts décisifs relus en prod et dans le BO ; idées seulement). Numéros de
> variation : v0 = première.

## Les lignes du BO

| Ligne | Classe       | Texte                                                                                                                           |
| ----- | ------------ | ------------------------------------------------------------------------------------------------------------------------------- |
| L1    | 2de          | Savoir qu'une probabilité est un nombre entre 0 et 1                                                                            |
| L2    | 2de          | Savoir calculer la probabilité de l'évènement contraire                                                                         |
| L3    | 2de          | Calculer la probabilité d'un évènement comme somme des probabilités des issues qui le composent                                 |
| L4    | 2de          | Utiliser la relation $P(A) = \frac{\text{Card}(A)}{\text{Card}(\Omega)}$ dans le cas de l'équiprobabilité                       |
| L5    | 1re spé, gén | Calculer des probabilités conditionnelles lorsque les évènements sont présentés sous forme de tableau croisé ou d'arbre pondéré |
| L6    | 1re spé, gén | Distinguer $P(A \cap B)$, $P_A(B)$, $P_B(A)$                                                                                    |

`2.md` l. 240 à 245, `1_SPE.md` l. 191 à 194, `1_GEN.md` l. 153 à 156 (§ Automatismes). T_SPE et T_COMP n'ont pas
de liste propre : elles reprennent celle de 1re.

## Renvois en prod (MCP, 2026-12-02)

Dans les six listes 2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP (sauf mention) :

- L1 : 2-497, 6-186 (`78dcb478`, 4 var.).
- L2 : 2-498, 4-079 (`247fddd1`, 6 var.).
- L3 : 2-499 (`1b8ae7a8`, 3 var.).
- L4 : 2-500 (`52796a6c`, 2 var.), 4-048 (`e73b947f`, 5 var.), 6-187 (`101cd4bd`, `cc4bd4ba`).
- L5 et L6 (1re et Tle seulement, pas la liste 2) : 2-395 (traduire en notations), 2-396 (tableau croisé), 2-397
  (arbre), 2-399 (chemin d'un arbre) ; 2-206 (notation $\bar A$) sans 1_GEN ; 2-383 (tableau croisé d'effectifs)
  et 2-390 (probabilité conditionnelle, notation $P_A(B)$) **dans 1_GEN seulement**.

Toutes les lignes ont un renvoi et des modèles publiés. **Points voisins dans aucune liste du lycée** (renvois
possibles, voir « Questions de structure ») :

| Point    | Texte                                                         | Modèles publiés                                | Exercices qui y mènent         |
| -------- | ------------------------------------------------------------- | ---------------------------------------------- | ------------------------------ |
| 1SPE-340 | Probabilités totales, cas simples (1re spé seulement au BO)   | `5ba712bc`, `0bcf9fae`, `69a05f98` et 5 autres | P05-1, P05-3, P5, P03-2, P04-4 |
| 4-049    | Probabilité à deux épreuves (deux dés, pièce et dé…)          | `b28ed4fa` (8 var., 4e)                        | P04-1                          |
| 2-390    | Probabilité conditionnelle, notation $P_A(B)$ (déjà en 1_GEN) | `289a085b`, `6ddd7dfc`, `77d6fedc` et 7 autres | P06-2, P05-7                   |

Verdicts : ✅ couvert · 🟡 variation d'un modèle publié · ❌ modèle neuf · 🚀 hors programme · 🔧 outil manquant.

## Exercice par exercice

### P01 — une probabilité est entre 0 et 1 (L1)

- P01-1 (QCM : lequel peut, ou ne peut pas, être une probabilité ; décimal, fraction, %, 0 ou 1) : 🟡 `78dcb478`
  (v0 : « ne peut pas ») : le sens « peut être » (un seul valide parmi quatre).
- P01-2 (six nombres, combien peuvent être une probabilité ; réponse entière) : 🟡 `78dcb478` : variation
  « compter ».
- P01-3 (donner une fraction de dénominateur d, 3 à 9, d'un évènement ni certain ni impossible ; plusieurs
  réponses justes) : 🟡 `78dcb478`, 🔧 à essayer : réponse ouverte jugée par une règle (valeur dans ]0 ; 1[ et
  dénominateur imposé). Si nos règles ne savent pas, outil manquant.
- P01-4 (pour quels réels a le nombre (a + b)/d est-il une probabilité ; réponse un intervalle [−b ; d − b]) :
  🟡 `78dcb478` (2de, 2-497) : variation à paramètre, réponse intervalle (saisie d'intervalle existante).

### P02 — évènement contraire (L2)

- P02-1 (P(A) = n/d donnée, P du contraire) : ✅ `247fddd1` v1 (v0 en décimaux).
- P02-2 (épreuves répétées : P(au moins un) donnée, chercher P(aucun), ou l'inverse ; cinq habillages) : 🟡
  `247fddd1` : habillage « au moins un / aucun » (le contraire suffit, sans calculer de puissance).

### P03 — somme des issues, équiprobabilité (L3, L4)

- P03-1 (dé à 4 faces, trois probabilités en décimaux et fractions mêlés, la quatrième par 1 − somme) : 🟡
  `1b8ae7a8` (v0 à v2 : dé à six faces, décimaux) : dé à 4 faces, fractions mêlées, réponse fraction.
- P03-2 (deux urnes numérotées, l'urne choisie au hasard puis une boule ; pair, impair, multiple de 3, premier) :
  🟡 `5ba712bc` (1re spé, 1SPE-340 ; probabilités totales sur arbre ou pourcentages) : « deux urnes à compter
  soi-même ». Probabilités totales : 1re spé seulement (`2.md` l. 663 : « pas un attendu » en 2de).
- P03-3 (deux urnes numérotées, quelle affirmation est vraie : tel évènement plus probable dans E que dans F) : 🟡
  `52796a6c` (2de, 2-500 ; v0 : urne numérotée, nombre premier ou chiffre) : comparer deux urnes. L'agent disait
  ❌ ; le modèle de 2de porte déjà l'urne numérotée.
- P03-4 (a objets d'un type, k·a de l'autre, probabilité d'un type) : ✅ `101cd4bd` v4, `e73b947f` v0.

### P04 — deux épreuves, évènements composés (L4, L5)

- P04-1 (deux dés à 4 faces, somme s, 16 issues) : 🟡 `b28ed4fa` (4e, 4-049 ; v2 deux d6, v7 d4 et d6) : deux d4.
  4-049 n'est dans aucune liste du lycée (voir questions).
- P04-2 (boîte de 3 à 5 couleurs de jetons, probabilité d'une couleur) : ✅ `e73b947f` v0, `5d0dc0e5` v1.
- P04-3 (N cartes de 1 à N, P(A ∪ B) ou P(A ∩ B) avec « pair / multiple de d » et un seuil) : 🟡 `52796a6c` (2de,
  2-500) : réunion et intersection comptées, piège du double compte. L'agent proposait `abd1eeb7` (4e, ensembles
  sans probabilité) : le modèle de 2de vaut mieux.
- P04-4 (QCM : P(E) en %, P_E(F) et P_Ē(F) donnés, quelle égalité est vraie parmi P(E∩F), P(E∩F̄), P_E(F),
  P_Ē(F), P(F)) : 🟡 `0bcf9fae` (1re spé, v2 probabilités totales) ou `289a085b` (v4, pourcentages) : la forme
  « laquelle des égalités ». À trancher en phase 0 selon que P(F) est parmi les choix (1re spé) ou non (2de).

### P05 — arbres et tableaux croisés (L5)

- P05-1 (arbre, P(B) par les probabilités totales, dixièmes) : ✅ `5ba712bc` v0 à v2 (1re spé).
- P05-2 (arbre dont P(A) et ses branches sont cachées, P(A∩C) donnée, P_A(C̄) cherchée) : 🟡 `d7507e78` (v1 :
  P_A(B) depuis P(A∩B)) : P(A) à déduire de 1 − P(Ā), puis le contraire.
- P05-3 (arbre complet, P_C(A) par inversion) : ✅ `69a05f98` v0 à v3 (1re spé).
- P05-4 (arbre complet, P(A∩C) = P(A) × P_A(C)) : ✅ `1cfc575d` v0 à v2.
- P05-5 (tableau d'effectifs 3 × 2 avec totaux ; P(A_i), P(S∩A_i), P_{A_i}(S), P_{A_2}(S̄)) : 🟡 `4016b05c`
  (tableau 2 × 2) : trois lignes, marginale et intersection lues, conditionnelle du contraire.
- P05-6 (même tableau, une fraction donnée : de quelle probabilité s'agit-il ? QCM de notations) : 🟡 `406224a9`
  (2-395 ; « quelle probabilité » depuis un pourcentage dans une phrase) : depuis un tableau croisé (L6).
- P05-7 (urne, deux tirages sans remise, P(2e noir sachant 1er rouge)) : ✅ `6ddd7dfc` v0, v1.
- P05-8 (tableau croisé de probabilités A/Ā × B/B̄, multiples de 0,05, cinq cases à compléter) : 🟡 `89e928a4`
  (2-386 ; v0, v1 en effectifs) : en probabilités décimales, total 1.
- P05-12 (P(A∩C) avec P(A) et P_A(C) à déduire des branches contraires) : 🟡 `1cfc575d` : branches de A et
  P_A(C) cachées (petit ajout, frère de P05-2).

### P06 et P5 — traduire, formule du produit, Venn (L5, L6)

- P06-1 (phrase en pourcentage → P_E(F), P(E∩F) ou P(F)) : ✅ `406224a9` v0 à v2, `31096bae` v0, v1.
- P06-2 (P_A(B) = P(A∩B)/P(A) ou P(A∩B) = P(A) × P_A(B), centièmes) : ✅ `289a085b` v0 à v3.
- P06-3 (diagramme de Venn de quatre effectifs ; P(A∩B), P_A(B) ou P_B(A)) : 🔧 aucun bloc Venn dans `ubumark`
  (vérifié : `src/lib/ubumark/types/`) ; à essayer avec le bloc `figure` (deux cercles et des nombres) avant de le
  dire manquant. Le calcul est couvert (`289a085b` v1, `4016b05c`).
- P5 (arbre, branche P_Ā(C) inconnue, P(C) donnée : probabilités totales à l'envers) : 🟡 `0bcf9fae` (v1 :
  retrouver P(A)) : l'inconnue sur une branche du 2e niveau.

## Bilan

- ✅ couverts : 9 (P02-1, P03-4, P04-2, P05-1, P05-3, P05-4, P05-7, P06-1, P06-2) ; P06-3 pour le calcul seul.
- 🟡 variations de publiés : 17 cas sur 13 modèles (`78dcb478` × 4, `247fddd1`, `1b8ae7a8`, `5ba712bc`,
  `52796a6c` × 2, `b28ed4fa`, `0bcf9fae` × 2, `d7507e78`, `4016b05c`, `406224a9`, `89e928a4`, `1cfc575d`).
- ❌ modèles neufs : aucun.
- 🚀 hors programme : aucun.
- 🔧 à essayer : Venn (P06-3, bloc `figure`), réponse ouverte « fraction de dénominateur d dans ]0 ; 1[ » (P01-3).
- Aucun point ⚙ : chaque ligne a déjà ses points. Renvois possibles : 1SPE-340, 4-049, 2-390 (questions).
