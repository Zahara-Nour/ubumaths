# Chantier « blockly-playground » — un environnement de blocs général

## Reprendre ici

_Mis à jour le 2026-12-09 : chantier CLOS._

- **État** : les 7 PR du découpage sont mergées (1a #3802, 1b #3803, 2a #3808, 2b #3810, 2c #3812, 3a #3817, 3b #3818), code livré en prod jusqu'à la v0.139.0, migrations jouées. Doc versée dans [`docs/systeme/blockly.md`](../../systeme/blockly.md).
- **Suite décidée par David (2026-12-09), dans cet ordre** :
  1. **Défaut des exercices Python** (chantier à part) : `python_exercise_mastery` n'a aucune policy INSERT et le trigger `update_python_mastery_on_submission` est SECURITY INVOKER, donc toute soumission d'exercice Python échoue pour tout élève ; la prod ne compte aucune soumission depuis l'origine. Signalé dans la migration `20260912170000` (abstention), aucune migration plus récente ne le corrige. Migration à prévoir (question d'accès, tests d'intégration rouges d'abord). **Corrigé le 2026-12-09 (#3823, chantier `python-soumissions`).**
  2. **Points laissés pour plus tard ici**, à reprendre ensuite (nouveau chantier, phase 0) : (a) blocs « fonctions » (définir, appeler) dans « Blocs » et les exercices, marqués « étape suivante » à l'étape 1 ; (b) bloc « demander un nombre » (page libre seulement, les exercices donnent les valeurs) ; (c) donner un exercice Blocs comme contenu d'un chapitre de « Mon cours » (Q1 B de l'étape 3, ADR 0005) ; (d) « Archiver » une affectation (§ 12, hors 3a).
- **Worktree / branche** : aucun.

## 1. Origine

Le 2026-12-09, en triant la barre latérale de l'accueil, David garde une entrée « Blockly/Scratch ».
Les deux bacs à sable existants (`/tortue`, `/programmes-de-calcul`) sont des cas particuliers faits
pour les modèles de questions. David veut rouvrir l'environnement général.

**Ce qui a existé** : le « Blockly Playground » (juin 2026, `/blockly/playground` puis `/dev/blockly`) :
blocs génériques de Blockly (Logique, Boucles, Math, Texte, Listes, Variables, Fonctions), code
JavaScript / Python généré, exécuté dans un worker, sortie en console, plein écran. Pas de scène ni de
lutin. **Retiré le 2026-11-16** (#2715, commit `144e47da19`) : le worker s'évadait (revue
`security-auditor` de #2627), d'où l'[ADR 0039](../../adr/0039-blocs-interpretes-par-chiphre.md) : les
blocs sont interprétés par Chiphre, jamais évalués en JavaScript.

**Ce qui reste** : `BlocklyWorkspace.svelte`, `toolbox/standard.ts`, les générateurs (aperçu Python),
l'interpréteur des blocs tortue et calcul (`src/lib/shared/blockly/`). La page et la console retirées
sont dans `144e47da19^` (`BlocklyPlayground.svelte`, `BlocklyToolbar.svelte`, `BlocklyOutput.svelte`).
Doc : [blockly.md](../../systeme/blockly.md).

## 2. Phase 0 — questions à David (2026-12-09)

- **Q1 — Quel genre d'environnement ?**
  (A) « à la Scratch » : une scène avec un personnage qui bouge, parle, change de costume ;
  événements « quand le drapeau est cliqué » ; (B) « des blocs qui écrivent du code » : boucles,
  variables, listes, texte, le programme affiche dans une console, on voit le Python équivalent ;
  (C) B d'abord, la scène ensuite.
- **Q2 — La tortue comme scène ?** Dans l'environnement, une zone de dessin avec la tortue (les blocs
  tortue existants) en plus des blocs génériques, plutôt qu'un personnage neuf.
- **Q3 — Qui, et garde-t-on les programmes ?** Public sans compte et rien d'enregistré (comme
  `/tortue`), ou programmes enregistrés pour l'élève connecté (données, RGPD) ?
- **Q4 — Partage ?** Un prof donne un programme de départ à ses élèves, un élève montre le sien :
  maintenant, plus tard, jamais ? (Tout programme venu d'un autre exige l'interpréteur, ADR 0039.)
- **Q5 — Exécution** (architecture, à trancher par David) : étendre l'interpréteur de Chiphre aux
  blocs génériques (dans la ligne de l'ADR 0039 ; recommandation), ou autre voie.

## 3. Décisions

- **2026-12-09 — Q5 : l'interpréteur** (David). Les blocs génériques passent par l'interpréteur de
  Chiphre (ADR 0039), en étendant le moteur commun (`creerMoteur`).
- **Option écartée : JavaScript dans un cadre isolé** (`<iframe sandbox="allow-scripts">`, origine
  opaque, worker interne coupé au délai). Jamais étudiée avant (rien dans le journal archivé
  `blockly`). Faisable pour le jeu libre, mais la correction l'exclut : en évaluation le serveur
  rejoue le programme (`evaluation-attempts.ts` → `validateAnswer` → `jugerProgrammeTortue`) ;
  exécuter du JS d'élève côté serveur est exclu, et un résultat envoyé par le navigateur se
  falsifie. Un montage mixte (cadre pour le jeu, interpréteur pour les exercices) ferait deux
  moteurs qui peuvent diverger, pour n'économiser que les blocs jamais corrigés.
- **2026-12-09 — « exercice Blocks »** (David) : l'élève fait ou complète un programme en blocs
  qui répond à une consigne, vérifié automatiquement. Ni une question (trop légère), ni un exercice
  de fiche (pas corrigé par la machine) : modèle = les **exercices Python** (`/python-exercises` :
  consigne, programme de départ, vérifications entrée → sortie ou contre une solution cachée,
  « Vérifier » / « Soumettre », affectation, résultats). Vérification par l'interpréteur, donc
  rejouable par le serveur.
- **2026-12-09 — Q1 à Q4 et découpage** (David, « oui » aux recommandations) :
  - **Q1** : B, blocs génériques (variables, boucles, conditions, listes, texte), sortie en console,
    aperçu Python ; pas de scène « à la Scratch ».
  - **Q2** : la tortue sert de scène, dans le même environnement (console + zone de dessin) ;
    `/tortue` et `/programmes-de-calcul` restent tels quels.
  - **Q3** : page libre sans compte, rien sur le serveur (dernier programme gardé dans le
    navigateur) ; les exercices affectés enregistrent les tentatives (étape 3).
  - **Q4** : partage prof → élèves = l'affectation d'un exercice Blocks (programme de départ
    compris) ; pas de partage entre élèves.
  - **Découpage** : (1) page « Blocs » libre ; (2) exercices Blocks, vérification par l'élève,
    rien d'enregistré ; (3) affectation et résultats (migration, question d'accès).
- **2026-12-09 — Étape 1 validée** (David, « je valide ») :
  - **Nom** : la page s'appelle « Blocs ».
  - **Blocs** : ceux déjà interprétés (nombres, variables, calculs, reste, comparaisons, ET / OU /
    NON, « si », « si… sinon », « répéter n fois », « répéter jusqu'à ») et la tortue ; **en
    plus** : « afficher », « pour i allant de a à b », texte (texte, joindre, longueur), listes
    (créer, ajouter, élément n° k, longueur), « nombre au hasard entre a et b ». **Pas encore** :
    fonctions (étape suivante), « demander un nombre » (les exercices donneront les valeurs).
  - **Listes numérotées à partir de 1** (comme Scratch et Blockly) ; l'aperçu Python convertit.
  - **Nominal** : page publique sans compte ; éditeur, Lancer, console, zone de dessin seulement si
    le programme utilise la tortue, « Voir en Python » replié ; dernier programme gardé dans le
    navigateur, « Effacer tout » ; `/tortue` et `/programmes-de-calcul` inchangées, liées ;
    entrée « Blocs » de la barre latérale.
  - **Limites** : boucle sans fin arrêtée au nombre de pas (« Programme trop long : il a été
    arrêté », affichages d'avant gardés) ; console bornée (~1 000 lignes, signalé) ; liste ou
    texte trop grands refusés ; programme vide → « Ajoute des blocs ».
  - **Erreurs** (message en français, bloc fautif surligné) : division par zéro ; variable
    utilisée avant d'avoir une valeur ; élément hors de la liste ; texte + nombre ; entrée vide là
    où il faut une valeur.
- **2026-12-09 — Choix de 2b et 2c validés** (David, « je valide », après #3812) : admin exclu
  des solutions et de l'écriture des exercices Blocs ; niveaux `ecole` / `college` / `lycee` ;
  console « pleine » à 100 000 caractères ; cas cachés devinables par essais (limite assumée) ;
  page d'un exercice hors du plan du site (la liste y est) ; valeurs posées dans les entrées
  d'un bloc figé laissées à l'élève (pour en figer une : un vrai bloc nombre, figé).
- **2026-12-09 — Moteur neuf pour « Blocs »** (David, B) : un interpréteur à part
  (`src/lib/shared/blockly/programme/`), valeurs typées (nombre, texte, liste, vrai / faux),
  règles strictes (variable sans valeur, entrée vide → erreur). Réutilise la lecture
  (`lecture.ts`) et le tracé de la tortue ; **ne touche pas** `creerMoteur` (questions tortue et
  calcul en prod). Écarté : agrandir `creerMoteur` avec un interrupteur de règles (risque sur les
  corrections en prod). Étape 1 = 2 PR : (1a) moteur seul et ses tests ; (1b) page « Blocs ».

## 4. PR 1a — moteur (2026-12-09, branche `feat/blockly-playground`)

- `src/lib/shared/blockly/programme/interpreteur.ts` (`executerProgramme`, `messageErreurProgramme`,
  `ecrireValeur`, `egales`) ; `lecture.ts` garde `id` et `extra` des blocs (additif) ; garde
  « sans Blockly » étendue. Doc : `docs/systeme/blockly.md` § Moteur de la page « Blocs ».
- Blocs propres à définir en PR 1b : `liste_ajouter` (entrées `ELEMENT`, `LISTE`),
  `liste_element` (entrées `RANG`, `LISTE`). Les autres sont ceux de Blockly.
- Revue `code-reviewer` (opus) : **bloquant corrigé** — égalité de listes à morceaux partagés
  exponentielle (`a = [a, a]` × 40 : 152 pas, des heures) → un pas par comparaison et par élément
  écrit, un pas par bloc évalué (feuilles comprises) ; `lists_create_with` borné à 10 000 avant
  d'évaluer ; champ de nombre vide = illisible ; `calcul-impossible` (NaN) distinct de
  « trop grand » ; `0 ^ (−1)` = division par zéro ; « longueur de » accepte texte et liste (testé).
- Vérifications : tests blockly 408 verts, ubumark + questions 17 240 verts, `check:incremental`
  0 erreur, `types:cliquet` tenu, `lint:fast` propre.
- **Mergée** le 2026-12-09 (#3802).

## 5. PR 1b — page « Blocs » (2026-12-09, branche `feat/blockly-page`)

- Page `/blocs` (`BlocsBacASable.svelte`), entrée « Blocs » du menu (icône `Puzzle`) et du
  sitemap. Boîte à outils `programme/toolbox.ts` (Afficher, Calcul, Variables, Conditions,
  Boucles, Texte, Listes, Tortue), garde : chaque bloc est dans `BLOCS_PROGRAMME` (exporté par
  le moteur) et défini dans Blockly.
- `programme/blocs.ts` : `liste_ajouter` (« ajouter … à la fin de la liste … »), `liste_element`
  (« élément n° … de … ») et leur Python (`l.append(x)`, `l[k - 1]`, rang écrit en chiffres
  converti) ; `math_change` → `x = x + 1` (Blockly écrivait `isinstance`) ; textes « pour i
  allant de … à … par pas de … » et « joindre » ; `apercuPython` retire les `x = None` et
  décode les noms accentués (`carr_C3_A9s` → `carrés`).
- Zone de dessin et « Tout de suite » seulement si le programme a un bloc tortue ; erreur : message
  sous la console, bloc surligné ; dernier programme dans `localStorage`
  (`chiphre:blocs:programme`).
- `imageAnimation` ne lit plus que `segments`, `tortue`, `etapes` (le moteur de la page rend le
  même tracé).
- Vu à l'écran (`pnpm voir` ordi et iPhone en Chromium, puis Chrome : programme gardé remis en
  place, console `[1 ; 4 ; 9 ; 16 ; 25]`, tracé, aperçu Python). Correction après coup : titre
  « Console » trop gros (`h2` du site) → libellé simple.
- Vérifications : tests blockly / navigation / SEO verts, page (navigateur) 5 tests, tortue et
  programmes de calcul (navigateur) verts, `check:incremental` 0 erreur, `types:cliquet` tenu,
  `lint:fast` propre. Piège local : une capture d'un test raté (`__screenshots__/…/page.svelte.test.ts/`,
  ignorée par git) est un dossier nommé `.ts` qui fait échouer `aucun-javascript-execute.test.ts`
  en local seulement.
- Revue `code-reviewer` (Sonnet), corrigé : décodage des noms limité aux suites UTF-8 de
  plusieurs octets (`x_10` restait `x\u0010`) ; `math_change` → `x = x + 1` posé le temps de
  `apercuPython` seulement (l'aperçu de la tortue gardait sinon la version de la page) ; textes
  « pour … allant de », « joindre » passés par la prop `textes` de `BlocklyWorkspace` à la page
  seule ; test du programme gardé illisible (bloc inconnu : oublié, page utilisable). Laissé :
  aperçu à chaque événement (petits programmes), `upRange` de Blockly pour une boucle à bornes
  variables.
- **Mergée** le 2026-12-09 (#3803).

## 6. Étape 2 — phase 0 : exercices Blocs (posée à David le 2026-12-09)

Modèle : les exercices Python (`docs/systeme/python/README.md` § 4). Rien de l'élève n'est
enregistré à cette étape (ni tentative ni résultat : étape 3).

**Questions**

- **Q1 — Où vivent les exercices ?** (A, recommandé) Le prof les écrit dans Chiphre, rangés en
  base dans une table neuve, comme les exercices Python : l'étape 2 a donc **une migration, pour
  les exercices seulement**. Question d'accès (table neuve, personne ne lisait rien avant) : un
  exercice **public** se lit par tout le monde, même sans compte (titre, consigne, programme de
  départ) ; un exercice non public, par son auteur seul ; la **solution**, par son auteur seul.
  (B) Quelques exercices écrits dans le code, l'écriture par le prof à l'étape 3 : pas de
  migration, mais contraire à « le contenu pédagogique est au prof ».
- **Q2 — Comment on vérifie ?** (A, recommandé) Le prof fait **sa solution en blocs** et donne
  des **valeurs de départ** (ex. `n = 4`, puis `n = 10`) ; Chiphre lance la solution et le
  programme de l'élève avec les mêmes valeurs et compare ce qu'ils affichent, et le dessin s'il y a
  une tortue. Le prof ne tape aucun résultat attendu ; le hasard tire les mêmes nombres des deux
  côtés. (B) Le prof tape lui-même les lignes attendues pour chaque cas.
- **Q3 — Où tourne la vérification ?** (A, recommandé) **Sur le serveur** : la solution ne quitte
  jamais le serveur, les cas cachés restent cachés, et c'est le même code qui notera à l'étape 3.
  « Lancer » reste dans le navigateur. (B) Dans le navigateur, comme Python : la solution est
  envoyée à l'élève (lisible par qui ouvre les outils du navigateur).
- **Q4 — Exigences sur les blocs**, en plus du résultat (cocher) : « doit utiliser une boucle »,
  « doit utiliser une condition », « au plus N blocs », « sans tel bloc ». Recommandé : les quatre.
- **Q5 — Programme de départ à compléter** : le prof peut **figer** des blocs (l'élève ne peut ni
  les déplacer, ni les modifier, ni les supprimer ; il complète autour). Recommandé : oui.

**Comportements (si A partout)**

- **Nominal, prof** : « Exercices Blocs » : nouveau, mes exercices (modifier, copier, supprimer).
  Formulaire : titre, consigne, niveau, public ou non, programme de départ (blocs figés ou non),
  solution, cas (valeurs de départ, visible ou caché), exigences. « Essayer » montre la page élève.
- **Nominal, élève (avec ou sans compte)** : liste des exercices publics, page d'un exercice :
  consigne, éditeur avec le programme de départ, « Lancer » (console, dessin), « Vérifier » : un
  verdict par cas (« Réussi » / « Pas encore »), pour un cas visible ce que la solution affiche et
  ce que son programme affiche, pour un cas caché le verdict seul ; exigence manquante nommée
  (« Ton programme doit utiliser une boucle »). Programme en cours gardé dans le navigateur, par
  exercice ; « Recommencer » remet le programme de départ.
- **Limites** : au moins un cas, au moins un visible, au plus 20 ; la solution doit réussir ses
  propres cas et exigences, sinon enregistrement refusé avec la raison ; comparaison : espaces en
  fin de ligne ignorés, `4` et `4.0` égaux, majuscules comptées ; programme de l'élève trop long →
  « Pas encore : ton programme a été arrêté (trop long) » ; « Vérifier » borné en fréquence (appel
  au serveur, ouvert sans compte).
- **Erreurs** : erreur du programme pendant un cas → ce cas « Pas encore » avec le message du
  moteur (bloc surligné si cas visible) ; exercice introuvable ou non public → 404 ; bloc inconnu
  dans ce qu'envoie le navigateur → refusé (ADR 0039) ; programme envoyé trop gros → 400.

**Réponses**

- **2026-12-09 — Q2 : les deux** (David). Comme les exercices Python : (A) solution du prof en
  blocs, cachée, comparée au programme de l'élève sur les mêmes valeurs de départ (affichages,
  dessin, même hasard) ; (B) affichages attendus tapés par le prof pour chaque cas (pas de dessin
  ni de hasard dans ce mode). Correction automatique dans les deux cas.
- **2026-12-09 — Q1, Q3, Q4, Q5 validées** (David, « je valide ») :
  - **Q1** : exercices écrits par le prof, rangés en base (table neuve, migration à l'étape 2
    pour les exercices seulement). **Accès** : exercice public lisible par tous, même sans compte
    (titre, consigne, programme de départ) ; non public : auteur seul ; solution et cas cachés :
    auteur seul.
  - **Q3** : vérification sur le serveur (même code qu'à l'étape 3) ; « Lancer » reste dans le
    navigateur ; « Vérifier » borné en fréquence.
  - **Q4** : vérification de structure, comme `ast_requirements` en Python, faite avant le
    résultat : doit utiliser une boucle, une condition, au plus N blocs, sans tel bloc.
  - **Q5** : blocs figés dans le programme de départ.

## 7. Étape 2 — découpage (2026-12-09, worktree `ubumaths-wt-blockly-exercices`)

- **PR 2a — vérification seule** (`src/lib/shared/blockly/exercices/`, sans base) : valeurs de
  départ dans `executerProgramme` (par nom de variable) ; `verifierExercice` : exigences de
  structure d'abord (boucle, condition, au plus N blocs, sans tel bloc), blocs figés intacts
  (même id, type, champs, parent), puis chaque cas — mode « solution » (affichages + dessin,
  même hasard des deux côtés) ou mode « affichages » (lignes tapées par le prof) ; comparaison :
  espaces de fin ignorés, `4` = `4.0`, majuscules comptées ; `verifierSolution` (la solution
  réussit ses cas et exigences) ; schéma Zod de la configuration (1 à 20 cas, au moins un
  visible). Revue `code-reviewer` opus (correction des réponses).
- **PR 2b — base et API** : table des exercices Blocs, RLS (accès de Q1), routes prof (créer,
  modifier, supprimer, lister les siens) et publiques (lire, vérifier, borné en fréquence) ;
  tests d'intégration ; `code-reviewer` + `security-auditor`.
- **PR 2c — pages** : formulaire du prof, page de l'exercice (Lancer, Vérifier, Recommencer),
  liste des exercices publics, entrée de menu.

## 8. PR 2a — vérification (2026-12-09, branche `feat/blockly-exercices`)

- `exercices/configuration.ts` (Zod, `NOMS_DES_BLOCS`), `exercices/verification.ts`
  (`verifierExercice`, `problemesDeLaSolution`), `valeursDeDepart` dans `executerProgramme`,
  `VALEURS` exporté. Doc : `docs/systeme/blockly.md` § Exercices Blocs.
- Revue `code-reviewer` (opus), tout corrigé, chaque point avec un test vu rouge avant : ombres
  parcourues (un bloc interdit glissé en ombre) ; piles qui commencent par une valeur ignorées
  (boucle « présente » jamais exécutée) ; identifiant en double refusé (copie intacte d'un figé
  modifié) ; `extraState` d'un figé comparé (« sinon » ajouté) ; message d'un cas caché sans
  nombre calculé ; console coupée jamais égale ; budget de pas commun à tous les cas.
- Vérifications : tests blockly 455 verts, `check:incremental` 0 erreur, `types:cliquet` tenu,
  `lint:fast` propre.

## 9. PR 2b — base et API (2026-12-09, branche `feat/blockly-exercices-base`)

- Migration `20261209152903_blocs_exercices.sql` : `blockly_exercises` (public = lisible par tous,
  anon compris ; sinon l'auteur ; seul un prof écrit, ce qui est à lui) et
  `blockly_exercise_solutions` (solution + configuration, **auteur seul**, admin compris exclu :
  Q1 dit « auteur seul »). Additive, rollback en tête.
- `src/lib/server/blockly-exercises.ts` ; routes `/api/blockly-exercises` (GET liste publique ou
  `?mine=true`, POST), `[id]` (GET, PUT, DELETE), `[id]/verifier` (POST, sans compte, 20/min).
  Client service seulement dans `[id]` et `[id]/verifier`, après la lecture de l'exercice sous la
  RLS de la personne.
- Niveau : `ecole` / `college` / `lycee` (choix de la session, à revoir en 2c si David préfère
  les classes).
- Tests : `blocs-exercices-rls.test.ts` (14, vus rouges sans la migration : relation absente),
  `blocs-exercices-routes.test.ts` (10, garde « aucun cas caché ne sort » vue rouge par mutation :
  configuration complète renvoyée à anon).
- Revues (`code-reviewer`, `security-auditor`) : aucun bloquant sur la RLS. Corrigé, chaque point
  avec un test vu rouge (test neuf ou mutation) :
  - **amplification** de « Vérifier » (184 Mo pour 20 cas visibles) : console bornée à 100 000
    caractères par lancement (`CARACTERES_SORTIES_MAX`, la page « Blocs » le dit), verdict qui ne
    montre que 50 lignes de 200 caractères (`affichagesCoupes`) ;
  - **écritures non atomiques** (exercice publié avec l'ancienne solution) : fonction
    `save_blockly_exercise`, SECURITY INVOKER, une transaction ;
  - bornes Zod en octets sous celles de la base ; JSON trop imbriqué → 400 et non 500 ; corps lu
    en flux, arrêté au plafond (413) ; `catch` de « Vérifier » limité à `RangeError` ;
  - `author_id` retiré des réponses publiques ; liste triée aussi par `id` ; `offset` au-delà
    du total → liste vide.
- Limite assumée (doc `blockly.md`) : « Vérifier » dit si chaque cas caché est réussi, donc une
  valeur cachée peut se deviner par essais ; à freiner par exercice à l'étape 3 si besoin.
- CI : deux rouges corrigés après l'ouverture — `export const` dans une route (refusé par le build
  de SvelteKit) ; tables neuves à classer dans le seed riche (`COPIE`, comme `python_exercises`).
- Mergée le 2026-12-09 (#3810) ; `db:migrate` fait le jour même (seule migration en attente),
  policies et droits relus en prod (anon : lecture de `blockly_exercises` seulement ; fonction
  SECURITY INVOKER, refusée à anon).

## 10. PR 2c — pages (2026-12-09, branche `feat/blockly-exercices-pages`)

- Pages : `/blocs/exercices` (liste publique, filtre par niveau, menu, plan du site),
  `/blocs/exercices/[id]` (page élève), `/mes-exercices`, `/nouveau` (`?copie=`),
  `/[id]/modifier` ; `load` par l'API (`blockly-exercises-pages.ts`), aucune lecture nouvelle.
- `BlocsBacASable` généralisé (départ, clé par exercice, valeurs de départ, figer, emplacements) ;
  `/blocs` inchangée (6 tests de la page verts). `figer.ts` : menu « Figer ce bloc », « Tout
  figer », contour en pointillés.
- Saisie du prof : `saisie.ts` (`4`, `2,5`, `vrai`, `"4"`, `[1; 2]`), `formulaire.ts` (erreurs
  nommées par cas) ; « Essayer » vérifie dans le navigateur (le prof a la solution).
- Menu : « Exercices Blocs » ; `isNavItemActive` : le lien le plus précis l'emporte (sinon
  « Blocs » aussi surligné sous `/blocs/exercices`). Tableau de bord du prof : « Mes exercices
  Blocs ».
- Bug trouvé à l'écran : la lecture du programme gardé utilisait la clé de la page « Blocs »
  (programme d'exercice jamais repris) ; test vu rouge avec le bug remis.
- Vu à l'écran (Playwright, serveur du worktree, compte prof fictif) : création par l'API, liste,
  mes exercices, modifier + « Essayer », erreurs du formulaire, élève sans compte (départ seul →
  « Pas encore », programme juste → « Bravo : les 3 cas », figé retiré → message des figés,
  « Recommencer »), téléphone 390 px ; 0 erreur de console.
- Revue `code-reviewer` (Sonnet) : ni fuite de la solution ni régression de `/blocs`. Corrigé :
  **aller-retour de la saisie** (bloquant : `[2.5]` relu `[2, 5]`, `["a;b"]` coupé, espaces
  perdus entre guillemets ; listes toujours écrites avec `;`, `;` final pour un élément,
  éléments cités gardés entiers — tests vus rouges) ; « au plus 0 bloc » et messages de Zod
  nommés par cas ; titre de copie sous 200 ; programme gardé par exercice ET par version
  (`updated_at` dans la clé : un départ modifié par le prof repart à neuf) ; verdict revenu
  après une modification ignoré ; formulaires remontés par `{#key}` ; total de « Mes exercices »
  dit au-delà de 100 ; verdict de l'API vérifié avant affichage ; bouton « Partir du programme
  de départ » pour la solution. Non changé : une dernière ligne attendue vide se perd à la
  relecture, sans effet (la comparaison ignore les lignes vides de fin).
- **Choix faits sans David** (à confirmer) : (1) `/blocs/exercices/[id]` exclu du plan du site,
  comme les exercices Python ; la liste y est. (2) Les valeurs posées dans les entrées d'un bloc
  figé (le « 3 » de « pour i de 1 à 3 ») restent modifiables par l'élève, règle de la 2a ; pour
  les figer, le prof y pose un vrai bloc nombre et le fige.
- Mergée le 2026-12-09 (#3812) ; CI rouge deux fois après l'ouverture : `svelte/no-unused-props`
  (`mode` jamais lu), tests de `Sidebar` qui figent le menu.

## 11. Étape 3 — phase 0 : affectation, tentatives, résultats (posée à David le 2026-12-09)

Modèle : les exercices Python (`python_exercise_assignments`, `…_submissions`, `…_mastery`,
`student-inbox.ts`). Différence voulue : le verdict des Blocs est rendu **par le serveur**
(étape 2, Q3), donc l'élève ne peut pas écrire lui-même un verdict ; Python, lui, enregistre le
verdict du navigateur. Constat en passant : en Python, aucune soumission n'a jamais pu
s'enregistrer en prod (trigger de maîtrise sans policy, cf. migration `20260912170000`).

**Questions**

- **Q1 — Comment le prof donne l'exercice ?** (A, recommandé) Comme Python : bouton « Donner »
  sur l'exercice, à une classe ou à un élève, date limite et nombre d'essais facultatifs ;
  l'élève le trouve dans « Mon travail ». (B) Comme contenu d'un chapitre de « Mon cours »
  (ADR 0005). (C) Les deux. A d'abord, B plus tard si besoin.
- **Q2 — Qu'est-ce qu'un essai ?** (A, recommandé) Sur un exercice donné, **chaque « Vérifier »
  est un essai enregistré** (programme + verdict) ; un seul bouton, « Lancer » reste libre et
  n'enregistre rien. Le nombre d'essais, s'il est fixé, freine aussi la devinette des cas cachés.
  (B) Comme Python : « Vérifier » libre, rien d'enregistré ; « Rendre » consomme un essai.
  Défaut de B : on vérifie jusqu'au vert, puis on rend → tout le monde réussit au premier rendu.
- **Q3 — Ce que voit le prof** (recommandé) : par exercice donné, un tableau des élèves : Réussi /
  Pas encore / Pas commencé, nombre d'essais, date du dernier ; clic → les programmes de l'élève
  (lecture seule, dans l'éditeur) et leur verdict, cas cachés compris (le prof a la solution).
- **Q4 — Ce que garde l'élève** (recommandé) : la liste de ses essais (verdict, date) et
  « Reprendre ce programme » (utile sur un autre appareil) ; « Réussi » acquis pour de bon.
- **Q5 — Hors affectation** : élève connecté sur un exercice public qu'on ne lui a pas donné →
  **rien d'enregistré** (déjà tranché à l'étape 1, Q3 ; à confirmer).

**Question d'accès — qui pourra lire quoi, qu'il ne pouvait pas lire avant ?**

- **Le prof** : les programmes et verdicts de **ses** élèves sur les exercices Blocs (comme
  `is_my_student` pour Python). Neuf : personne ne les lisait.
- **L'élève** : ses affectations (sa classe active, ou à son nom) et ses propres essais. Et un
  exercice **non public** qu'on lui a donné : titre, consigne, programme de départ — **jamais**
  la solution ni les cas cachés. Neuf : aujourd'hui seul l'auteur lit un exercice non public.
- **Élève archivé** (sorti de la classe) : ne voit plus ce qui a été donné à la classe, garde
  ce qui est à son nom et relit ses propres essais (règle de `20260912170000`).
- **L'admin** : rien de neuf (recommandé, comme pour les solutions en 2b).
- **Écriture** : un essai est écrit **par le serveur seul**, après sa vérification ; l'élève ne
  peut ni écrire, ni modifier, ni effacer un essai.

**Comportements (si A partout)**

- **Nominal, prof** : « Donner » (classe ou élève, date limite, nombre d'essais) ; liste des
  affectations de l'exercice, « Retirer » ; page « Résultats » (Q3) ; depuis « Mes exercices
  Blocs », lien « Résultats » sur un exercice donné.
- **Nominal, élève** : l'exercice dans « Mon travail » (à faire / fait, date limite) ; page de
  l'exercice : « Lancer », « Vérifier » (= un essai, « Essai 2 sur 5 »), historique, « Reprendre
  ce programme », badge « Réussi ».
- **Limites** : plus d'essais → « Vérifier » grisé, « Tu as utilisé tes 5 essais », le dernier
  verdict reste ; date limite passée → essais encore permis, marqués « en retard » (comme Python) ;
  « Vérifier » toujours borné en fréquence ; un exercice donné **ne se supprime pas** (« Retire-le
  d'abord des classes ») ; retirer une affectation **garde** les essais (l'élève garde son travail,
  ADR 0005) ; modifier un exercice déjà donné → avertissement, les anciens essais gardent leur
  verdict d'alors.
- **Erreurs** : élève à qui l'exercice n'est pas donné → rien d'enregistré (Q5) ; affectation à
  un élève qui n'est pas dans mes classes → refusé ; essai sur une affectation d'une autre classe
  → refusé.

**Découpage proposé** : (3a) base + API (affectations, essais écrits par le serveur, RLS,
intégration, `code-reviewer` + `security-auditor`) ; (3b) pages (Donner, Mon travail, Résultats,
historique de l'élève).

**Réponse** : **2026-12-09 — tout validé** (David, « je valide ») : Q1 A (« Donner », classe ou
élève, « Mon travail »), Q2 A (chaque « Vérifier » d'un exercice donné = un essai enregistré),
Q3, Q4, Q5 (hors affectation rien d'enregistré), question d'accès telle quelle (admin : rien de
neuf ; essais écrits par le serveur seul), limites et découpage 3a / 3b.

## 12. PR 3a — affectations et essais, base et API (2026-12-09, branche `feat/blockly-affectation`)

- Migration `20261209183516_blocs_affectations_essais.sql` : `blockly_exercise_assignments`
  (classe OU élève, date limite, essais 1 à 100, une fois par classe ou par élève) et
  `blockly_exercise_attempts` (programme, verdict reçu par l'élève, réussi, en retard, version
  de l'exercice ; numéro unique par affectation et élève). Accès de § 11 : prof = `is_teacher()`
  (l'admin exclu) ; élève : à son nom ou classe où il est actif ; essais écrits par le client
  service seul (aucun droit d'écriture pour `authenticated`). Additive, rollback en tête.
- **Récursion de policies** : la policy « l'élève lit l'exercice donné » relisait les
  affectations, dont la policy d'écriture lit les exercices → `infinite recursion`. Prédicat
  SECURITY DEFINER `is_blockly_exercise_assigned_to_me(exercise_id)` (auth.uid() seul, booléen),
  ajouté à la liste blanche du garde-fou.
- **Choix fait sans David** (à confirmer) : un exercice qui a des essais d'élèves ne se supprime
  plus jamais, même après le retrait de toutes ses affectations (clé NO ACTION depuis les
  essais) : le travail des élèves reste. Seul « donné » était tranché.
- Mono-professeur : un seul compte `teacher` permis en base ; les tests écrivent « l'exercice
  d'un autre » par le client service au nom de l'admin.
- `src/lib/server/blockly-exercise-assignments.ts` ; routes `[id]/affectations` (GET, POST),
  `[id]/affectations/[affectationId]` (DELETE), `[id]/essais` (GET, `?eleve=` pour le prof),
  `[id]/resultats` (GET) ; `[id]/verifier` prend `affectationId` (élève seul, essais épuisés →
  409 avant de vérifier) ; DELETE d'un exercice donné → 409.
- Tests : `blocs-affectations-rls.test.ts` (19, vus rouges sans la migration : table absente),
  `blocs-affectations-routes.test.ts` (17 ; gardes du plafond et du rôle cassées à la main → 6
  rouges, puis remises), unitaires (5). Seed riche : tables classées `INVENTE`.
- **Revue `code-reviewer` (opus), à corriger** (chacun avec un test vu rouge) :
  1. plafond contourné : « Vérifier » SANS `affectationId` sur un exercice donné rend un verdict
     sans essai → refuser (ou retrouver l'affectation côté serveur) quand l'exercice est donné
     à l'élève ; test : épuisé puis POST sans `affectationId` → refusé, rien en base ;
  2. `lireResultats` tronqué à 1 000 essais (`max_rows`) → agréger en base (count, bool_or,
     max) ou paginer ;
  3. `essaisFaits` calculé sur les 100 essais lus → `compterEssais` par affectation ;
  4. CHECK 23514 (10 000 essais, verdict > 1 Mo) → 500 « panne » → statut clair ;
  5. (perf, à surveiller) prédicat évalué par ligne de `blockly_exercises` ;
  6. message Zod « pas les deux » aussi quand aucune cible ;
  7. tests manquants : course (`Promise.all`, max 1 → un 200, un 409), branche `epuise` de
     `enregistrerEssai`.
- **Audit `security-auditor` (opus) : AUCUN bloquant** (grants et policies = § 11, vérifiées
  aussi contre la prod en lecture). À corriger, en plus de la revue :
  1. = point 1 de la revue (plafond contourné sans `affectationId`) ; reste après correction :
     exercice public donné vérifié en anonyme (limité par adresse), à dire à David ;
  2. **disque** : sans `max_attempts`, seul le CHECK 10 000 arrête (≈ 1,2 Go par élève et
     affectation en 8 h) → plafond serveur par défaut (question posée à David : 200 ?) ;
  3. test manquant : affectation À SON NOM sur un exercice NON public (actif et archivé), à voir
     rouge sans la migration ;
  4. faibles, sans effet aujourd'hui (mono-prof) : `is_class_teacher` à l'INSERT si un 2e prof ;
     deux plafonds si classe + nominal (à signaler en 3b) ; en 3b, `program` / `verdict`
     rendus en texte seulement, jamais `{@html}`.
- **Questions posées à David le 2026-12-09** : (a) « Vérifier » sans `affectationId` sur un
  exercice donné → l'essai est pris d'office sur son affectation (recommandé, = Q2) ou refusé ;
  (b) plafond par défaut quand le prof ne fixe pas de nombre d'essais (recommandé : 200).
- **Réponses de David (2026-12-09, « je valide »)** :
  - (a) « Vérifier » sans `affectationId` sur un exercice donné à l'élève → l'essai est compté
    d'office sur son affectation (l'affectation À SON NOM d'abord, sinon celle de sa classe) ;
    plafond atteint → 409 « Tu as utilisé tes N essais » ;
  - (b) plafond caché de **200** essais par élève et par affectation quand le prof n'en fixe pas
    (message « Tu as utilisé tes 200 essais ») ;
  - suppression : un exercice qui a des essais ne se supprime **jamais** (le retirer des classes
    suffit ; « Archiver » éventuel plus tard, hors 3a).
- **Correctifs (2026-12-09, commit `0e4b695957`)**, chacun avec son test vu rouge avant :
  - « Vérifier » sans `affectationId` : `trouverAffectation` (sous la RLS de l'élève, rôle
    `student` seulement), à son nom d'abord, sinon la plus ancienne de ses classes ; épuisé →
    409 (test : 200 au lieu de 409 avant) ;
  - plafond caché `ESSAIS_PLAFOND_CACHE` = 200 (`plafondEssais`), dans le pré-contrôle et dans
    `enregistrerEssai` (test : 199 essais écrits, le 200ᵉ passe, le 201ᵉ → 409) ;
  - résultats : fonction `blockly_exercise_attempt_totals` (SECURITY INVOKER, migration
    `20261209195740`, aucun accès neuf) ; `statutEleve` prend les totaux ; `essaisFaits` par
    `compterEssais` (test : 1 001 essais, rouge avant) ;
  - 23514 → `trop_gros` → 413 ; message Zod « Choisis une classe ou un élève. » ;
  - tests manquants ajoutés, déjà verts (pas de bug derrière) : course `Promise.all` (un 200, un
    409), branche `epuise` d'`enregistrerEssai` ; affectation nominale sur exercice NON public
    (actif et archivé) : vue rouge en retirant la branche « à son nom » du prédicat dans la pile
    de test, puis fonction remise.
  - Reste connu (dit par l'audit) : un exercice public donné reste vérifiable en anonyme (borné
    par adresse), sans essai — voulu (Q5).
- **Audit du correctif (opus, 2026-12-09) : aucun bloquant.** Test ajouté : la fonction de
  totaux appelée directement (élève : ses totaux ; admin : rien ; anon : 42501). Questions pour
  David (non tranchées, rien changé) : (1) un élève DÉCONNECTÉ vérifie sans limite un exercice
  PUBLIC qu'on lui a donné (sans essai enregistré) ; (2) le plafond se compte par affectation :
  donné à son nom ET à sa classe = deux quotas ; (3) faible : « Vérifier » connecté lit le
  profil (une requête de plus ; compte sans profil → 403).
- **Réponses de David aux questions de l'audit (2026-12-09, « je valide »)** : (1) élève
  déconnecté sur exercice public donné : laissé tel quel, dit au prof dans la page « Donner » en
  3b ; (2) deux quotas si nominal + classe : gardés, l'élève ne voit que l'affectation à son nom
  d'abord. Écrit dans `docs/systeme/blockly.md` (§ cas cachés).

## 13. PR 3b — pages : donner, faire, résultats (2026-12-09, branche `feat/blockly-affectation-pages`)

Comportements de § 11 (validés), mis en pages :

- **Prof, « Donner »** (`/blocs/exercices/[id]/donner`, tout prof, l'exercice à lui ou public) :
  classe OU élève, date limite et nombre d'essais facultatifs ; exercice public → avertissement
  « les élèves peuvent aussi l'essayer sans compte, sans limite » ; liste des affectations,
  « Retirer » (les essais restent). Liens depuis la page de l'exercice et « Mes exercices ».
- **Prof, « Résultats »** (`/blocs/exercices/[id]/resultats`) : tableau Réussi / Pas encore /
  Pas commencé, essais, dernier ; clic → `…/resultats/[eleveId]` : essais de l'élève, programme
  en lecture seule dans l'éditeur (« Lancer » permis), verdict reçu.
- **Élève** : l'exercice dans « Mon travail » (source `blockly`, fait = un essai réussi) ; page
  de l'exercice donné : « Essai 2 sur 5 » (rien quand le prof n'a pas fixé de nombre), badge
  « Réussi », « Vérifier » grisé et « Tu as utilisé tes N essais » au plafond, historique
  (numéro, date, verdict, en retard) et « Reprendre ce programme ». Une seule affectation
  montrée : à son nom d'abord.
- **Modifier un exercice donné** : avertissement « les anciens essais gardent leur verdict
  d'alors » ; supprimer un exercice donné → message de l'API (409).

- **Fait** : pages `donner`, `resultats`, `resultats/[eleveId]` ; page de l'exercice (essais,
  badge, « Vérifier » grisé, « Mes essais », « Reprendre ce programme ») ; source `blockly` de
  « Mon travail » ; avertissement de « Modifier » ; « Donner » / « Résultats » dans « Mes
  exercices ». API `essais` : `reussi` (compté en base) et `aSonNom`. `VerdictBlocs` sorti
  d'`ExerciceBlocsEleve` ; `verdict-lu.ts` (`estVerdict`, `resumeVerdict`) ;
  `BlocsBacASable` : `lectureSeule`, `chargerProgramme`.
- **Bug trouvé à l'écran** : nombre d'essais de « Donner » lié à un champ nombre → `.trim()`
  sur un nombre, l'envoi ne partait pas. Résumé d'un essai vide : « programme illisible » (faux)
  → le message du verdict.
- Vu à l'écran (Playwright, serveur du worktree, comptes fictifs prof et élève01) : donner à un
  élève avec 3 essais, Mon travail, essai raté, essai réussi (badge, « Essais : 2 sur 3 »),
  3e essai → « Vérifier » grisé et « Tu as utilisé tes 3 essais », historique, reprise d'un
  essai, Mon travail « Fait », résultats, essais de l'élève en lecture seule, Modifier averti,
  téléphone 390 px ; 0 erreur de console.
- **Audit `security-auditor` (opus) : aucun bloquant, rien à corriger** (faibles : réponses de
  l'API lues sans Zod dans les `load` ; un prof voit les essais d'un élève par son UUID, conforme
  à § 11).
- **Revue `code-reviewer`** : aucun bloquant. Corrigé, test vu rouge avant pour 1, 2, 6 :
  (1) « Reprendre » d'un essai illisible effaçait le programme en cours → il revient intact ;
  (2) « Mon travail » gardait l'affectation de classe la plus récente, « Vérifier » la plus
  ancienne → même choix partout ; (3) titre « Mes essais » quand l'historique est coupé à 100 ;
  (5) avertissement de « Modifier » aussi quand il reste des essais sans affectation ;
  (6) `estVerdict` vérifie chaque valeur de départ (le rendu levait sur `null`) ; (7) « Le dessin
  n'est pas celui attendu » (vue du prof). **Non changé** : (4) « Tu as utilisé tes 200 essais »
  au plafond caché, message tranché par David le 2026-12-09.
- Mergée le 2026-12-09 (#3818) ; CI rouge une fois : pages neuves absentes du plan du site
  (`sitemap-pages.test.ts`), exclues comme `modifier`.
