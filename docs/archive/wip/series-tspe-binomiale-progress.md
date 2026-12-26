# Chantier `series-tspe-binomiale` — séries « Je vérifie que j'ai compris », Loi binomiale (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-14, après #4064. Chantier clos, journal archivé._

- **État** : fait. 9 modèles neufs publiés, erreurs prévues ajoutées à 13 publiés, 24 séries rattachées au modèle de
  chapitre (0 chapitre lié, donc 0 publication) · **Prochaine action** : aucune · **En attente de David** : rien ·
  **Pièges en cours** : aucun · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Prévoir le nombre de succès sur plusieurs essais : la loi binomiale »**,
  `9af1f828-c0f4-4127-b89d-5efc607403e6`, grades `T_SPE`, statut `draft`. Chapitres de classe liés : **0**. Aucune
  série rattachée. Nom court du niveau : « Term Spé ».
- 26 points reliés (ADR 0055) :
  - épreuves indépendantes successives (`7f3ef718`) : TSPE-501, 505, 506, 612, 613, 615 ;
  - Probabilités conditionnelles (`87b911ae`) : TSPE-507, 616, 617 ;
  - schéma de Bernoulli (`77b8ebc6`) : TSPE-502, 503, 508 ;
  - expression de la loi (`45aaf8a1`) : TSPE-504, 614, 618, 509, 510, 619, 620, 512 (démonstration) ;
  - intervalle de fluctuation (`ebfc9230`) : TSPE-511, 514 (algorithme) ; Loi binomiale (`7f0932c3`) : 513
    (algorithme) ; échantillons (`b1201df6`) : 515 (algorithme) ;
  - approfondissements : loi géométrique (`ee1b508c`) TSPE-516 ; Autres lois (`5c6cb025`) TSPE-517 (Poisson).
- Hors chapitre (répartition validée) : espérance et variance de la binomiale (ch. 14), n-uplets et coefficients
  binomiaux (ch. 2), marche aléatoire (TSPE-535, 538, ch. 14).
- Le même chapitre de Tle comp. (`series-tcomp-binomiale`, 34 séries) a fourni beaucoup de modèles (Méthodes, tables).

## Inventaire (prod, publiés, 2026-12-14)

83 candidats exportés (rangés sous les nœuds du chapitre ou tagués d'un de ses points, tous niveaux, plus 11 de 1re spé
pour la Préparation), lus variation par variation. **70 retenus**, 26 écartés (liste `ECARTES` du fichier de
composition : espérance et variance, cartes de Tle comp. qui les donnent, n-uplets, indépendance de deux événements
de 1re spé, marche aléatoire, doublons).

- Points sans modèle propre : aucune carte (succession d'épreuves, épreuves quelconques, loi de Bernoulli et schéma,
  loi binomiale), aucun Cours sur le modèle des épreuves indépendantes (TSPE-501, 612) ni sur les probabilités cumulées
  (TSPE-619, 620), aucune Méthode « quel calcul ? » ni sur les seuils, aucune comparaison de deux probabilités de
  nombre de succès (TSPE-509).
- **Sans erreur prévue** (`pnpm question:specs`, variations retenues) : 13 modèles (`SANS_ERREUR`) : eb12ac14,
  883c9922, 5925e666, ea48f760, ecf4d46b, a4b9281f (partie 1 et démonstration) ; 13e2d419, 7d3632bb, 76b4061b,
  8d03f8c1 (Pour aller plus loin) ; a362079f, d683e906, 570f91d5 (Préparation, 1re spé). À compléter dans le lot.
