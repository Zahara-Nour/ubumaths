# Chantier `series-tcomp-geometrique` — séries « Je vérifie que j'ai compris », Loi géométrique (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-14, après #4069 — chantier clos._

- **État** : clos. 10 modèles neufs publiés ; 13 séries (86 questions) en prod, rattachées au modèle de chapitre
  (`scripts/series/chapitres/T_COMP-geometrique.json`) ; chapitre 7 coché dans `terminale-comp-progress.md` ·
  **Prochaine action** : aucune (chapitre suivant : `/series-chapitre T_COMP`) · **En attente de David** : rien ·
  **Pièges en cours** : modèle de chapitre sans chapitre de classe lié (séries publiées nulle part tant qu'aucune
  classe n'est liée) · **Worktree / branche** : aucun.

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Prévoir l'attente du premier succès : la loi géométrique »**,
  `d9e62784-857e-4fb6-b455-2aed529e2000`, grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune série.
- 9 points reliés : TCOMP-293 (définition), 364 (expression), 365 (espérance admise), 366 (représentation
  graphique), 294 (loi sans mémoire), 368 (identifier), 298 (P(X = k), P(X ⩽ k)), 301 (absence de mémoire en
  situation), 307 (démonstration possible : caractérisation par l'absence de mémoire).
- Aucun point d'algorithme ; « Exemple d'algorithme » du thème d'étude « Temps d'attente » : simulation d'une
  variable de loi géométrique à partir du schéma de Bernoulli.
- Arbre : Probabilités > Autres lois > loi géométrique ; Probabilités > Autres lois > absence de mémoire.

## Inventaire (prod, publiés, 2026-12-14)

12 modèles retenus (exportés, lus variation par variation) : `592249c4`, `6ed30b1a`, `13e2d419`, `162adccd`,
`ea8d7ae6`, `30b597c3` (v1), `76b4061b`, `fea56448` (v1, v4 : variations géométriques laissées par le ch. 3),
`c8e91340`, `7d3632bb`, `d3b10d41` (démonstration), `92efdd46` (v2, Python de 2de). Écarté : `88202a40` (loi
exponentielle, ch. 10). Préparation : 7 modèles de 2de et de 1re spé.

Manquent : les deux cartes de cours, toutes les Méthodes, le seuil par ln, l'espérance dans les deux sens, binomiale
ou géométrique, l'absence de mémoire en situation, les problèmes du thème « Temps d'attente », la simulation.

**Sans erreur prévue** (`question:specs`) : `13e2d419` (3 cases), `76b4061b`, `7d3632bb` → à compléter dans le lot.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-14)

Données : [`questions/series-tcomp-geometrique-composition.py`](../../wip/questions/series-tcomp-geometrique-composition.py).
Page à cocher, une fiche par modèle rangée par série : https://claude.ai/artifact/WYCsfdF8wdh3XYDuESYweD (capacité `db`).

Une partie, « Loi géométrique » :

| Groupe (rangement)                           | Types · questions                                                  | À écrire          |
| -------------------------------------------- | ------------------------------------------------------------------ | ----------------- |
| Définition et expression (loi géométrique)   | Cours 6 · Méthodes 7                                               | W1 · W3, W4       |
| Calculer des probabilités (loi géométrique)  | Applications 9                                                     | W6 (seuil par ln) |
| Représentation graphique (loi géométrique)   | Applications 4                                                     | —                 |
| Identifier la loi (loi géométrique)          | Applications 6                                                     | W5                |
| Espérance (loi géométrique)                  | Applications 5                                                     | W7                |
| Absence de mémoire (absence de mémoire)      | Cours 5 · Démonstrations 6 · Applications 4                        | W2 · — · W8       |
| Simuler la loi géométrique (loi géométrique) | Algorithmes 3                                                      | W10               |
| Temps d'attente (Autres lois)                | Problèmes 4                                                        | W9                |
| Bilan (Autres lois)                          | 18                                                                 | —                 |
| Préparation                                  | « Probabilités conditionnelles et épreuves répétées (rappels) », 9 | —                 |

13 séries (12 + Préparation), 86 questions, **10 modèles à écrire** (W1 à W10, décrits dans le fichier de
composition) et **3 publiés à compléter d'erreurs prévues**.

### Questions posées à David

1. Préparation faite de modèles de 2de (probabilités conditionnelles) et de 1re spé (épreuves indépendantes) :
   `niveauxPreparation: ["2", "1_SPE"]`. Recommandation : oui.
2. `niveauxAcceptes: ["2"]` pour `92efdd46` (fonction Python `attente(k)`, série Algorithmes). Recommandation : oui.
3. Série Algorithmes sans point relié, tirée de l'exemple d'algorithme du thème « Temps d'attente ». Recommandation :
   la garder.
4. Seuil par ln (W6) dans ce chapitre (ln est au ch. 4, avant). Recommandation : oui.
5. Notion du bilan et des Problèmes « Temps d'attente » : « Autres lois » (nœud commun à loi géométrique et absence
   de mémoire). Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » au message qui reprenait la composition et les cinq recommandations : composition validée ; **1. oui**
