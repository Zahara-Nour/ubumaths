# Chantier `series-1gen-independance` — séries « Je vérifie que j'ai compris », l'indépendance (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-18, séries en prod, PR du fichier #4232 en CI._

- **État** : 19 séries en prod (18 du bloc « Je vérifie que j'ai compris » + 1 de Préparation), rattachées au modèle
  de chapitre ; 7 modèles neufs publiés ; erreurs prévues de 6 publiés en prod · **Prochaine action** : merger
  #4232 (`pnpm pr:merger 4232`), puis archiver ce journal (liens `questions/…` → `../../wip/questions/…`) · **En attente de David** : rien · **Pièges** : le modèle de chapitre n'a aucun
  chapitre de classe lié (0 publication) · **Worktree** : `../ubumaths-wt-series-1gen-independance-fichier`
  (retiré au merge).

---

## Chapitre (prod, lecture seule, 2026-12-17)

- Modèle de chapitre **« Répéter une expérience : l'indépendance »**, `2410d7cc-4c64-4937-b38f-fce28f6cb667`,
  grades `1_GEN`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court : « 1ère G ».
- 6 points reliés. Arbre : Probabilités › Probabilités conditionnelles (87b911ae) › indépendance (96c1d264) : 009,
  012, 047 ; › épreuves indépendantes successives (7f3ef718) : 010, 011, 046.
- BO (`1_GEN.md`, « Phénomènes aléatoires ») : probabilité conditionnelle (tableau croisé, arbre pondéré),
  indépendance (utiliser, justifier), répétition de n ⩽ 4 épreuves de Bernoulli identiques et indépendantes (arbre,
  probabilités). Ni variable aléatoire, ni schéma ni loi de Bernoulli, ni formule des probabilités totales nommée, ni
  algorithme exigible. Situations : tests médicaux, jeux (d'Alembert, passe-dix, Monty Hall), Fermat et Pascal.
- **Écart** : la capacité « calculer des probabilités conditionnelles à l'aide d'un tableau croisé ou d'un arbre
  pondéré » n'a **aucun point `1_GEN`** (question 2).

## Inventaire (prod, publiés, 2026-12-17)

94 candidats exportés (sous-arbre Probabilités conditionnelles, schéma de Bernoulli, évènements de 3e et 2de) et lus
variation par variation (scratchpad) ; 58 retenus, `question:specs` sur chacun : specs et tirages tous verts.

**Erreurs prévues absentes** (6 modèles retenus, variations retenues) : 22332630 (v1), 2f4f4ae0 (v1, v2),
36010981 (v1, v2, deux cases), 4bd92a32 (v1 à v3), 82e6baff (v2, quatre cases), fe6f5606 (v1, v2, trois cases).

Manquent : la carte et les Méthodes de l'indépendance (que comparer, quel calcul), tout le Cours et les Méthodes de
la répétition d'une épreuve de Bernoulli dans les mots du BO de 1re G (les cours publiés parlent de schéma, de loi
ou de variable aléatoire), un problème sur les jeux de hasard du BO.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-17)

