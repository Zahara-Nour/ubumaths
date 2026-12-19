# Chantier `series-tspe-grands-nombres` — séries « Je vérifie que j'ai compris », Loi des grands nombres (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-15, chantier clos._

- **État** : **fait**. 14 modèles neufs publiés, erreurs prévues de 20 publiés en prod, 28 séries enregistrées et
  rattachées au modèle de chapitre (#4127, #4134) · **Prochaine action** : aucune · **En attente de David** : rien ·
  **Pièges** : modèle de chapitre en `draft`, sans chapitre de classe lié : les séries ne sont publiées nulle part
  tant qu'une classe n'est pas liée · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Dompter le hasard à grande échelle : la loi des grands nombres »**,
  `ca3db65f-d553-4971-af74-0c343696abc3`, grades `T_SPE`, `draft`. Chapitres de classe liés : **0**. Aucune série.
  Dernier chapitre de l'année.
- 27 points reliés (ADR 0055) :
  - espérance et variance d'une somme (`8e93b86a`) : TSPE-518, 519, 520, 521, 525, 526, 527, 529 (approfondissement) ;
  - espérance et variance de la binomiale (`aa1217ed`, sous Loi binomiale) : TSPE-522, 621, 528 et 623 (démonstrations) ;
  - échantillons (`b1201df6`) : TSPE-523, 524, 622 ;
  - Bienaymé-Tchebychev (`3dfa48d4`) : TSPE-530, 534 et 624 (algorithmes) ;
  - inégalité de concentration (`b1884eb8`) : TSPE-531, 533 ;
  - loi des grands nombres (`33ccee06`) : TSPE-532, 536 (algorithme), 539 (approfondissement) ;
  - épreuves indépendantes successives (`7f3ef718`, ch. 9 dans l'arbre) : TSPE-535 (algorithme), 538 (approfondissement) ;
  - estimation d'une proportion (`61acfd7a`, Statistiques) : TSPE-537 (approfondissement).
- Nœuds communs lus en base : « Sommes et concentration » (`4b942a44`) porte sommes, échantillons, BT, concentration et
  loi des grands nombres ; « espérance et variance » est sous « Loi binomiale » (`7f0932c3`) ; leur nœud commun est
  « Probabilités » (`99d61abc`).

## Inventaire (prod, publiés, 2026-12-15)

34 modèles publiés rangés sous les nœuds du chapitre ou tagués d'un de ses points, plus 5 de Bernoulli (ch. 9 de Tle
comp.) et 23 de 1re spé (espérance, variance, pour la Préparation) : 57 exportés, lus variation par variation,
`question:specs` sur chacun. **37 retenus** ; écartés : liste `ECARTES` du fichier de composition.

- Chaque point du BO a au moins un modèle. Manquent les cartes (somme et linéarité, variance d'une somme, E et V de la
  binomiale, échantillon, Bienaymé-Tchebychev, concentration, loi des grands nombres), les Méthodes, deux vrai ou faux
  de Cours et trois problèmes : **14 neufs** (N1 à N14).
- **Sans erreur prévue** sur une case à écriture (variations retenues) : **20 modèles** (`SANS_ERREUR`), presque tous
  ceux du chapitre. À compléter dans le lot.
- `ec2ccb2b` (1re spé) écarté : `\textcolor` hors `$`, `question:specs` en code 1.
- `b107cbf1`, `c1e35c06` (simuler un échantillon) : déjà dans les Algorithmes du ch. 9.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-tspe-grands-nombres-composition.py`](../../wip/questions/series-tspe-grands-nombres-composition.py)
(27 séries du bloc, 157 questions ; 1 Préparation, 8 questions ; compte du script). Page à cocher, une fiche par modèle
publié retenu, dans l'ordre des séries : https://claude.ai/artifact/Qc4EGMGWVAEwjijMQmgNR3 (capacité `db`).

| Partie                                | Groupe (rangement)                                                   | Types · questions                                         | À écrire  |
| ------------------------------------- | -------------------------------------------------------------------- | --------------------------------------------------------- | --------- |
| Sommes de variables aléatoires        | Somme et linéarité (espérance et variance d'une somme)               | Cours 4 · Méthodes 4 · Applications 9                     | N1, N2    |
| Sommes de variables aléatoires        | Variance d'une somme (espérance et variance d'une somme)             | Cours 4 · Applications 8 · Problèmes 3                    | N3, N4    |
| Sommes de variables aléatoires        | Espérance et variance de la loi binomiale (espérance et variance)    | Cours 2 · Applications 9 · Démonstrations 8 · Problèmes 3 | N5, N6    |
| Sommes de variables aléatoires        | Échantillons (échantillons)                                          | Cours 5 · Applications 4                                  | N7, N8    |
| Sommes de variables aléatoires        | Pour aller plus loin (espérance et variance d'une somme), hors bilan | Problèmes 5                                               | —         |
| Sommes de variables aléatoires        | Bilan (Probabilités)                                                 | 18                                                        | —         |
| Concentration, loi des grands nombres | Inégalité de Bienaymé-Tchebychev (Bienaymé-Tchebychev)               | Cours 5 · Applications 6                                  | N9, N10   |
| Concentration, loi des grands nombres | Probabilité d'un écart à np (Bienaymé-Tchebychev)                    | Algorithmes 6                                             | —         |
| Concentration, loi des grands nombres | Comparer avec Bienaymé-Tchebychev (Bienaymé-Tchebychev)              | Algorithmes 6                                             | —         |
| Concentration, loi des grands nombres | Inégalité de concentration (inégalité de concentration)              | Cours 1 · Méthodes 4 · Applications 5 · Problèmes 3       | N11 à N13 |
| Concentration, loi des grands nombres | Loi des grands nombres (loi des grands nombres)                      | Cours 4 · Algorithmes 6                                   | N14       |
| Concentration, loi des grands nombres | Marche aléatoire (épreuves indépendantes successives)                | Algorithmes 6                                             | —         |
| Concentration, loi des grands nombres | Pour aller plus loin (Sommes et concentration), hors bilan           | Problèmes 12                                              | —         |
| Concentration, loi des grands nombres | Bilan (Sommes et concentration)                                      | 7                                                         | —         |
| Préparation                           | Espérance, variance, écart type (rappels de 1re)                     | 8 questions de 1re spé                                    | —         |

Titres de groupe grepés dans `scripts/series/chapitres/T_SPE-*.json` : aucun déjà pris.

### Questions posées à David

1. Espérance et variance de la binomiale (laissées au ch. 9) ici, avec leurs deux démonstrations. Recommandation : oui.
2. `niveauxAcceptes: ["1_SPE", "T_COMP"]` (Préparation ; Bernoulli de Tle comp.). Recommandation : oui.
3. Erreurs prévues de 20 modèles publiés à compléter dans le lot. Recommandation : oui.
4. « Pour aller plus loin » de la partie 2 : 12 questions (un modèle par approfondissement du BO, 4 variations
   chacun). Recommandation : la garder entière.
5. Bilan 1 de notion « Probabilités » (nœud commun lu en base). Recommandation : oui.
6. Marche aléatoire (Algorithmes et approfondissement) dans la partie 2, comme au BO, ses modèles restant rangés sous
   « épreuves indépendantes successives ». Recommandation : oui.

**Réponse de David (2026-12-15)** : « oui » au découpage, à la composition et aux 6 questions (aucune case décochée
sur la page à cocher).

## Lot des modèles : phase 0 (validation 3, validée le 2026-12-15)

Réponse de David : « oui » (2026-12-15).

Tous `T_SPE`, un point chacun, rangés sous le nœud de leur point (`node_id` lu en base). Titres grepés en prod : aucun
déjà pris. Cartes, cases à choix et vrai/faux écrits par l'auteur : pas d'erreur prévue (le piège de chaque option va
dans la correction). Case à écriture : trois erreurs prévues, vérifiées sur les tirages.

| N   | Titre                                                                     | Série                                  | Ce qu'il demande                                                                                                                                                                              | Forme        | Point    | Erreurs prévues                                                                                                                                 |
| --- | ------------------------------------------------------------------------- | -------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| N1  | Cours : somme de variables aléatoires et linéarité de l'espérance (carte) | Somme et linéarité · Cours             | Carte : X + Y, E(X + Y) = E(X) + E(Y), E(aX) = aE(X), sans hypothèse d'indépendance ; exemple de deux dés                                                                                     | carte        | TSPE-519 | —                                                                                                                                               |
| N2  | Méthode : quelle propriété pour l'espérance ou la variance d'une somme ?  | Somme et linéarité · Méthodes          | Choix (4 var.) : E d'une somme → linéarité ; V d'une somme de variables non indépendantes → on ne peut pas conclure ; nombre de succès → somme de variables de Bernoulli ; V(aX + b) → a²V(X) | choix simple | TSPE-525 | —                                                                                                                                               |
| N3  | Cours : variance d'une somme de variables indépendantes (carte)           | Variance d'une somme · Cours           | Carte : X, Y indépendantes → V(X + Y) = V(X) + V(Y) ; V(aX) = a²V(X) ; σ(aX) = \|a\|σ(X) ; σ ne s'additionne pas                                                                              | carte        | TSPE-520 | —                                                                                                                                               |
| N4  | Problème : espérance et écart type d'un total de variables indépendantes  | Variance d'une somme · Problèmes       | 3 var., deux cases (E puis σ ou V) : gain total de n parties d'un jeu (loi donnée) ; score dé + pièce ; temps total de deux trajets indépendants                                              | saisie       | TSPE-527 | E : n oublié, valeurs ajoutées sans les probabilités, n × une seule valeur ; σ : nσ(G) (σ additionnés), nV(G) (racine oubliée), σ(G) (n oublié) |
| N5  | Cours : espérance et variance de la loi binomiale (carte)                 | E et V de la loi binomiale · Cours     | Carte : X = X₁ + … + Xₙ, Xᵢ de Bernoulli indépendantes ; E(Xᵢ) = p, V(Xᵢ) = p(1 − p) ; E(X) = np, V(X) = np(1 − p), σ(X) = √(np(1 − p))                                                       | carte        | TSPE-621 | —                                                                                                                                               |
| N6  | Problème : loi binomiale et transformation affine                         | E et V de la loi binomiale · Problèmes | 3 var., deux cases (E puis σ) : QCM noté +1 / −0,5 (N = 1,5X − 0,5n) ; coût d'un lot de pièces défectueuses ; surréservation (passagers présents)                                             | saisie       | TSPE-522 | E : np (transformation oubliée), a·np (b oublié), np + b ; σ : σ(X) (a oublié), a²np(1 − p) (variance), \|a\|np(1 − p) (racine oubliée)         |
| N7  | Cours : échantillon de taille n, somme et moyenne (carte)                 | Échantillons · Cours                   | Carte : X₁, …, Xₙ indépendantes de même loi (μ, V) ; Sₙ et Mₙ ; E(Sₙ) = nμ, V(Sₙ) = nV ; E(Mₙ) = μ, V(Mₙ) = V/n, σ(Mₙ) = σ/√n                                                                 | carte        | TSPE-622 | —                                                                                                                                               |
| N8  | Cours : vrai ou faux sur la somme et la moyenne d'un échantillon          | Échantillons · Cours                   | Vrai/faux (4 var.) : V(Mₙ) = V/n² (faux) ; σ(Mₙ) = σ/√n (vrai) ; E(Mₙ) dépend de n (faux) ; les Xᵢ sont indépendantes et de même loi (vrai)                                                   | vrai/faux    | TSPE-523 | —                                                                                                                                               |
| N9  | Cours : l'inégalité de Bienaymé-Tchebychev (carte)                        | Bienaymé-Tchebychev · Cours            | Carte : énoncé ; δ = kσ → P(\|X − μ\| ⩾ kσ) ⩽ 1/k² ; majorant universel, loin d'être optimal (2σ : ⩽ 1/4, souvent ≈ 0,05)                                                                     | carte        | TSPE-530 | —                                                                                                                                               |
| N10 | Cours : vrai ou faux sur l'inégalité de Bienaymé-Tchebychev               | Bienaymé-Tchebychev · Cours            | Vrai/faux (4 var.) : elle donne la valeur de la probabilité (faux) ; elle vaut pour tout δ > 0 (vrai) ; P(\|X − μ\| < δ) ⩾ 1 − V/δ² (vrai) ; un majorant ⩾ 1 n'apprend rien (vrai)            | vrai/faux    | TSPE-530 | —                                                                                                                                               |
| N11 | Cours : l'inégalité de concentration (carte)                              | Inégalité de concentration · Cours     | Carte : P(\|Mₙ − μ\| ⩾ δ) ⩽ V/(nδ²) ; Bienaymé-Tchebychev appliquée à Mₙ ; taille d'échantillon : n ⩾ V/(αδ²)                                                                                 | carte        | TSPE-531 | —                                                                                                                                               |
| N12 | Méthode : Bienaymé-Tchebychev ou concentration, quelle démarche ?         | Inégalité de concentration · Méthodes  | Choix (4 var.) : X donnée → BT ; moyenne d'un échantillon → concentration ; trouver n → résoudre V/(nδ²) ⩽ α ; minorer P(\|M − μ\| < δ) → passer au contraire                                 | choix simple | TSPE-533 | —                                                                                                                                               |
| N13 | Problème : taille d'échantillon en contexte                               | Inégalité de concentration · Problèmes | 3 var. : contrôle de fabrication (p connu, δ, risque α) → plus petit n ; temps d'attente (σ connu) → plus petit n ; n donné → précision δ garantie                                            | saisie       | TSPE-533 | n : V/(αδ²) arrondi par défaut, V/(αδ) (δ non au carré), V/(α²δ) ; δ : V/(nα) (racine oubliée), √(V/n) (α oublié), √(Vα/n)                      |
| N14 | Cours : la loi des grands nombres (carte)                                 | Loi des grands nombres · Cours         | Carte : pour tout δ > 0, P(\|Mₙ − μ\| ⩾ δ) → 0 ; la fréquence d'un événement se rapproche de sa probabilité ; ce n'est pas « Mₙ = μ pour n grand »                                            | carte        | TSPE-532 | —                                                                                                                                               |

**Erreurs prévues de 20 modèles publiés** repris dans les séries (`export-question-templates.ts`, puis
`update-published-questions.ts --publier` lancé par David) : trois par case à écriture, vérifiées sur les tirages (aucune
qui coïncide avec la bonne réponse) ; un avertissement gardé seulement avec sa raison écrite ici. Variations depuis 0.

| Modèle   | Titre                                                         | Série                                   | Variations à compléter |
| -------- | ------------------------------------------------------------- | --------------------------------------- | ---------------------- |
| c413489d | Loi de la somme de deux variables                             | Somme et linéarité · Applications       | v0, v1                 |
| 7974722d | Espérance de aX + bY : linéarité                              | Somme et linéarité · Applications       | v0                     |
| e8e14e8f | Écrire une variable comme somme                               | Somme et linéarité · Applications       | v1 à v3                |
| 71cb8ab7 | Somme de variables aléatoires indépendantes : variance        | Variance d'une somme · Applications     | v0 à v3                |
| 32bf80ae | Variance de aX + b : V(aX) = a²V(X)                           | Variance d'une somme · Applications     | v0 à v3                |
| 040b57c3 | Démontrer l'espérance de la loi binomiale                     | E et V de la binomiale · Démonstrations | v0, v2                 |
| 3e797f0a | Démontrer la variance de la loi binomiale                     | E et V de la binomiale · Démonstrations | v0, v2                 |
| de8fa591 | Échantillon de taille n : espérance de Sₙ                     | Échantillons · Applications             | v0                     |
| aced2e6c | Échantillon de taille n : variance et écart type de Sₙ et Mₙ  | Échantillons · Applications             | v0 à v2                |
| 81353e4d | E(XY) = E(X)E(Y) et variance d'une somme                      | Partie 1 · Pour aller plus loin         | v1 à v3                |
| 0943e867 | Inégalité de Bienaymé-Tchebychev                              | Bienaymé-Tchebychev · Applications      | v0 à v3                |
| 95f73515 | Inégalité de concentration : majorant                         | Concentration · Applications            | v0                     |
| 91db0034 | Inégalité de concentration : taille d'échantillon             | Concentration · Applications            | v0, v1                 |
| daa7f4e5 | Probabilité de l'écart à pn en Python                         | Écart à np · Algorithmes                | v0                     |
| d01b1293 | Comparer avec Bienaymé-Tchebychev en Python                   | Comparer avec BT · Algorithmes          | v0                     |
| a24cffa6 | Écart type des moyennes d'échantillons en Python              | Loi des grands nombres · Algorithmes    | v1                     |
| 957c2012 | Simuler une marche aléatoire en Python                        | Marche aléatoire · Algorithmes          | v2                     |
| 7f9366af | Marche aléatoire et loi binomiale                             | Partie 2 · Pour aller plus loin         | v0 à v2                |
| 38c8774e | Estimer une proportion par l'inégalité de Bienaymé-Tchebychev | Partie 2 · Pour aller plus loin         | v1 à v3                |
| f55ce309 | Concentration : sondage, sex ratio, demi-vie                  | Partie 2 · Pour aller plus loin         | v0 à v2                |

Le lot part sans l'avertissement « aucune erreur prévue » de `question:specs`, ou chaque reste est expliqué ici.

## Lot écrit (2026-12-15)

- Générateur [`questions/series-tspe-grands-nombres.py`](../../wip/questions/series-tspe-grands-nombres.py) → 14 fichiers dans
  `scripts/questions/tspe-series-grands-nombres/`. `question:specs` : 14 en code 0, specs vertes, tirages réussis, aucun
  avertissement. Deux messages réécrits par le juge (`1-\alpha` → `1 - \alpha` ; formule de N6 v2 remplacée par des mots).
- Simulation `create-questions` contre la prod : 14 à créer, 0 déjà en base.
- Essai local (copie, ids locaux) : 14 créés ; aperçus admin des 14 (`pnpm voir --compte admin`) : 0 erreur de console
  (sauf le script d'analytique de Vercel, 403). Le verso d'une carte s'affiche en miroir dans la capture WebKit, pas en
  Chromium ; le composant a déjà `-webkit-backface-visibility`.
- Fichier des séries : générateur [`questions/series-tspe-grands-nombres-fichier.py`](../../wip/questions/series-tspe-grands-nombres-fichier.py)
  (ids des 37 publiés lus en prod) : **28 séries, 165 items** (157 du bloc, cartes comprises, + 8 de Préparation).
  Essai local sur une copie : vrai modèle `ca3db65f` présent en local, chapitre d'essai `9a0d0e55-…-c1` dans la classe
  locale de Tle spé, Préparation reliée à celle du modèle ; 28 enregistrées, 28 rattachées, 28 publiées ; relance :
  0 écriture ; vu côté prof (`--ordi --chrome`) : deux parties, groupes, Pour aller plus loin puis Bilan, Non classé
  vide, 0 erreur de console.
- Erreurs prévues des 20 publiés : instantané `scripts/questions/tspe-series-grands-nombres-publies/`, lot
  `grands-nombres-erreurs-tspe` déclaré dans `update-published-questions.ts` (sortie
  `scripts/questions/tspe-series-grands-nombres-erreurs/`).
- Erreurs prévues des 20 publiés : deux générateurs, un par partie
  ([`…-erreurs-a.py`](../../wip/questions/series-tspe-grands-nombres-erreurs-a.py),
  [`…-erreurs-b.py`](../../wip/questions/series-tspe-grands-nombres-erreurs-b.py)), écrits par deux agents `pedagogy-expert`.
  Chaque erreur est vérifiée en fractions exactes sur tous les tirages (ni la bonne réponse, ni une autre erreur
  active) ; celles qui coïncideraient sur quelques tirages sont gardées par `{{if}}`. Messages en mots, sans formule.
  **148 erreurs** ajoutées, 3 par case (4 sur `f55ce309` v1). Aucune case à écriture laissée sans erreur ; les cases
  sans erreur sont des choix ou des étapes à ranger.
- Contrôle (mon script, refait après les agents) : sur les 20, seuls `expectedErrors` (ajouts) et `testSpecs` (ajouts à
  la fin) changent ; `question:specs` 20/20 en code 0, specs vertes, aucun avertissement « aucune erreur prévue ».
- Simulation `update-published-questions --lot grands-nombres-erreurs-tspe` contre la prod : 20 cibles « à modifier :
  variations, testSpecs », specs vertes ; preuves rouges : les 148 specs ajoutées échouent sur le contenu actuel.

## Brouillons en prod, migration, PR (2026-12-15)

- PR #4127 ouverte (contenu : pas de revue de code). David a créé les 14 brouillons en prod (`create-questions
--publier`) : 14 créés, 0 mis à jour ; ids commités.
- `migration-rangement.ts` : 14 « rangé », aucun refus → `20261215104555_questions_tspe_series_grands_nombres_rangement_tags.sql`.
  Test `migrations-rangement-tags.test.ts` rouge sans elle (5 échecs, tous sur ce fichier), vert avec (753 tests).
  Question d'accès : personne ne lit rien de neuf (brouillons, aucune policy changée). Prod (lecture) : 14 brouillons
  `T_SPE`, sans nœud ni point.
- `security-auditor` : aucun finding bloquant ; additive, gardes « tout ou rien » et rollback justes, aucune donnée
  d'élève, identique à la migration sœur de la Loi binomiale hors ids. Non bloquant : 4 migrations d'autres chantiers
  (`20261215101126`, `…101133`, `…101320`, `…101717`) sont sur `main` sans être en prod ; `db:migrate` les pousserait.
- CI : « Garde SECURITY DEFINER » rouge une fois (runner : port 54322 déjà pris, Supabase pas démarré), relancé ;
  conflit avec `main` sur la liste des lots de `update-published-questions.ts`, les deux gardés (simulation : 20
  cibles). PR #4127 mergée par `pr:merger`.
- Prod (lecture) : seule notre migration est en attente ; les 4 des autres chantiers ont été appliquées par leurs
  sessions. `20261215105336` (plus récente) est déjà en prod : `db push --include-all --dry-run` ne pousserait que
  `20261215104555`.
- `db push --linked --include-all` par David : notre migration **et** `20261215110605` (chantier
  `bascule-fraction-signe`, mergée entre ma simulation et le push ; son code #3595/#3598 était déjà en production, garde
  « tout ou rien » passée). Prod (lecture) : nos 14 modèles rangés, un point chacun (celui de la phase 0), brouillons.
- Relecture des 14 brouillons : validée par David (« je valide », 2026-12-15). `publier-lot` en simulation : 14 passent.
  `update-published-questions --lot grands-nombres-erreurs-tspe` resimulé depuis `main` : 20 cibles, specs vertes.
- Publication des 14 par David (`publier-lot --publier`) : 14/14, statut relu. `update-published-questions --lot
grands-nombres-erreurs-tspe --publier` par David : 20 cibles, 20 modifiées, relues conformes.

## Fichier des séries (2026-12-15)

- Worktree `../ubumaths-wt-series-tspe-grands-nombres-fichier` (créé depuis `origin/main` : le dépôt principal était au
  milieu d'un commit d'une autre session). Générateur → `scripts/series/chapitres/T_SPE-grands-nombres.json` : 28
  séries (27 du bloc, 1 de Préparation), 165 items, `niveauxAcceptes: ["1_SPE", "T_COMP"]`,
  `niveauxPreparation: ["1_SPE"]`. Simulation contre la prod : 28 prêtes, 0 refus, 0 chapitre lié.
- `creer-series-chapitre --publier` par David : 28 enregistrées, 28 rattachées au modèle, 0 publication (aucun chapitre
  de classe lié). Prod (lecture) : 28 séries, 28 rattachements ; les 27 du bloc ont notion et partie.
- PR #4134 mergée par `pr:merger`.

## Clôture (2026-12-15)

- `ec2ccb2b` (1re spé, publié, dans une série de `1_SPE-quantifier-le-hasard`) : `\textcolor` hors `$`, inscrit au
  registre (V297).
- Découpage recompté : 27 séries du bloc + 1 Préparation validées, 28 en prod.
- Journal d'année : chapitre 14 coché, ligne « Préparations à revoir » remplie. Tle spé est la dernière année : pas de
  Préparation d'un niveau suivant à relire.
- Skill `series-chapitre` : 3 pièges ajoutés (migration d'une autre session mergée entre la simulation `--dry-run` et
  le `db push` ; contrôle de CI rouge par le port 54322 du runner, à relancer quand le run est fini ; verso de carte en
  miroir dans `pnpm voir` WebKit).
- Docs produites : ce journal, `docs/wip/questions/series-tspe-grands-nombres*.py` (composition, lot, erreurs a et b,
  fichier). Rien de neuf dans `docs/systeme/`.