(`niveauxPreparation: ["2", "1_SPE"]`) ; **2. oui** (`niveauxAcceptes: ["2"]`) ; **3. oui** (série Algorithmes
gardée) ; **4. oui** (seuil par ln, W6) ; **5. oui** (bilan et Problèmes sous « Autres lois »).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-14)

Tous `T_COMP` seul, un point chacun. Titres vérifiés distincts de la prod. Cartes, choix et étapes à ranger : pas
d'erreur prévue (le piège de chaque option va dans la correction). Cases à écriture : trois erreurs prévues, vérifiées
sur les tirages (aucune qui égale la bonne réponse).

| N   | Série                               | Ce qu'il demande                                                                                                                      | Forme              | Point     | Erreurs prévues                                                                                                                   |
| --- | ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ------------------ | --------- | --------------------------------------------------------------------------------------------------------------------------------- |
| W1  | Définition et expression · Cours    | Carte « loi géométrique » : rang du premier succès, valeurs 1, 2, …, $P(X=k)=(1-p)^{k-1}p$, $P(X>k)=(1-p)^k$, $P(X\le k)$, $E(X)=1/p$ | carte              | TCOMP-364 | —                                                                                                                                 |
| W2  | Absence de mémoire · Cours          | Carte « absence de mémoire » : $P_{X>m}(X>m+n)=P(X>n)$, en mots, seule loi sur $\{1,2,\dots\}$ sans mémoire                           | carte              | TCOMP-294 | —                                                                                                                                 |
| W3  | Définition et expression · Méthodes | « Quel calcul ? » (5 var.) : $P(X=k)$, $P(X\le k)$, $P(X>k)$, $P(X\ge k)$, « déjà $m$ échecs, encore plus de $n$ », sans calculer     | choix simple       | TCOMP-298 | —                                                                                                                                 |
| W4  | Définition et expression · Méthodes | Justifier que $X$ suit une loi géométrique (2 var. : dé, tirage avec remise)                                                          | étapes à ranger    | TCOMP-368 | —                                                                                                                                 |
| W5  | Identifier la loi · Applications    | Binomiale, géométrique ou aucune ? (4 var., dont tirage sans remise et nombre d'échecs avant le premier succès)                       | choix simple       | TCOMP-368 | —                                                                                                                                 |
| W6  | Calculer des probabilités · Applic. | Seuil par ln (3 var.) : plus petit $n$ tel que $P(X\le n)\ge s$ ou $P(X>n)<s$                                                         | saisie (entier)    | TCOMP-298 | $n-1$ (arrondi par défaut, ou inégalité non retournée) ; $\ln p$ au lieu de $\ln(1-p)$ ; complément oublié ($s$ au lieu de $1-s$) |
| W7  | Espérance · Applications            | $E$ à partir de $p$ ; $p$ à partir d'un nombre moyen d'essais ; lequel de deux joueurs attend le moins (3 var.)                       | saisie, choix (v3) | TCOMP-365 | $p$ au lieu de $1/p$ ; $1/(1-p)$ ; $(1-p)/p$ (v2 : leurs réciproques)                                                             |
| W8  | Absence de mémoire · Applications   | Déjà $m$ échecs : plus de $n$ essais de plus ; réussir au prochain ; composant qui a tenu $m$ jours (3 var.)                          | saisie             | TCOMP-301 | $(1-p)^{m+n}$ ; $(1-p)^m$ ; $1-(1-p)^n$                                                                                           |
| W9  | Temps d'attente · Problèmes         | Crue centennale, appels minute par minute, composant jour par jour (3 var., plusieurs cases)                                          | saisie             | TCOMP-368 | $p^n$ au lieu de $(1-p)^n$ ; exposant $n-1$ ; complément oublié (selon la case)                                                   |
| W10 | Simuler la loi géométrique · Algor. | Compléter `while random() >= p` de `premier_succes(p)`, puis moyenne de 1000 simulations comparée à $1/p$ (2 var.)                    | Python, puis choix | TCOMP-293 | —                                                                                                                                 |

**Erreurs prévues des 3 publiés** (`13e2d419`, `76b4061b`, `7d3632bb`) : **déjà écrites** par le chantier
`series-tspe-binomiale` (#4058, lot `binomiale-erreurs-tspe` de `update-published-questions.ts`, fichiers
`scripts/questions/tspe-series-binomiale-erreurs/`), pas encore en prod (0 en base le 2026-12-14). Rien à refaire ici :
ce lot, lancé par David, les livre aux deux chantiers.

**Réponse de David (2026-12-14)** : « je valide » la phase 0.

## Lot écrit (2026-12-14)

- Worktree `../ubumaths-wt-series-tcomp-geometrique`, branche `feat/series-tcomp-geometrique`.
- **10 neufs** : générateur `docs/wip/questions/series-tcomp-geometrique.py` → `scripts/questions/tcomp-series-geometrique/`.
  `question:specs` 10/10 (code 0, specs vertes, aucun avertissement) ; erreurs prévues à valeurs fixes, comparées par
  le générateur (`distinctes`) : aucune n'égale la bonne réponse. Messages des specs sous leur forme réécrite
  (`REECRIT`). `create-questions` en simulation contre la prod : 10 à créer, 0 déjà en base. Essai en base locale
  (copie des fichiers) : 10 créés ; aperçus admin des 10 (`pnpm voir --compte admin --chrome`) : 0 erreur de console.
- W6 renommé « Loi géométrique : trouver un seuil avec le logarithme » (une variation est P(X > n) < s).
- W8 v1 et W9 : erreurs adaptées à la situation (dé : P(X = 6), P(X > 5), 5/6 ; appels : exposant k, p et 1 − p
  échangés, succès oublié) ; W9 v0 a une case choix « 100 ans n'est pas une durée certaine ».

## Brouillons en prod, migration, PR (2026-12-14)

- David a créé les 10 brouillons en prod (`create-questions --publier`) : 10 créés, ids commités.
- `migration-rangement.ts` : 10 « rangé », aucun refus → `20261214111816_questions_tcomp_series_geometrique_rangement_tags.sql`.
  Test `migrations-rangement-tags.test.ts` rouge sans elle (5 échecs), vert avec. Question d'accès : personne ne lit rien
  de neuf (brouillons). `security-auditor` : aucun finding (structure identique à la migration sœur de la binomiale de
  Tle spé ; prod mesurée : 10 brouillons sans nœud ni tag, 7 points sur leurs sous-notions).

## Fichier des séries (2026-12-14)

- Générateur `docs/wip/questions/series-tcomp-geometrique-fichier.py` → `scripts/series/chapitres/T_COMP-geometrique.json` :
  13 séries, 86 questions (totaux par série = ceux de la composition, vérifiés par le générateur). Nœuds : loi
  géométrique `ee1b508c`, absence de mémoire `e50f72be`, Autres lois `5c6cb025` (prod).
- Simulation contre la prod : 13 séries prêtes, 0 refus, 0 chapitre lié.
- Essai local (copie, ids locaux par titre) : chapitre d'essai `c0c0c0c0-…-67e1` de la classe locale TCOMP, lié au vrai
  modèle `d9e62784` (présent en local), Préparation reliée à celle du modèle ; 10 neufs publiés en local ; 13
  enregistrées, 13 rattachées, 13 publiées ; relance : 0 écriture. Vu côté prof (`pnpm voir --compte prof --ordi
--chrome`) : Préparation, groupes dans l'ordre, Bilan en fin, tableau du prof ; 0 erreur de console.

## Journal

- 2026-12-14 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition, page à cocher.
- 2026-12-14 : composition et questions 1 à 5 validées (« oui ») ; prochaine étape : phase 0 du lot.
- 2026-12-14 : phase 0 du lot proposée (W1 à W10) ; erreurs des 3 publiés déjà dans le lot de #4058.
- 2026-12-14 : phase 0 validée ; lot écrit, specs vertes, essai local ; brouillons en prod demandés à David.
- 2026-12-14 : brouillons créés par David ; migration de rangement, preuve rouge, audit ; PR ouverte.
- 2026-12-14 : PR #4063 mergée (`pr:merger`) ; migration `20261214111816` seule en attente en prod.
- 2026-12-14 : `db:migrate` par David ; vérifié en prod : 10 brouillons, 10 rangés, 10 tagués (le point de la phase 0) ; seuls brouillons de Tle comp. ; relecture demandée.
- 2026-12-14 : aucun verdict en base pour les 10 ; lot `binomiale-erreurs-tspe` déjà en prod (simulation : 13/13 « identique »).
- 2026-12-14 : relecture validée par David dans la conversation (« je valide », aucun verdict en base) ; `publier-lot` simulé : 10/10 passent ; `--publier` demandé à David.
- 2026-12-14 : `publier-lot --publier` par David : 10/10 publiés (vérifié) ; fichier des séries écrit, simulé, essayé en local ; `--publier` demandé.
- 2026-12-14 : `creer-series-chapitre --publier` par David ; vérifié en prod : 13 séries, 0 sans notion ni partie, 13 rattachées au modèle, Préparation dans sa section, 0 publication (aucun chapitre de classe lié) ; ids commités.
- 2026-12-14 : PR #4069 mergée (`pr:merger`) ; chapitre 7 coché au journal d'année (ligne « Préparations à revoir » écrite : rien d'incomplet en 2de ni en 1re spé) ; aucune Préparation d'un niveau suivant à revoir (Tle comp. est la dernière année) ; journal archivé.