Données : [`questions/series-1gen-independance-composition.py`](questions/series-1gen-independance-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/1SkmnjeLzkHdPs8Dtm6WoR (capacité `db`).

| Partie                                          | Groupes · types (questions)                                                                                                                                     | Séries | À écrire |
| ----------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Probabilités conditionnelles et indépendance | Probabilité conditionnelle C (10 + carte) M (8) A (8) · Arbres pondérés C (10) M (9) A (10) P (7) · Indépendance C (10 + carte neuve) M (7) A (10) · Bilan (17) | 11     | 3        |
| 2. Répéter une épreuve                          | Deux épreuves indépendantes C (4) A (8) · Répétition d'une épreuve de Bernoulli C (4 + carte neuve) M (3) A (11) P (5) · Bilan (12)                             | 7      | 4        |
| Préparation                                     | Évènements et probabilités : 72267870 (carte) · 247fddd1 ×2 · 964ccd10 ×2 · cd2ffd9b ×2 · 2c0bc696 (3e, 2de)                                                    | 1      | 0        |

19 séries, 160 questions (script de la composition ; 3 cartes non comptées). **7 modèles à écrire** (`grades:
['1_GEN']`) : C1 carte de l'indépendance ; M1 que comparer pour justifier l'indépendance ; M2 quel calcul quand A
et B sont indépendants ; C2 carte de la répétition d'une épreuve de Bernoulli ; C3 vrai/faux sur la répétition ; M3
quel calcul (p^n, (1 − p)^n, 1 − (1 − p)^n, 3p(1 − p)²) ; P1 jeux de hasard (d'Alembert, Méré, QCM, contrôle).

Titres : groupes propres au chapitre, sans partie dans le titre (`1ère G · <groupe> · <type>`), aucun pris dans les
fichiers `1_GEN-*.json`. Rangement : Probabilité conditionnelle → Probabilités conditionnelles ; Arbres pondérés →
arbres pondérés ; Indépendance → indépendance ; bilan 1 → Probabilités conditionnelles (nœud commun) ; partie 2 et
son bilan → épreuves indépendantes successives.

Écartés : probabilités totales et partition nommées ; loi et schéma de Bernoulli, variables aléatoires ; modèles de
Terminale ; simulations Python ; tirages sans remise, Bayes ; doublons (liste dans le fichier de composition).

### Questions posées à David (2026-12-17)

1. Découpage et composition : oui ? Recommandation : oui.
2. Probabilités conditionnelles sans point `1_GEN` : garder leurs séries et inscrire le point manquant au registre
   des écarts ? Recommandation : oui.
3. `niveauxAcceptes` : `1_SPE`, `2`, `3` ; Préparation `niveauxPreparation: ["2", "3"]` ? Recommandation : oui.
4. Erreurs prévues des 6 publiés repris : dans ce chantier, avec une phase 0 à part ? Recommandation : oui.

### Réponse de David (2026-12-17)

« Je valide » (les quatre) : découpage et composition ; séries de probabilité conditionnelle gardées, point manquant
inscrit au registre (**D56**) ; `niveauxAcceptes` `1_SPE`, `2`, `3` et `niveauxPreparation: ["2", "3"]` ; erreurs
prévues des 6 publiés dans ce chantier, avec une phase 0 à part.

## Lot des modèles : phase 0 (validation 3, validée le 2026-12-17)

Lot `scripts/questions/1gen-series-independance/`, générateur `docs/wip/questions/series-1gen-independance.py`.
Tous `grades: ['1_GEN']`, **un point** chacun, sur son nœud (lu en base : 009, 012, 047 sur « indépendance » ; 010,
011, 046 sur « épreuves indépendantes successives »). Titres grepés en prod : aucun pris (les voisins publiés sont
« Indépendance de deux événements », « Tester l'indépendance… », « Répéter une épreuve de Bernoulli »). Règles
d'énoncés ([enonces-redaction.md](../pratiques/enonces-redaction.md)) : phrase à trou, consigne de la liste fermée en
`exerciseInstruction`, « évènement » (graphie du BO de 1re G), ni loi ni schéma de Bernoulli, ni variable aléatoire,
n ⩽ 4. Cases choix et vrai/faux : pas d'erreur prévue (outil n° 124), le piège de chaque option va dans la
correction. Cases à saisir : trois erreurs prévues par case, **passées par script sur tous les tirages** (aucune
n'égale la bonne réponse ni une autre erreur de la case ; sinon garde `{{if}}`).

| Modèle                                                           | Série                   | Forme · intention               | Ce qu'il demande                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Point · nœud                             |
| ---------------------------------------------------------------- | ----------------------- | ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------- |
| C1 « Cours : l'indépendance de deux évènements »                 | Indépendance · Cours    | carte (`courseCard`) · `course` | recto : « A et B sont indépendants lorsque… » ; verso : P(A ∩ B) = P(A) × P(B) ; si P(A) ≠ 0, cela revient à P_A(B) = P(B) (savoir que A est réalisé ne change pas la probabilité de B)                                                                                                                                                                                                                                                                                                                                                                            | 009 · indépendance                       |
| M1 « Méthode : justifier que deux évènements sont indépendants » | Indépendance · Méthodes | choix simple · `method`         | 4 var., sans calcul : on connaît P(A), P(B), P(A ∩ B) → comparer P(A ∩ B) et P(A) × P(B) (pièges : P(A) + P(B), vérifier A ∩ B = ∅, comparer P(A) et P(B)) ; on connaît P(A), P_A(B), P(B) → comparer P_A(B) et P(B) (P_A(B) et P(A), P_B(A) et P_A(B)) ; tableau croisé d'effectifs → comparer la part de B dans A et dans toute la population ; A et B incompatibles, de probabilités non nulles → pas indépendants (« on ne peut pas savoir », « indépendants »)                                                                                                | 047 · indépendance                       |
| M2 « Méthode : utiliser l'indépendance de deux évènements »      | Indépendance · Méthodes | choix simple · `method`         | 3 var., A et B indépendants, quel calcul : P(A ∩ B) → P(A) × P(B) (pièges : P(A) + P(B), 0, P(A) + P(B) − 1) ; P_A(B) → P(B) (P(A ∩ B), P(A), P(A) × P(B)) ; P(A ∪ B) → P(A) + P(B) − P(A) × P(B) (P(A) + P(B), P(A) × P(B), 1 − P(A) × P(B))                                                                                                                                                                                                                                                                                                                      | 012 · indépendance                       |
| C2 « Cours : répéter une épreuve à deux issues »                 | Répétition · Cours      | carte (`courseCard`) · `course` | recto : « On répète n fois, de façon indépendante, une même épreuve à deux issues (succès de probabilité p). Comment calculer la probabilité d'une suite d'issues ? » ; verso : arbre à n niveaux, mêmes probabilités à chaque niveau ; probabilité d'un chemin = produit des probabilités de ses branches, ex. P(S S̄ S) = p(1 − p)p                                                                                                                                                                                                                               | 010 · épreuves indépendantes successives |
| C3 « Cours : vrai ou faux sur l'arbre d'une répétition »         | Répétition · Cours      | flash, vrai/faux · `course`     | 6 var. à vérité fixe : 3 répétitions → 8 chemins (V) ; 4 répétitions → 16 chemins (V) ; P(3 succès en 3 épreuves) = 3p (F, c'est p³) ; les chemins à un seul succès sur 3 épreuves ont la même probabilité (V) ; P(aucun succès en 4 épreuves) = 1 − p⁴ (F, c'est (1 − p)⁴) ; à chaque niveau, la branche succès porte p (V)                                                                                                                                                                                                                                       | 011 · épreuves indépendantes successives |
| M3 « Méthode : répétition d'une épreuve, quel calcul ? »         | Répétition · Méthodes   | choix simple · `method`         | 5 var., n de 2 à 4 tiré, sans calcul : que des succès → p^n (pièges : n × p, 1 − p^n, (1 − p)^n) ; aucun succès → (1 − p)^n (1 − p^n, n(1 − p), p^n) ; au moins un succès → 1 − (1 − p)^n (n × p, 1 − p^n, (1 − p)^n) ; exactement un succès en 3 → 3p(1 − p)² (p(1 − p)², 3p, p²(1 − p)) ; exactement deux succès en 3 → 3p²(1 − p) (p²(1 − p), 3p², 2p(1 − p))                                                                                                                                                                                                   | 046 · épreuves indépendantes successives |
| P1 « Problème : jeux de hasard et répétitions »                  | Répétition · Problèmes  | saisie                          | 4 var. : **chevalier de Méré**, au moins un six en 4 lancers d'un dé, 1 − (5/6)⁴ = 671/1296 (erreurs : 4/6, le raisonnement de Méré ; (5/6)⁴ ; 1 − (1/6)⁴) ; **d'Alembert**, au moins un pile en 2 lancers, 3/4 (2/3, l'erreur de d'Alembert ; 1/2 ; 1/4) ; **QCM répondu au hasard**, n = 3 ou 4 questions à m = 3 à 5 réponses, toutes justes (1/m)^n ou au moins une juste 1 − ((m − 1)/m)^n (n/m ; 1/m ; ((m − 1)/m)^n) ; **contrôle de pièces**, défaut p ∈ {0,02 ; 0,05 ; 0,1}, exactement une défectueuse sur 3, 3p(1 − p)² (p(1 − p)² ; 3p ; 1 − (1 − p)³) | 046 · épreuves indépendantes successives |

Quantités : C1, C2 ×1 ; M1, M2, M3, P1 ×3 ; C3 ×4 ; au bilan, un exemplaire de M1, M2 (bilan 1) et de C3, M3, P1
(bilan 2).

## Erreurs prévues des modèles publiés : phase 0 (validée le 2026-12-17)

Lot `scripts/questions/1gen-series-independance-erreurs/` (`export-question-templates.ts`, puis
`update-published-questions.ts --publier` lancé par David). Seuls `expectedErrors` et leurs specs changent (contrôle
par script). Variations retenues seulement, numérotées depuis 1 comme dans l'appli. Chaque erreur passée sur les
tirages par script ; une erreur qui égale la bonne réponse ou une autre erreur sur un tirage est gardée par un `{{if}}`
ou retirée. Cinq des six sont des modèles `1_SPE` seuls, empruntés (`niveauxAcceptes`).

| Modèle                                     | Variations · case           | Erreurs prévues                                                                                                                                                             |
| ------------------------------------------ | --------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 22332630 probabilité lue sur le tableau    | v1 (somme de deux dés)      | nombre de cases ÷ 4 (une ligne au lieu de 16 issues) ; 1/7 (les sommes possibles prises équiprobables) ; 1/16 (une seule case comptée, gardée quand c'est la bonne réponse) |
| 2f4f4ae0 probabilité lue sur l'arbre       | v1 (R puis B)               | somme des deux branches ; branche R seule ; r × b ÷ (r + v + b + k) (toutes les boules mêlées)                                                                              |
|                                            | v2 (un seul tir réussi)     | un seul des deux chemins ; deux tirs réussis P(F) × P(L) ; P(F) + P(L)                                                                                                      |
| 36010981 réunion d'évènements indépendants | v1, v2 · case 1 (P(A ∩ B))  | P(A) + P(B) ; 0 (indépendants confondus avec incompatibles) ; la plus petite des deux probabilités                                                                          |
|                                            | v1, v2 · case 2 (P(A ∪ B))  | P(A) + P(B) (l'intersection pas retirée) ; P(A) × P(B) ; (1 − P(A))(1 − P(B)) (ni A ni B)                                                                                   |
| 4bd92a32 marche aléatoire                  | v1 (abscisse 3 en 3 étapes) | 3p ; p (une seule étape) ; 1/8 (les huit chemins pris équiprobables)                                                                                                        |
|                                            | v2 (abscisse 1 en 3 étapes) | p²(1 − p) (un seul chemin) ; 3/8 ; 3p(1 − p)² (deux reculs au lieu de deux avancées)                                                                                        |
|                                            | v3 (retour en O en 2)       | p(1 − p) (un seul chemin) ; 1/2 ; p² + (1 − p)² (deux pas dans le même sens)                                                                                                |
| 82e6baff tableau de deux épreuves          | v2 · quatre cases           | pour chaque case : somme des deux totaux de sa ligne et de sa colonne ; le total de sa ligne ; la moitié du total de sa ligne (gardée quand l'autre total vaut 0,5)         |
| fe6f5606 arbre de deux épreuves            | v1 · branche V              | v (l'effectif) ; v ÷ (r + v + b + k) ; 1/2                                                                                                                                  |
|                                            | v1 · branches B, N          | b (ou k), l'effectif ; b ÷ (r + v + b + k) ; b ÷ k (ou k ÷ b)                                                                                                               |
|                                            | v2 · branche F̄              | P(F) recopiée ; 1/2 ; 1 − P(L)                                                                                                                                              |
|                                            | v2 · branches L, L̄          | branche L : 1 − P(L) ; P(F) × P(L) ; P(F) · branche L̄ : P(L) ; 1 − P(F) ; (1 − P(F))(1 − P(L))                                                                              |

Exécution prévue : moi, dans le worktree `../ubumaths-wt-series-1gen-independance` (une PR : lot neuf, lot d'erreurs,
générateur), après le « oui ».

## Journal

- 2026-12-17 : chapitre retrouvé (6 points, 0 série, 0 chapitre lié) ; 94 modèles exportés et lus, 58 retenus, specs
  vertes ; composition et page à cocher publiées.
- 2026-12-17 : « je valide » de David (les quatre) ; écart D56 inscrit ; phase 0 du lot (7 neufs) et des erreurs
  prévues (6 publiés) proposées.
- 2026-12-17 : « oui » de David à la phase 0. Lot `scripts/questions/1gen-series-independance/` (générateur
  [`questions/series-1gen-independance.py`](questions/series-1gen-independance.py)) : 7 modèles, specs vertes
  (79), `create-questions` simulé contre la prod (7 à créer, aucun refus d'énoncé), essai en base locale et aperçu
  admin (`pnpm voir`, 0 erreur de console). Écarts à la phase 0 : P1 a 5 variations (le QCM en deux : toutes justes,
  au moins une juste) ; QCM à 3 ou 5 réponses et contrôle à 10 ou 20 % de pièces défectueuses, car un décimal exact
  de 6 chiffres (1/64 = 0,015625 ; 0,135375) est jugé « forme non optimale » ; titres des deux cartes suivis de
  « (carte) ».
- 2026-12-17 : lot d'erreurs `scripts/questions/1gen-series-independance-erreurs/` (générateur
  [`questions/series-1gen-independance-erreurs.py`](questions/series-1gen-independance-erreurs.py), lot
  `series-1gen-independance` d'`update-published-questions.ts`) : 60 erreurs prévues, chacune passée sur tous les
  tirages ; gardes `{{if}}` en entiers (2f4f4ae0 v1 et v2, 36010981 « ni A ni B », 4bd92a32 k = 5, 82e6baff c = 5,
  fe6f5606). Contrôle : seuls `expectedErrors` et les specs changent. Simulation : 6 cibles, specs vertes sur le
  fichier, rouges sur la prod (preuve). Restent sans erreur prévue deux variations **non retenues** : 22332630 v2,
  82e6baff v1.
- 2026-12-18 : PR du lot #4219 mergée ; 7 brouillons créés en prod par David (worktree de rangement) ; migration
  `20261218055024_questions_1_series_independance_rangement_tags` (#4223), `db:migrate` par David, rangement vérifié
  (nœuds et points) ; relecture validée (« je valide ») ; `publier-lot` (7/7) et `update-published-questions`
  (6/6, relus conformes) par David.
- 2026-12-18 : fichier `scripts/series/chapitres/1_GEN-independance.json` (générateur
  `questions/series-1gen-independance-fichier.py`) : 19 séries,
  164 items (160 questions + 4 cartes). Simulation prod sans refus ; essai local (18 séries, la série « Deux épreuves
  indépendantes · Cours » ôtée de la copie : 56a8a031 absent en local), relance sans écriture, page prof 0 erreur de
  console. `--publier` par David : 19 enregistrées, 19 rattachées ; vérifié en prod (18 typées avec notion et
  partie, 1 en Préparation). PR #4232. Aucune Préparation d'un autre niveau à compléter (la 1re G n'en précède aucun).
