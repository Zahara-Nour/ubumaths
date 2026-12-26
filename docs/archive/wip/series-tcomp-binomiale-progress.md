# Chantier `series-tcomp-binomiale` — séries « Je vérifie que j'ai compris », Loi binomiale (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-13, après #3995 — chantier clos._

- **État** : clos. 34 séries écrites en prod et rattachées au modèle de chapitre (#3995) ; 12 modèles neufs publiés ;
  erreurs prévues sur 44 publiés ; T45 inscrit au registre · **Prochaine action** : aucune (chapitre suivant :
  `/series-chapitre T_COMP`) · **En attente de David** : rien · **Pièges en cours** : aucun ; ceux du chapitre sont
  versés au skill `series-chapitre` · **Worktree / branche** : aucun.

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Prévoir le nombre de succès sur plusieurs essais : la loi binomiale »**,
  `3d30a181-6516-4df1-b270-f18f78f6e98a`, grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « Term Comp ».
- 29 points reliés : connaissances TCOMP-201, 330, 285, 357, 286, 358, 359, 287, 360, 288, 361, 362, 289, 290, 291,
  363, 292 ; capacités 295, 367, 296, 297, 299, 300, 302, 303 ; démonstrations 304, 369, 305, 306. **Aucun point
  d'algorithme** : les seuls algorithmes sont les « Exemples d'algorithme » du thème « Répétition d'expériences »
  (triangle de Pascal, probabilités, intervalle, simulation).
- Hors chapitre : loi géométrique (ch. 7), seuils par ln (ch. 4).
- Arbre : Probabilités > Loi binomiale (schéma de Bernoulli, expression de la loi, espérance et variance,
  intervalle de fluctuation) ; Probabilités > Autres lois > loi uniforme discrète ; Probabilités > Probabilités
  conditionnelles ; Dénombrement > Combinaisons (coefficients binomiaux, triangle de Pascal) ; Ensembles > Cardinal
  et produit cartésien > produit cartésien.

## Inventaire (prod, publiés, 2026-12-13)

Chaque point a au moins un modèle publié. 117 candidats exportés (`export-question-templates.ts`) et lus variation
par variation (2de, 1re spé, Tle spé, Tle comp., Tle techno). **85 retenus**, 27 écartés (liste `ECARTES` du fichier
de composition : ln, loi géométrique, démonstrations et formules de Tle spé, Tle techno seule, doublons).

Manquent : cartes de cours (loi de Bernoulli, loi uniforme, coefficients binomiaux, loi binomiale, formule de
Bayes), écart type d'une loi de Bernoulli, toutes les Méthodes propres à la loi binomiale, les problèmes du BO
(surréservation, test d'une pièce, décider avec l'espérance).

**Erreurs prévues** (`question:specs --file`, 10 tirages) : **44 des 85 retenus** n'en ont pas sur au moins une
case — à compléter dans le lot (règle du 2026-12-13) : bd9b293f ef34cc66 4ccf75c2 1043c29e 42bb2d66 f2ed0ea0
7e357962 d8c9cb60 d5780995 b535b8fd e82450c7 3cb90b97 b71b4874 07ebdcbe 4dcbae71 970dab52 04e65a91 ef3c495c 9fa1b0e9
4ff9d049 a95a9c0d 4943ca05 7a58b19e f0c8c1fc dbee4649 38001c3f bacd052e 6c80b4ec 96be181c a29488bc 88d644e6 9d7c4d98
1cfc575d 5ba712bc 6dd2f133 69a05f98 f3e68e4b 4016b05c a9c71276 94b22887 2c116f4d 77d6fedc 8354a0e7 6fbc355c.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-tcomp-binomiale-composition.py`](../../wip/questions/series-tcomp-binomiale-composition.py)
(33 séries + 1 de Préparation, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher,
une fiche par modèle rangée par série : https://claude.ai/artifact/HYtvsTREg3qDBaQKWTFNxK (capacité `db`).

| Partie                          | Groupes (rangement) · types                                                                                                                                                                                                  | Séries | À écrire |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Épreuves répétées            | n-uplets (produit cartésien) C A · Loi de Bernoulli (schéma de Bernoulli) C A Démo · Schéma de Bernoulli C A P · Loi uniforme (loi uniforme discrète) C A Démo · Bilan (22, notion Probabilités)                             | 12     | 4        |
| 2. Loi binomiale                | Coefficients binomiaux (Combinaisons) C A · Loi binomiale C M A P · Espérance et écart type (espérance et variance) A Démo P · Intervalle de fluctuation M P · Programmer la loi binomiale (Loi binomiale) Algo · Bilan (27) | 13     | 7        |
| 3. Probabilités conditionnelles | Arbres et probabilités totales C M A · Inverser le conditionnement C M A P · Bilan (29), tous rangés sous Probabilités conditionnelles                                                                                       | 8      | 1        |
| Préparation                     | Variables aléatoires et espérance (rappels de 1re) : `1544f4b2`, `8354a0e7` ×2, `6fbc355c` ×2, `74f338e2` ×2, `a3f92832` ×2, `52798214`                                                                                      | 1      | 0        |

34 séries, 294 questions, **12 modèles à écrire** : cartes de la loi de Bernoulli, de la loi uniforme, des
coefficients binomiaux, de la loi binomiale et de la formule de Bayes ; écart type d'une loi de Bernoulli ; « loi
uniforme ou non ? » ; méthodes « justifier qu'une variable suit une loi binomiale » et « quel calcul pour cette
probabilité ? » ; problème « décider avec l'espérance » ; méthode « plus petit k tel que P(X ⩽ k) ⩾ 1 − α » ;
problème « surréservation et test d'une pièce avec une table ».

Une série dépasse nettement la dizaine : Loi binomiale · Applications (12), qui porte les trois gestes du BO
(identifier n et p, calculer à la main, à la calculatrice et à la table) ; coupable en deux si David le préfère.

### Questions posées à David

1. Série Algorithmes « Programmer la loi binomiale » (10 questions de Tle spé : triangle de Pascal, Galton,
   surréservation), sans point d'algorithme relié au chapitre. Recommandation : la garder.
2. `niveauxAcceptes: ["2", "1_SPE", "T_SPE"]`. Recommandation : oui.
3. Préparation « Variables aléatoires et espérance (rappels de 1re) », `niveauxPreparation: ["1_SPE"]`.
   Recommandation : oui.
4. Partie 3 « Probabilités conditionnelles » faite surtout de modèles de 2de et de 1re spé. Recommandation : oui.
5. Notion des bilans 1 et 2 (groupes sans nœud commun) : « Probabilités ». Recommandation : oui.

### Réponse de David (2026-12-13)

« oui » au message qui reprenait la composition et les cinq recommandations : composition validée ; **1. oui**
(série Algorithmes gardée) ; **2. oui** (`niveauxAcceptes: ["2", "1_SPE", "T_SPE"]`) ; **3. oui** (Préparation,
`niveauxPreparation: ["1_SPE"]`) ; **4. oui** (partie 3) ; **5. oui** (bilans 1 et 2 sous « Probabilités »).

## Lot des modèles : phase 0 (proposée et validée le 2026-12-13)

**12 modèles neufs**, brouillons, `grades: ['T_COMP']`, **un point par modèle** (tous de Tle comp.). Cartes =
`courseCard`, chacune un modèle à part ; Méthodes = choix simple ou étapes à ranger, sans calcul ; chaque variation
a un coup de pouce ; chaque case, trois erreurs prévues (de vraies erreurs d'élèves). Titres distincts de la prod.
Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Loi de Bernoulli** (schéma de Bernoulli)

1. Carte « épreuve de Bernoulli : deux issues, succès de probabilité p ; X vaut 1 (succès) ou 0 ; P(X = 1) = p,
   P(X = 0) = 1 − p ; E(X) = p ; σ(X) = √(p(1 − p)) » — TCOMP-286
2. Écart type d'une loi de Bernoulli : p décimal choisi pour que σ tombe juste (0,1 → 0,3 ; 0,2 → 0,4 ; 0,5 → 0,5),
   p fraction en valeur exacte (1/4 → √3/4), dé à n faces en contexte (1/6 → √5/6) (case, 3 var.) ; erreurs :
   p(1 − p) (la variance), √p, √(1 − p) — TCOMP-359

**B. Loi uniforme** (loi uniforme discrète)

1. Carte « X uniforme sur {1, …, n} : chaque valeur a la probabilité 1/n ; E(X) = (n + 1)/2 ; exemple du dé à
   n faces » — TCOMP-285
2. Loi uniforme ou non ? numéro d'un dé équilibré à n faces (oui), somme de deux dés (non), dé truqué (non), numéro
   d'un jeton tiré dans un sac numéroté de 1 à n (oui) (choix simple, 4 var.) — TCOMP-285

**C. Coefficients binomiaux** (Combinaisons > coefficients binomiaux)

1. Carte « (n k) = nombre de chemins à k succès dans l'arbre d'un schéma de Bernoulli de taille n ; (n 0) = (n n)
   = 1, (n 1) = n ; symétrie (n k) = (n n−k) ; triangle de Pascal : chaque case est la somme des deux cases
   au-dessus » — TCOMP-288

**D. Loi binomiale**

1. Carte « X ~ B(n ; p) compte les succès d'un schéma de Bernoulli de taille n ; X prend les valeurs 0 à n ;
   P(X = k) = (n k) pᵏ (1 − p)ⁿ⁻ᵏ ; E(X) = np ; σ(X) = √(np(1 − p)) » — TCOMP-289 (Loi binomiale)
2. Justifier qu'une variable suit une loi binomiale : épreuve à deux issues ; succès de probabilité p ; répétée
   n fois, de façon identique et indépendante ; X compte les succès ; donc X ~ B(n ; p) (étapes à ranger, 2 var. :
   urne avec remise, prélèvement assimilé à un tirage avec remise) — TCOMP-367 (Loi binomiale)
3. Quel calcul pour cette probabilité ? P(X = k), n petit → la formule ; P(X = k), n grand → la calculatrice ;
   P(X ⩽ k) → probabilités cumulées ; P(X ⩾ k) → 1 − P(X ⩽ k − 1) ; « au moins un » → 1 − P(X = 0) (choix simple,
   5 var.) — TCOMP-297 (expression de la loi)

**E. Espérance et écart type**

1. Décider avec l'espérance : lot de n pièces défectueuses avec probabilité p, coût moyen des retours ; n billets
   vendus, passagers présents en moyenne et places vides ; QCM au hasard, note moyenne avec point retiré par
   mauvaise réponse (cases, 3 var.) ; erreurs : np(1 − p), n(1 − p), coût d'une seule pièce — TCOMP-300 (Variables
   aléatoires > espérance)

**F. Intervalle de fluctuation**

1. Plus petit k tel que P(X ⩽ k) ⩾ 1 − α : lire la table cumulée dans l'ordre, s'arrêter à la première valeur
   ⩾ 1 − α, conclure I = [0 ; k] ; variante intervalle [a ; b] avec P(X < a) ⩽ α/2 et P(X > b) ⩽ α/2 (étapes à
   ranger, 2 var.) — TCOMP-299
2. Surréservation et test d'une pièce avec une table donnée : sièges à prévoir pour que P(X ⩽ k) ⩾ 0,95 ;
   intervalle [a ; b] centré sur n/2 pour B(n ; 1/2), puis décision (pièce truquée ou non) ; stock à prévoir
   (cases, 3 var.) ; erreurs : k décalé d'un rang, α à la place de 1 − α, inégalité stricte — TCOMP-299

**G. Inverser le conditionnement** (Probabilités conditionnelles)

1. Carte « formule de Bayes : P_B(A) = P_A(B) × P(A) / P(B) ; P(B) par les probabilités totales ; P_B(A) ≠ P_A(B) :
   exemple du test de dépistage (valeur prédictive ≠ sensibilité) » — TCOMP-302

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → A2, B2 ; partie 2 → D2, D3, E1, F1,
F2 ; partie 3 → aucun.

**44 modèles publiés à compléter d'erreurs prévues** (export de la prod → `update-published-questions.ts`, lancé par
David), trois par case sans erreur, rien d'autre ne change :

- Partie 1 : `bd9b293f` (nombre d'issues : somme au lieu du produit, 2n au lieu de 2ⁿ) · `ef34cc66`, `4ccf75c2`
  (p et 1 − p échangés, 1/2, p(1 − p)) · `1043c29e` (p, 1 − p, √(p(1 − p))) · `42bb2d66`, `f2ed0ea0`, `7e357962`,
  `b535b8fd` (facteur oublié, somme au lieu du produit, 2n chemins, coefficient du nombre de chemins oublié) ·
  `d8c9cb60`, `d5780995`, `e82450c7` (« au moins un » par 1 − pⁿ ou n·p, nombre de chemins oublié, série et
  parallèle confondus) · `3cb90b97` (b − a au lieu de b − a + 1, (k − 1)/n) · `b71b4874` (n/2, n).
- Partie 2 : `07ebdcbe`, `4dcbae71`, `970dab52`, `04e65a91`, `ef3c495c`, `96be181c` (case voisine du triangle,
  ligne décalée, (n 0) = 0, (n 1) = 1, produit au lieu de somme) · `9fa1b0e9` (n et n + 1 confondus) · `4ff9d049`
  (p et 1 − p, n pris pour le nombre de faces ou de boules) · `a95a9c0d` (coefficient oublié, exposants échangés,
  1 − pⁿ) · `4943ca05`, `7a58b19e`, `f0c8c1fc`, `6c80b4ec`, `88d644e6` (décalage d'un rang dans la table, F(k) seul,
  α et 1 − α) · `dbee4649`, `38001c3f` (np(1 − p), np, variance au lieu de l'écart type) · `bacd052e`, `a29488bc`
  (bâton voisin, 1 − p).
- Partie 3 : `9d7c4d98`, `1cfc575d`, `5ba712bc`, `6dd2f133` (branche recopiée, somme au lieu du produit, un seul
  chemin) · `69a05f98`, `f3e68e4b`, `4016b05c`, `a9c71276`, `94b22887`, `2c116f4d`, `77d6fedc` (P_A(B) au lieu de
  P_B(A), division par l'effectif total, P(A ∩ B) seule).
- Préparation : `8354a0e7`, `6fbc355c` (moyenne des valeurs sans les probabilités, somme des probabilités, terme
  oublié).

Les messages d'erreur sont recopiés tels que `question:specs` les « obtient » ; une case où aucune erreur d'élève
ne se prévoit est nommée dans le journal.

## Lot écrit (2026-12-13)

- Générateur `docs/wip/questions/series-tcomp-binomiale.py` → `scripts/questions/tcomp-series-binomiale/` (12
  modèles). Ordre affiché des étapes à ranger (D2, F1) relu par `ranger-attendus.ts` : `3, 0, 1, 2`.
- `question:specs` 12/12 importables, sans avertissement, après deux retouches : messages d'erreurs prévues
  recopiés sous leur forme réécrite (`$p \left( 1 - p \right)$`, `$E \left( X \right) = p$`), `$` manquant
  autour d'un `\textcolor` de F2 (variations 1 et 3).
- Titres absents de la prod (MCP, lecture seule) ; `create-questions` en simulation : 12 à créer ; créés en
  base locale (copie, scratchpad) ; aperçus admin (`pnpm voir --chrome`, port 5177) de A1, A2, D2, D3, E1, F2, G1 :
  0 erreur de console.
- Instantané des 44 publiés : `scripts/questions/tcomp-series-binomiale-publies/` (export de prod) ; sortie
  `scripts/questions/tcomp-series-binomiale-erreurs/`, lot `binomiale-erreurs-tcomp` ajouté à
  `update-published-questions.ts`.

- Erreurs prévues des 44 publiés : 3 générateurs `series-tcomp-binomiale-erreurs-p1/2/3.py` (un agent par partie),
  357 erreurs, une spec chacune ; `question:specs` 44/44 code 0 sans avertissement ; contrôle par script : seuls
  `expectedErrors` et les specs ajoutées changent ; simulation `update-published-questions` : 44 cibles, aucun
  arrêt. Cases à moins de trois erreurs (faute de vraie erreur d'élève de plus) : `ef34cc66` v2 et v4, `f2ed0ea0`
  v1, `42bb2d66` v1 (1 erreur), `4dcbae71`, `04e65a91` v3, `970dab52`, `9fa1b0e9` v4, `4ff9d049` cases n,
  `dbee4649` v1.
- #3971 : `pr:merger` bloqué par le diff > 20 000 lignes (HTTP 406) ; contrôles lus (14 verts, 0 autre), merge par
  `gh pr merge --match-head-commit`.

## Brouillons en prod et rangement (2026-12-13)

- David a créé les 12 brouillons (`create-questions --publier`) : ids écrits sur la branche
  `data/series-tcomp-binomiale-rangement`. Il a écrit les erreurs prévues des 44 publiés
  (`update-published-questions --lot binomiale-erreurs-tcomp --publier`) : 44 modifiés, relus conformes.
- Migration `20261213113603_questions_tcomp_binomiale_rangement_tags.sql` (`migration-rangement.ts`) : 12 rangés et
  tagués. `migrations-rangement-tags.test.ts` : rouge sans (4 échecs, `select 1`), vert avec (560 réussis).
  `security-auditor` : aucun finding bloquant ; point faible antérieur relevé : la policy
  `question_template_points_read_authenticated` (`using (true)`) laisse un élève connecté voir les liens
  modèle ↔ point des brouillons (pas leur contenu), comme pour toutes les migrations sœurs.
- #3986 mergée. En attente en prod : la nôtre et `20261213113114` (géométrie repérée, 1re spé, autre session).

- `db:migrate` de David : prod déjà à jour (migrations poussées par une autre session) ; vérifié en prod : 12 modèles
  sur leur nœud avec leur point. T45 inscrit au registre (accord de David).
- Relecture dans `/dev/modeles?noeud=T_COMP&statut=draft` : validée par David, aucun verdict en base ;
  `publier-lot --publier` (David) : 12/12 publiés.

## Fichier des séries (2026-12-13)

- Générateur `docs/wip/questions/series-tcomp-binomiale-fichier.py` (ids, titres, nombres de variations lus en prod,
  MCP lecture seule) → `scripts/series/chapitres/T_COMP-binomiale.json` : 34 séries, 293 questions.
- **Écart à la composition** : `bacd052e` (diagramme en bâtons) ôté du bilan 2, qui passe à 26 questions : sa
  variation 2 est dans la série Algorithmes, et le script refuse dans un bilan tout modèle d'une série Algorithmes.
- Simulation contre la prod : 34 séries prêtes, 0 refus.
- Essai local (copie dans le scratchpad, `--modeles-par-titre`) : 20 modèles en brouillon publiés en local par SQL,
  5 niveaux T_COMP ajoutés en local (en retard sur la prod), 5 modèles absents ôtés de la copie (`42ff780b`,
  `d5780995`, `1220760b`, `a3aa8f4a`, `5035383b`), d'où la série « Loi binomiale · Problèmes » vidée et ôtée ; modèle
  de chapitre « (essai) » `c0c0…c0e1` lié au chapitre `c0c0…c0e2` (classe locale de Tle), « Préparation » avec
  `source_id`. 33 enregistrées, rattachées, publiées ; relance : 0 écriture. `pnpm voir` côté prof : Préparation
  dans sa section, trois parties, groupes, bilan en fin de partie, 0 erreur de console.

- Écriture en prod par David (`--publier`) : 34 enregistrées, 34 rattachées, 0 publication (aucun chapitre lié).
  Vérifié en prod : 34 séries, 1 en Préparation, aucune sans notion ni partie, 180 lignes et 293 questions (comme
  le fichier), variations retenues sur 19 séries. #3995 mergée (ids des séries).

## Journal

- 2026-12-13 : chapitre pris (premier non coché du journal d'année), inventaire, composition et page à cocher.
- 2026-12-13 : composition et questions 1 à 5 validées (« oui ») ; phase 0 du lot proposée.
- 2026-12-13 : phase 0 validée (« oui ») ; worktree ouvert ; 12 modèles neufs écrits et vérifiés ; erreurs prévues des 44 publiés en cours.
- 2026-12-13 : erreurs prévues des 44 publiés écrites et vérifiées ; #3971 mergée ; écritures en prod demandées à David.
- 2026-12-13 : brouillons et erreurs prévues écrits en prod par David ; #3986 (rangement) mergée ; `db:migrate` en attente de David.
- 2026-12-13 : publication des 12 (David) ; fichier des séries écrit, simulé, essayé en local ; écriture en prod demandée à David.
- 2026-12-13 : séries écrites en prod par David, vérifiées ; #3995 mergée ; chapitre coché dans `terminale-comp-progress.md` ; pièges versés au skill ; journal archivé.