- e7ee2fb2 (1re spé) écarté : `\textcolor` hors `$` signalé par `question:specs`.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-tspe-binomiale-composition.py`](../../wip/questions/series-tspe-binomiale-composition.py)
(24 séries dont 1 de Préparation, 199 questions comptées par script). Page à cocher, une fiche par série :
https://claude.ai/artifact/1gUz9LPkBjgBgDFtruKjzp (capacité `db`).

| Partie                               | Groupe                         | Notion                             | Types                                              |
| ------------------------------------ | ------------------------------ | ---------------------------------- | -------------------------------------------------- |
| Successions d'épreuves               | Épreuves indépendantes         | épreuves indépendantes successives | Cours · Méthodes · Applications · Problèmes        |
| Successions d'épreuves               | Épreuves quelconques           | Probabilités conditionnelles       | Cours · Méthodes · Applications · Problèmes        |
| Successions d'épreuves               | —                              | Probabilités conditionnelles       | Bilan (29)                                         |
| Schéma de Bernoulli et loi binomiale | Schéma de Bernoulli            | schéma de Bernoulli                | Cours · Applications                               |
| Schéma de Bernoulli et loi binomiale | Loi binomiale                  | expression de la loi               | Cours · Méthodes · Applications · Démo · Problèmes |
| Schéma de Bernoulli et loi binomiale | Seuil, comparaison, intervalle | Loi binomiale                      | Cours · Méthodes · Applications · Problèmes        |
| Schéma de Bernoulli et loi binomiale | Programmer la loi binomiale    | Loi binomiale                      | Algorithmes (6, hors bilan)                        |
| Schéma de Bernoulli et loi binomiale | —                              | Loi binomiale                      | Bilan (28)                                         |
| Schéma de Bernoulli et loi binomiale | Pour aller plus loin           | Autres lois                        | Problèmes (9, hors bilan)                          |
| Préparation                          | Variable aléatoire et loi      | —                                  | 9 questions de 1re spé                             |

Nœuds communs des bilans lus en base : épreuves indépendantes successives a pour parent Probabilités conditionnelles
(bilan 1) ; schéma de Bernoulli et expression de la loi ont pour parent Loi binomiale (bilan 2).

**9 modèles à écrire** (N1 à N9 du fichier de composition), tous `T_SPE` : 4 cartes (N1 succession d'épreuves
indépendantes, N4 épreuves quelconques, N5 loi de Bernoulli et schéma, N6 loi binomiale), N2 vrai ou faux sur le
modèle des épreuves indépendantes, N3 Méthode « quel calcul ? », N7 vrai ou faux sur les probabilités cumulées, N8
Méthode « quelle démarche ? » pour un seuil ou un intervalle, N9 comparer deux probabilités (chevalier de Méré).

Le titre « Term Spé · Seuils · … » existe déjà (ch. 1) : groupe nommé « Seuil, comparaison, intervalle ». 4ee9a359 v5
(seuil en Python) laissé de côté : le modèle est au bilan, et le script refuse un bilan qui reprend un modèle d'une série
Algorithmes.

### Questions posées à David

1. Ni espérance ni variance (Bernoulli, binomiale) : ch. 14, 1043c29e écarté bien qu'il soit relié à TSPE-502.
   Recommandation : oui.
2. `niveauxAcceptes: ["2", "1_SPE", "T_COMP"]`. Recommandation : oui.
3. Préparation : une série de 1re spé « Variable aléatoire et loi » ; arbres pondérés et probabilités totales dans la
   partie 1 (TSPE-615 à 617). Recommandation : oui.
4. Erreurs prévues des 13 modèles publiés à compléter dans le lot (dont 3 de 1re spé). Recommandation : oui.
5. « Optimisation » (TSPE-509) : pas de modèle à part, la surréservation en tient lieu. Recommandation : oui.

**Réponse de David (2026-12-14)** : « oui » au découpage, à la composition et aux 5 questions (aucune case décochée
sur la page à cocher).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-14)

Tous `T_SPE`, un point chacun. Cases à choix et vrai/faux écrites par l'auteur, cartes : pas d'erreur prévue (le
piège de chaque option va dans la correction). Case à écriture : trois erreurs prévues, vérifiées sur les tirages.

| N   | Série                                      | Ce qu'il demande                                                                                                                                                                                                                                                                 | Forme          | Point    | Erreurs prévues                                                                                                                                                         |
| --- | ------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| N1  | Épreuves indépendantes · Cours             | Carte : succession de $n$ épreuves indépendantes, univers produit, probabilité d'une liste de résultats = produit                                                                                                                                                                | carte          | TSPE-501 | —                                                                                                                                                                       |
| N2  | Épreuves indépendantes · Cours             | Vrai ou faux (4 var.) : deux lancers de dé indépendants ; tirages sans remise indépendants (faux) ; probabilité d'une liste = produit ; univers $\Omega_1 \times \Omega_2$                                                                                                       | vrai/faux      | TSPE-612 | —                                                                                                                                                                       |
| N3  | Épreuves indépendantes · Méthodes          | « Quel calcul ? » (4 var.) : on donne les données (arbre, indépendance) et la probabilité cherchée ($P(A\cap B)$, $P(B)$ par les probabilités totales, $P_B(A)$, liste de résultats) ; choisir la formule, sans calculer                                                         | choix simple   | TSPE-507 | —                                                                                                                                                                       |
| N4  | Épreuves quelconques · Cours               | Carte : épreuves non indépendantes, arbre pondéré, règles du produit le long d'un chemin et des probabilités totales                                                                                                                                                             | carte          | TSPE-615 | —                                                                                                                                                                       |
| N5  | Schéma de Bernoulli · Cours                | Carte : épreuve, loi et schéma de Bernoulli de paramètres $n$ et $p$ (sans espérance ni variance, ch. 14)                                                                                                                                                                        | carte          | TSPE-503 | —                                                                                                                                                                       |
| N6  | Loi binomiale · Cours                      | Carte : loi binomiale $\mathcal{B}(n;p)$, $P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}$                                                                                                                                                                                                    | carte          | TSPE-614 | —                                                                                                                                                                       |
| N7  | Seuil, comparaison, intervalle · Cours     | Vrai ou faux (4 var.) sur les probabilités cumulées : $P(X<k)=P(X\le k-1)$ ; $P(X\ge k)=1-P(X\le k-1)$ ; $P(X>k)=1-P(X\le k)$ ; $P(a\le X\le b)=P(X\le b)-P(X\le a-1)$, chaque fois une version fausse possible                                                                  | vrai/faux      | TSPE-619 | —                                                                                                                                                                       |
| N8  | Seuil, comparaison, intervalle · Méthodes  | « Quelle démarche ? » (3 var.) : plus petit $n$ tel que $P(X\ge 1)\ge 0{,}99$ (inéquation $1-(1-p)^n\ge 0{,}99$) ; plus petit $k$ tel que $P(X\le k)\ge 0{,}95$ (table des probabilités cumulées) ; intervalle $[a;b]$ qui contient $X$ avec une probabilité d'au moins $0{,}95$ | choix simple   | TSPE-511 | —                                                                                                                                                                       |
| N9  | Seuil, comparaison, intervalle · Problèmes | Comparer deux probabilités (2 var.) : v1 chevalier de Méré, au moins un 6 en 4 lancers contre au moins un double 6 en 24 lancers ; v2 2 succès sur 4 à $p=0{,}6$ contre 4 sur 8 à $p=0{,}5$. Deux valeurs à $10^{-3}$ près, puis la plus grande (choix)                          | saisie + choix | TSPE-509 | v1 : $(5/6)^4$ (complément oublié), $4\times\frac16$ (probabilités ajoutées), $(1/6)^4$ ; v2 : coefficient binomial oublié, $p^k$ seul, $P(X\le k)$ au lieu de $P(X=k)$ |

**Erreurs prévues de 13 modèles publiés** repris dans les séries (`export-question-templates.ts`, puis
`update-published-questions.ts --publier` lancé par David) : trois par case à écriture, vérifiées sur les tirages
(aucune qui coïncide avec la bonne réponse) ; un avertissement gardé seulement avec sa raison écrite ici.

| Modèle   | Titre                                                        | Niveaux         | Variations à compléter |
| -------- | ------------------------------------------------------------ | --------------- | ---------------------- |
| eb12ac14 | Arbre d'une succession : chemins, indépendance               | T_SPE           | v1                     |
| 883c9922 | Compléter l'arbre de trois épreuves                          | T_SPE           | v1, v2                 |
| 5925e666 | Deux ou trois tirages sans remise                            | T_SPE           | v1 à v3                |
| ea48f760 | Calculer avec des probabilités conditionnelles               | T_SPE           | v1 à v3                |
| ecf4d46b | Probabilités totales                                         | T_SPE, T_TECHNO | v1, v2                 |
| a4b9281f | Démontrer l'expression de la probabilité de k succès…        | T_SPE, T_TECHNO | v2                     |
| 13e2d419 | Loi géométrique : P(X = k), P(X ⩽ k), P(X > k)               | T_SPE, T_COMP   | v1 à v3                |
| 7d3632bb | Loi géométrique : absence de mémoire                         | T_SPE, T_COMP   | v1                     |
| 76b4061b | Loi géométrique : nombre moyen de tentatives                 | T_SPE, T_COMP   | v1                     |
| 8d03f8c1 | Loi de Poisson, limite de lois binomiales                    | T_SPE           | v1 à v3                |
| a362079f | Événements {X = a} et {X ⩽ a}                                | 1_SPE           | v3                     |
| d683e906 | Probabilités de la loi de X à partir d'un arbre pondéré      | 1_SPE, 1_TECHNO | v2, v4                 |
| 570f91d5 | Probabilité d'un événement du type X ≥ a, X < a ou a ≤ X ≤ b | 1_SPE           | v1 à v4                |

Le lot part sans l'avertissement « aucune erreur prévue » de `question:specs`, ou chaque reste est expliqué ici.

**Réponse de David (2026-12-14)** : « oui » à la phase 0.

## Lot écrit (2026-12-14)

- Worktree `../ubumaths-wt-series-tspe-binomiale`, branche `feat/series-tspe-binomiale`.
- **9 neufs** : générateur `docs/wip/questions/series-tspe-binomiale.py` → `scripts/questions/tspe-series-binomiale/`.
  `question:specs` 9/9 (code 0, specs vertes, tirages réussis, aucun avertissement) ; `create-questions` en simulation
  contre la prod : 9 à créer, 0 déjà en base. Essai en base locale (copie) : 9 créés ; aperçus admin des 9 (`pnpm voir
