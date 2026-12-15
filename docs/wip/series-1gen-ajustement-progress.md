# Chantier `series-1gen-ajustement` — séries « Je vérifie que j'ai compris », l'ajustement affine (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-15, brouillons créés en prod, PR de rangement ouverte._

- **État** : PR #4158 (lot) mergée ; 9 brouillons créés en prod par David (ids dans
  `scripts/questions/1gen-series-ajustement/`) ; migration de rangement générée (test d'intégration vert) ·
  **Prochaine action** : PR de rangement mergée → `db:migrate` par David → relecture des brouillons dans
  `/dev/modeles?noeud=1_GEN&statut=draft` → `publier-lot` par David → fichier des séries (worktree
  `<sujet>-fichier`, générateur `questions/series-1gen-ajustement-fichier.py` déjà essayé en local) ·
  **En attente de David** : `update-published-questions --lot series-1gen-ajustement --publier` (depuis le dépôt
  principal), puis `db:migrate` · **Pièges** : dossier `../ubumaths-wt-series-1gen-ajustement` resté (caches de
  build), non suivi · **Worktree** : `../ubumaths-wt-series-1gen-ajustement-rangement`.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Prévoir à partir de données : l'ajustement affine »**, `d2bf309e-47fa-4bb4-a7b5-f1a09ba978f5`,
  grades `1_GEN`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court : « 1ère G ».
- 9 points reliés : 001 (Tableaux croisés), 006 (Représenter des données), 002 (nuage de points), 004, 008 (point
  moyen), 003, 005, 007, 045 (ajustement affine). Arbre : Statistiques (e00fbb8a) › Tableaux croisés (6924738e) ›
  tableau croisé d'effectifs (20901f3c), › fréquences marginales et conditionnelles (794d04f6) ; Statistiques ›
  Représenter des données (d5f49f81) ; Statistiques › Statistique à deux variables (492d0ee4) › nuage de points
  (e3b66731), point moyen (18fac696), ajustement affine (61aaeaa9).
- BO (`1_GEN.md`, « Analyse de l'information chiffrée ») : ni démonstration ni algorithme ; deux caractères
  qualitatifs (tableau croisé, diagrammes) puis deux caractères quantitatifs (nuage, point moyen, ajustement affine,
  interpolation, extrapolation) ; tableur ; « au jugé, droite de Mayer, moindres carrés, mais aucune connaissance
  théorique n'est attendue ».
- Chapitre voisin déjà fait : `T_COMP-ajustement.json` (Tle comp.), dont on reprend les Cours et Méthodes sans théorie.

## Inventaire (prod, publiés, 2026-12-15)

Chaque point a au moins un modèle publié `1_GEN` (10 modèles). 40 candidats exportés et lus variation par variation
(scratchpad) ; specs et tirages tous verts (`question:specs --template`).

**Erreurs prévues absentes** (9 modèles retenus, à compléter dans le lot) : 2405ca31 (v1 à v3, 4 cases), 3fec6b41
(v1, v2, v6), 62105594, 89e928a4, 9852d62c (v1, v2), 9bedbaf4 (v1, v4), b6ab5599, eb0dcd85, ed96107e.

**Défaut relevé** : `ffabe2ce` « Problème : extrapoler avec un ajustement affine » (Tle comp., publié) écrit `${Y}$`
au lieu de `{{Y}}` : l'élève lit « Estime le loyer moyen en $Y$ ». Écart **V307** ; proposé : le corriger dans le lot.

Manquent : les Cours du tableau croisé, des fréquences et de la comparaison de deux groupes ; un Cours d'ajustement
sans théorie ; la Méthode de Mayer ; un problème de comparaison par tableau croisé et un problème « ajuster puis
prévoir » dans les contextes du BO.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-1gen-ajustement-composition.py`](questions/series-1gen-ajustement-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/DdefkkjqewNE93Wh1zxSMk (capacité `db`).

| Partie                          | Groupes · types (questions)                                                                                                                                                               | Séries | À écrire |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Deux caractères qualitatifs  | Tableau croisé d'effectifs C (4) A (9) · Fréquences marginales et conditionnelles C (3) M (6) A (4) · Comparer deux groupes C (3) A (5) P (4) · Tableur A (4) · Bilan (17)                | 10     | 5        |
| 2. Deux caractères quantitatifs | Nuage de points C (3 + carte) A (4) · Point moyen C (2 + carte) A (5) · Ajustement affine C (3 + carte) M (2) A (7) · Interpoler, extrapoler C (3 + carte) M (2) A (3) P (7) · Bilan (14) | 12     | 4        |
| Préparation                     | Proportions et moyennes : 45a3c8bd (carte) · 526af634 · 5b3bef9f ×2 · d751d7b3 · 8a679d73 · c2497d96                                                                                      | 1      | 0        |

23 séries, 120 questions (script de la composition ; 5 cartes non comptées). **9 modèles à écrire** (`grades:
['1_GEN']`) : C1 tableau croisé vrai/faux, C2 fréquence marginale ou conditionnelle, M1 quelle fréquence pour
comparer, C3 comparer deux groupes vrai/faux, P1 comparer deux groupes par un tableau croisé, C4 carte « ajuster un
nuage par une droite », C5 ajustement affine vrai/faux, M2 droite de Mayer (étapes), P2 ajuster par Mayer puis
prévoir.

Rangement : chaque série a la notion de son groupe ; « Comparer deux groupes » → Tableaux croisés ; « Tableur » →
Représenter des données ; « Interpoler, extrapoler » → ajustement affine (nom de groupe) ; bilans : Statistiques,
Statistique à deux variables.

Écartés : la droite des moindres carrés et sa formule (BO : aucune théorie), corrélation et changement de variable
(Tle), `387e71e4` v3 (ln), les programmes Python de 2de, les diagrammes à un seul caractère (cycle 3, 5e).

### Questions posées à David (réponse : oui aux quatre, 2026-12-15)

1. Découpage et composition : oui ? Recommandation : oui.
2. `niveauxAcceptes` : `2`, `4`, `1_TECHNO`, et **`T_COMP`** (une année _postérieure_ : cartes du nuage, du point
   moyen, de l'interpolation, `a625b2ba`, `387e71e4`, `ffabe2ce`, au contenu identique au BO de 1re G) ; Préparation
   `niveauxPreparation: ["2", "4"]` ? Recommandation : oui.
3. Erreurs prévues des 9 modèles publiés repris, et l'énoncé de `ffabe2ce` (V307) : dans ce chantier, avec une
   phase 0 à part ? Recommandation : oui.
4. « Tableur » en série à part (4 questions, `2e898e54`), ou ses questions dans les Applications du tableau croisé ?
   Recommandation : à part (capacité du BO à elle seule, rangée sous un autre nœud).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-15)

9 modèles neufs, `grades: ['1_GEN']`, `level` 1. Rédaction selon
[enonces-redaction.md](../pratiques/enonces-redaction.md) : phrase à trou au lieu d'une question, consignes à
l'impératif. Contextes du BO (santé, emploi, climat, démographie), données fictives. Les cases à choix, vrai/faux ou à
ranger n'ont pas d'erreur prévue : le piège de chaque option est dit dans la correction. Chaque case à saisir a trois
erreurs prévues, vérifiées sur tous les tirages (aucune n'égale la bonne réponse, deux erreurs d'une case jamais
égales). Point sur le nœud ou sur sa notion (`node_id` lu en prod) ; titres absents de la prod (vérifié le 2026-12-15).

| #   | Titre                                                   | Forme                    | Ce qu'il demande                                                                                                                                                                                                                                                                                                                                                                                                            | Nœud · point                                          |
| --- | ------------------------------------------------------- | ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| C1  | Cours : tableau croisé, vrai ou faux                    | vrai/faux, 4 var.        | une case compte les individus qui ont les deux modalités (V) ; la case « Total » d'une ligne est la somme des cases de cette ligne (V) ; l'effectif total est la somme du total d'une ligne et du total d'une colonne (F) ; la somme des totaux des lignes égale celle des totaux des colonnes (V)                                                                                                                          | tableau croisé d'effectifs · 1GEN-001 (sur la notion) |
| C2  | Cours : fréquence marginale ou conditionnelle ?         | choix simple, 4 var.     | une phrase : « 40 % des élèves sont internes » (marginale), « parmi les internes, 40 % sont des filles » et « 40 % des filles sont internes » (conditionnelles, en nommant la population de référence), « 12 % des élèves sont des filles internes » (fréquence d'une case, sur tout l'effectif). Pièges : « parmi » oublié, population de référence inversée                                                               | fréquences marginales et conditionnelles · 1GEN-001   |
| M1  | Méthode : quelle fréquence pour comparer deux groupes ? | choix simple, 3 var.     | « Les filles viennent-elles plus souvent à vélo que les garçons ? » → comparer la part de vélo parmi les filles et parmi les garçons ; « les vaccinés tombent-ils moins malades ? » ; « les diplômés trouvent-ils plus vite un emploi ? ». Pièges : comparer les effectifs, diviser par l'effectif total, prendre la part des filles parmi les cyclistes                                                                    | fréquences marginales et conditionnelles · 1GEN-001   |
| C3  | Cours : comparer deux groupes, vrai ou faux             | vrai/faux, 4 var.        | deux groupes d'effectifs différents se comparent en proportions (V) ; plus de filles que de garçons viennent à vélo, donc les filles préfèrent le vélo (F, effectifs) ; un diagramme circulaire montre la part de chaque modalité (V) ; une proportion plus grande veut dire un effectif plus grand (F)                                                                                                                     | Tableaux croisés · 1GEN-001                           |
| P1  | Problème : comparer deux groupes avec un tableau croisé | saisie + choix, 3 var.   | tableau croisé tiré (malades selon la vaccination ; emploi après 6 mois selon le diplôme ; transport selon la classe d'âge). Case 1 : la part (en %) de la modalité dans le groupe A, case 2 : dans le groupe B, case 3 : la conclusion (choix : A, B, autant). Erreurs des cases 1 et 2 : effectif seul ; pourcentage sur l'effectif total ; part du groupe parmi ceux qui ont la modalité                                 | Tableaux croisés · 1GEN-001                           |
| C4  | Cours : ajuster un nuage par une droite (carte)         | carte, 2 var.            | v1 : au jugé (droite proche des points, autant au-dessus qu'au-dessous) et droite de Mayer (deux groupes de même effectif, droite par leurs deux points moyens, elle passe par G) ; v2 : la droite donnée par la calculatrice (moindres carrés), la plus utilisée, sans formule ; ajuster sert à estimer                                                                                                                    | ajustement affine · 1GEN-003                          |
| C5  | Cours : ajustement affine, vrai ou faux                 | vrai/faux, 4 var.        | la droite d'ajustement passe par tous les points (F) ; la droite de Mayer passe par le point moyen G (V) ; deux personnes qui ajustent au jugé trouvent la même droite (F) ; dans y = ax + b, a est la variation moyenne de y quand x augmente de 1 (V)                                                                                                                                                                     | ajustement affine · 1GEN-003                          |
| M2  | Méthode : la droite de Mayer (étapes)                   | étapes à ranger, 2 var.  | v1 : partager le nuage en deux groupes de même effectif, calculer le point moyen de chaque groupe, calculer a par ces deux points, calculer b avec l'un d'eux, écrire y = ax + b ; v2 : droite par G de coefficient directeur donné : calculer x̄, calculer ȳ, écrire ȳ = a x̄ + b, en déduire b, écrire l'équation                                                                                                           | ajustement affine · 1GEN-007                          |
| P2  | Problème : ajuster par la droite de Mayer, puis prévoir | saisie, 3 var. (3 cases) | 6 relevés par rang d'année (1 à 6) : niveau moyen des océans (mm), population d'une ville (milliers), émissions de CO₂ (Mt). Case 1 a = (ȳ₂ − ȳ₁)/3 ; erreurs ȳ₂ − ȳ₁ (écart non divisé), (ȳ₂ − ȳ₁)/6, −a. Case 2 b = ȳ₁ − 2a ; erreurs ȳ₁, ȳ₁ + 2a, ȳ₁ − a. Case 3 estimation d'une année future (rang r) ; erreurs a(r − 1) + b (rang décalé), a × année + b, a × r (b oublié). Données choisies pour des valeurs exactes | ajustement affine · 1GEN-045                          |

## Erreurs prévues des modèles publiés repris : phase 0 (proposée le 2026-12-15)

9 modèles, variations retenues seulement (numérotées depuis 1). Trois erreurs par case, avec un message court qui dit
l'erreur. Une erreur qui égale la bonne réponse sur un tirage est gardée par un `{{if}}` (autre vraie erreur), ou
retirée si aucune ne convient (raison au journal). Plus l'énoncé de `ffabe2ce` (v1 à v3) : `${Y}$` → `${{Y}}$` (V307).
Corrigé par `export-question-templates` puis `update-published-questions` (David lance `--publier`).

| Modèle (id8) | Var. · case                        | Erreurs prévues                                                                                |
| ------------ | ---------------------------------- | ---------------------------------------------------------------------------------------------- |
| 2405ca31     | v1 à v3 · une case du tableau      | la case voisine de la même ligne ; la case voisine de la même colonne ; le total de la ligne   |
| 2405ca31     | v2, v3 · un total                  | l'autre total de la même catégorie ; une seule case de la ligne ; 12 − le total (complément)   |
| 3fec6b41     | v1 a = k                           | 3k (écart des moyennes non divisé) ; −k ; ȳ₁/x̄₁ (droite par l'origine)                         |
| 3fec6b41     | v1 b = ȳ₁ − 2a                     | ȳ₁ (b pris pour ȳ₁) ; ȳ₁ + 2a (signe) ; ȳ₁ − a (x̄₁ pris pour 1)                                |
| 3fec6b41     | v2 a = k                           | 4k (écart non divisé) ; −k ; ȳ₁/x̄₁                                                             |
| 3fec6b41     | v2 b = ȳ₁ − 2,5a                   | ȳ₁ ; ȳ₁ + 2,5a ; ȳ₁ − 2a (x̄₁ pris pour 2)                                                      |
| 3fec6b41     | v6 a, b arrondis au centième       | troncature (gardée par `{{if}}` quand elle égale l'arrondi) ; arrondi au dixième ; au millième |
| 62105594     | v1 % de demi-pensionnaires         | l'effectif t₂ ; la part parmi les filles seulement ; la fréquence décimale t₂/200              |
| 62105594     | v2 fréquence des filles            | filles ÷ garçons ; l'effectif des filles ; le pourcentage (100 × fréquence)                    |
| 89e928a4     | v1 filles internes                 | le total des internes ; total des filles − une seule case ; la case des garçons internes       |
| 89e928a4     | v1 total des garçons               | le total des filles ; l'effectif total ; deux cases seulement                                  |
| 89e928a4     | v2 total des filles                | le total des garçons ; deux cases seulement ; l'effectif total                                 |
| 89e928a4     | v2 garçons externes                | total des garçons − une seule case ; le total des garçons ; la case des filles externes        |
| 89e928a4     | v2 total des externes              | les filles externes seules ; le total des filles ; effectif total − une seule autre colonne    |
| 9852d62c     | v1 angle du secteur                | l'effectif ; le pourcentage (100 × part) ; 180 × part (demi-tour)                              |
| 9852d62c     | v2 effectif d'après l'angle        | l'angle lu ; l'angle pris pour un pourcentage ; la part seule (angle ÷ 360)                    |
| 9bedbaf4     | v1 % des filles à vélo             | l'effectif ; % sur toutes les filles et tous les garçons ; part des filles parmi les cyclistes |
| 9bedbaf4     | v4 garçons en bus                  | le pourcentage lu ; l'effectif des filles en bus ; les garçons qui ne viennent pas en bus      |
| b6ab5599     | v1 filles internes                 | le pourcentage recopié ; le pourcentage appliqué à l'effectif total ; les filles externes      |
| b6ab5599     | v1 garçons internes                | le total des internes ; total des internes − filles externes ; les garçons externes            |
| b6ab5599     | v1 garçons externes                | le total des externes ; le total des garçons ; les filles externes                             |
| eb0dcd85     | v1 filles demi-pensionnaires       | les garçons demi-pensionnaires ; le total de la colonne ; le total des filles                  |
| eb0dcd85     | v2 internes                        | les filles internes ; les garçons internes ; l'effectif total                                  |
| eb0dcd85     | v3 effectif total                  | le total des filles ; le total des garçons ; deux colonnes seulement                           |
| ed96107e     | v1 % de garçons demi-pensionnaires | % sur l'effectif total ; part des garçons parmi les demi-pensionnaires ; l'effectif            |
| ed96107e     | v2 fréquence des filles (externes) | filles externes ÷ total des filles ; ÷ effectif total ; garçons externes ÷ externes            |

### Questions posées à David (réponse : oui aux deux, 2026-12-15)

1. Phase 0 du lot (9 modèles) : oui ? Recommandation : oui.
2. Phase 0 des erreurs prévues (9 publiés) et correction de l'énoncé de `ffabe2ce` : oui ? Recommandation : oui.

## Journal

- 2026-12-15 : chapitre retrouvé, 9 points, 40 modèles exportés et lus ; défaut de `ffabe2ce` inscrit (V307) ;
  composition et page publiées.
- 2026-12-15 : composition validée par David (4 × oui) ; phases 0 du lot et des erreurs prévues proposées.
- 2026-12-15 : phases 0 validées par David (« oui ») ; worktree ouvert ; 9 neufs écrits
  ([générateur](questions/series-1gen-ajustement.py)), erreurs vérifiées sur tous les tirages, specs vertes,
  simulation prod OK. Écarts à la phase 0 : P1, conclusion réaliste selon le contexte (v1 : les vaccinés sont moins
  souvent malades, mais plus nombreux parmi les malades ; v2 : les diplômés ont plus souvent un emploi ; v3 : les deux
  sens), choix mélangés ; P2, tableau vertical (vu sur iPhone SE).
- 2026-12-15 : erreurs prévues des 9 publiés (agent, [générateur](questions/series-1gen-ajustement-publies.py)) :
  113 specs ajoutées, aucune erreur retirée, gardes `{{if}}` (2405ca31 : 3 erreurs distinctes sur ~48 % des tirages,
  2 sur ~47 %, effectifs de 12) ; 3fec6b41 v6 : repli de la troncature = valeur non arrondie (erreur hors phase 0) ;
  `ffabe2ce` v1 à v3 : `${{Y}}$`. Simulation `update-published-questions` : 10 cibles. Fichier des séries : générateur
  prêt ([fichier](questions/series-1gen-ajustement-fichier.py)), essai local OK (23 séries, page prof vue).
- 2026-12-15 : PR #4158 mergée ; 9 brouillons créés en prod par David ; migration de rangement
  `20261215180634` générée, test d'intégration vert.