--compte admin --chrome`) : 0 erreur de console. Retouche vue à l'écran : les choix de N9 nomment les jeux et les
  joueurs (« le jeu A », « Ana ») au lieu de répéter les données.
- **Erreurs prévues des 13 publiés** (agent `pedagogy-expert`, revérifié) : 105 erreurs, une spec chacune ; instantané
  `scripts/questions/tspe-series-binomiale-publies/`, générateur `docs/wip/questions/series-tspe-binomiale-erreurs.py`
  → `scripts/questions/tspe-series-binomiale-erreurs/`, lot `binomiale-erreurs-tspe` de `update-published-questions.ts`.
  13/13 verts ; contrôle par script : seuls `expectedErrors` et des specs en fin de `testSpecs` changent ; tous les
  tirages énumérés (1 493 799) : aucune erreur égale à la bonne réponse. Simulation : 13 cibles, preuves rouges.
  - **Deux erreurs seulement** (les autres candidates égalent la réponse sur un tirage) : 883c9922 v2 case 2,
    8d03f8c1 v3 case 1, 7d3632bb, 76b4061b, 570f91d5 v2. Raisons dans la docstring du générateur.
  - Avertissements restants, hors des variations retenues dans les séries : a362079f v1, v2 ; d683e906 v1, v3.
- **Fichier des séries** : générateur `docs/wip/questions/series-tspe-binomiale-fichier.py` (ids des 71 publiés lus en
  prod). Total réel : **198 questions**, et non 199 comme annoncé dans la composition (compte refait par le générateur ;
  les séries n'ont pas changé). Essai local sur une copie (ids locaux des 9 neufs, publiés en local) : chapitre d'essai
  `b1a0b1a0-…-c1` de la classe locale de Tle spé, lié au modèle `9af1f828` (présent en local), Préparation du chapitre
  reliée à celle du modèle ; 24 enregistrées, 24 rattachées, 24 publiées ; relance : 0 écriture ; vu côté prof (`pnpm
voir --compte prof --ordi --chrome`) : Préparation, deux parties, groupes, Pour aller plus loin puis Bilan en fin de
  partie 2, 0 erreur de console.

## Brouillons en prod, migration, PR (2026-12-14)

- David a créé les 9 brouillons en prod (`create-questions --publier`) : 9 créés, 0 mis à jour.
- `migration-rangement.ts` : 9 « rangé », aucun refus → `20261214105031_questions_tspe_series_binomiale_rangement_tags.sql`.
  Test `migrations-rangement-tags.test.ts` rouge sans elle (5 échecs), vert avec. Question d'accès : personne ne lit rien
  de neuf (brouillons). `security-auditor` : aucun finding (copie conforme de la migration sœur des angles de 6e hors
  ids ; prod mesurée : 9 brouillons sans nœud ni tag).
- Fusion de `main` : conflit sur le commentaire des lots de `update-published-questions.ts`, les deux lots gardés,
  simulation 13 cibles.
- PR #4058 mergée par `pr:merger`. Prod (lecture) : notre migration seule en attente.
- `db:migrate` par David : la nôtre seule appliquée. Vérifié en prod : 9 modèles, 9 rangés, 9 tagués (un point
  chacun, celui de la phase 0), 9 brouillons. Ce sont les seuls brouillons de Tle spé.
- Relecture des 9 brouillons : validée par David (« je valide », 2026-12-14). `publier-lot` en simulation : 9 passent.
- Publication des 9 par David (`publier-lot --publier`) : 9/9, statut relu. `update-published-questions --lot
binomiale-erreurs-tspe --publier` par David : 13 cibles, 13 modifiées, relues conformes.

## Fichier des séries (2026-12-14)

- Worktree `../ubumaths-wt-series-tspe-binomiale-fichier`. Générateur → `scripts/series/chapitres/T_SPE-binomiale.json` :
  24 séries (23 du bloc, 1 de Préparation), 198 questions, `niveauxAcceptes: ["2", "1_SPE", "T_COMP"]`,
  `niveauxPreparation: ["1_SPE"]`. Simulation contre la prod : 24 prêtes, 0 refus, 0 chapitre lié.
- Écriture en prod par David : 24 enregistrées, 24 rattachées, 0 publication. Vérifié en prod (lecture seule) : 24 séries
  rattachées au modèle `9af1f828`, 23 typées avec notion et partie, 1 de Préparation.
- PR #4064 mergée par `pr:merger`.

## Fin

- Journal d'année : chapitre 9 coché, ligne « Préparations à revoir » remplie.
- Préparations des autres années : la Tle spé est la dernière année, aucune Préparation suivante à relire.
- Skill `series-chapitre` : 4 pièges ajoutés (total de la composition, vrai modèle de chapitre en base locale, options
  d'un choix comparatif, worktree retiré par `pr:merger`).
