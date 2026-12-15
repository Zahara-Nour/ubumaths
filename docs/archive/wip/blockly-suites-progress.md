# Chantier « blockly-suites » — suites de « Blocs »

## Reprendre ici

_Mis à jour le 2026-12-14 : chantier CLOS._

- **État** : clos. (a) fonctions #3827, (b) « demander un nombre » #3831, (d) « Archiver » #3834, et (c) chapitre de « Mon cours » #4008 (fait dans le chantier `mon-travail`, PR 5, relu à la lumière de l'ADR 0053 : publier = ouvrir, jamais « Mon travail »). Tout en prod (v0.152.0), migrations jouées. Durable dans [`docs/systeme/blockly.md`](../../systeme/blockly.md) et `docs/systeme/cours-et-chapitres.md`.
- **Worktree / branche** : aucun.

## 1. Origine

Suite du chantier `blockly-playground` (clos le 2026-12-09, journal `docs/archive/wip/blockly-playground-progress.md`, doc `docs/systeme/blockly.md`) : les points laissés pour plus tard (§ « Reprendre ici » de ce journal).

## 2. Phase 0 — validée par David le 2026-12-10 (« je valide »)

- **Q0, ordre** : (a) fonctions → (b) « demander un nombre » → (d) « Archiver » → (c) chapitre de « Mon cours ».
- **(a) Fonctions**
  - **Q1 A** : les deux blocs de Blockly, « faire quelque chose » (sans résultat) et « faire quelque chose et rendre », avec ou sans paramètres.
  - **Q2** : les paramètres vivent dans la fonction seulement ; les autres variables sont communes à tout le programme (comme Scratch) ; l'aperçu Python ajoute `global` là où il faut.
  - **Q3** : blocs permis dans les exercices ; nouvelle exigence possible « le programme doit définir une fonction ».
  - **Limites** : récursion permise, bornée (« Trop d'appels imbriqués : le programme a été arrêté ») ; le nombre de pas compte les pas faits dans les fonctions.
  - **Erreurs** (bloc fautif surligné) : appel d'une fonction supprimée ; paramètre sans valeur ; « rendre » hors d'une fonction ; fonction qui ne rend rien utilisée comme valeur.
- **(b) « Demander un nombre »** (page libre seulement)
  - **Q4 A** (architecture) : **rejouer**. Le programme tourne jusqu'à la question, s'arrête, montre un champ dans la console ; à la réponse, il est relancé depuis le début avec les réponses déjà données, les tirages au hasard gardent leurs valeurs. Moteur presque intouché, corrections des exercices pas du tout.
  - **Limites / erreurs** : réponse non numérique → « Écris un nombre », le champ reste ; « Arrêter » pendant la question ; au-delà de 50 questions dans une exécution → arrêt ; absent de la boîte à outils des exercices, présent quand même → « Ce bloc n'est pas permis ici ».
- **(c) Chapitre de « Mon cours »**
  - ⏸ **En pause le 2026-12-10** : David remet en question « publier = donner » et ce que remplit « Mon travail » → chantier `mon-travail`.
  - **Q5** (ADR 0005) : publier l'exercice dans le chapitre le **donne** à la classe (affectation de l'étape 3, tout suit : « Mon travail », essais, résultats) ; dépublier le retire du chapitre, garde affectation et essais ; élève sorti de la classe relit ce qu'il a reçu.
  - **Question d'accès** (validée) : les élèves de la classe lisent, dans le chapitre, titre, consigne et programme de départ d'un exercice non public publié dans ce chapitre — jamais la solution ni les cas cachés ; c'est ce qu'une affectation donne déjà, plus la place dans le chapitre. Personne d'autre ne gagne d'accès.
- **(d) « Archiver »**
  - **Q6 A** : archiver un **exercice** de « Mes exercices » : il sort de la liste (onglet « Archivés »), rien n'est effacé, il ne peut plus être donné. Pas d'archivage d'affectation (« Retirer » garde déjà les essais).

## 3. PR (a) — fonctions (2026-12-10, branche `feat/blockly-fonctions`)

- **Moteur** (`programme/interpreteur.ts`) : blocs `procedures_*` de Blockly ; définitions = piles à part, retrouvées par nom sans majuscules ; paramètres sauvés puis rendus (valeur d'avant ou aucune) ; « si … retourner » par exception `Retour` ; `APPELS_IMBRIQUES_MAX = 200` ; erreurs `trop-d-appels`, `fonction-inconnue`, `parametre-sans-valeur`, `rendre-hors-fonction`, `fonction-sans-resultat`.
- **Boîte à outils** : catégorie dynamique `PROCEDURE` (« Fonctions ») ; test : tout ce que Blockly y propose est connu du moteur.
- **Aperçu Python** : celui de Blockly, juste (`global` pour les variables communes, pas pour le paramètre) ; figé par un test.
- **Exercices** : exigence `fonction` (définition ET appel actifs), case « Doit définir une fonction et s’en servir », phrase « Définis une fonction et sers-t’en. » ; `.default(false)` pour les exercices déjà en base (test d'intégration des routes mis à jour : la lecture rend `fonction: false`).
- **Choix fait seul (à signaler à David)** : l'exigence demande une définition **et** un appel (« définir » seul laisserait passer une fonction jamais utilisée) ; libellés alignés sur Blockly : « si … retourner ».
- **Tranché par David le 2026-12-10** : exigence « fonction » = définir ET appeler, **gardée** (« oui »). Libellé « retourner » → « renvoyer » **validé** (« je valide »), à faire dans la PR (b).
- **Vu à l'écran** (Chromium, serveur du worktree) : factorielles 1 à 6 par une fonction récursive, catégorie « Fonctions » ouverte, erreur « Il manque la valeur du paramètre « n » dans cet appel de « fact ». » avec le bloc surligné, case du formulaire du prof ; 0 erreur de console.
- **Revue `code-reviewer` (opus)** : aucun bloquant. Corrigé, tests vus rouges avant : (1) la pile de JavaScript débordait avant 200 appels quand chaque appel imbrique une expression profonde (« programme illisible » au lieu de « trop d'appels », et serveur ≠ navigateur) → borne `IMBRICATION_EXECUTION_MAX = 1 000` sur les blocs en cours d'exécution ; (2) un bloc accroché sous une définition (état forgé) n'était pas vérifié → refusé. **Assumé** (écrit dans la doc) : l'exigence « fonction », comme « boucle » et « condition », accepte du code jamais exécuté.

## 4. PR (b) — « demander un nombre » (2026-12-10, branche `feat/blockly-demander`)

- **Moteur** : bloc `demander_nombre` (valeur, entrée `QUESTION`) ; options `demander` (permis : page « Blocs » seulement) et `reponses` (rejeu). Sans réponse → erreur `question` (texte + `blocId`) ; avec → l'échange « question réponse » s'écrit dans la console ; `QUESTIONS_MAX = 50` → `trop-de-questions` ; hors de la page → `bloc-non-permis` avant l'exécution, même désactivé (erreur de programme dans la vérification des exercices).
- **Page** (`BlocsBacASable`, prop `demander`, passée par `/blocs` seule) : champ dans la console, « Valider », « Arrêter » (« Programme arrêté. ») ; graine du hasard tirée à « Lancer », gardée à chaque relance ; tracé de la tortue repris où il en était ; réponse lue par `lireNombreEcrit` (virgule, point, −), sinon « Écris un nombre. ».
- **Boîtes à outils** : `PROGRAMME_TOOLBOX` (page, bloc dans « Afficher ») / `PROGRAMME_TOOLBOX_EXERCICE` (sans) ; absent des blocs à interdire du formulaire (`BLOCS_PAGE_SEULEMENT`).
- **« renvoyer »** à la place de « retourner » (`PROCEDURES_DEFRETURN_RETURN`, message `rendre-hors-fonction`, nom du bloc dans le formulaire).
- **Aperçu Python** : `float(input('…'))`.
- **Vu à l'écran** (Chromium, serveur du worktree, 1440 × 900) : deux questions puis la somme (« Premier nombre ? 3,5 / Second nombre ? 4 / 7,5 »), « abc » refusé (« Écris un nombre. »), « Arrêter », catégorie « Fonctions » avec « renvoyer » ; 0 erreur de console.
- **Revue `code-reviewer` (opus)** : aucun bloquant. Corrigé : (1) test de `verifierExercice` avec un état forgé qui contient le bloc (un seul message, étape `programme`) ; (2) test de composant (navigateur) du parcours : focus, « Écris un nombre », graine gardée entre deux relances (vu rouge en retirant la graine à chaque relance), « Arrêter », bloc refusé sans `demander` ; (4) espaces insécables acceptés dans la réponse ; (5) champ sorti de la région `role="log"`, focus après `tick()`. (3) aperçu Python : espace après la question comme dans la console ; `float` assumé (aperçu jamais exécuté).

## 5. PR (d) — « Archiver » (2026-12-10, branche `feat/blockly-archiver`)

- **Tranché par David le 2026-12-10** (« je valide ») : question d'accès → personne ne gagne de lecture ; (1) ce qui a été donné continue (« Mon travail », « Vérifier », résultats), seul « donner à nouveau » est refusé ; (2) public archivé : hors de la liste publique, lien direct ouvert ; (3) désarchiver à tout moment ; (4) modifier un archivé : permis.
- **Base** (migration `20261210055917_blocs_exercices_archives.sql`, additive) : `blockly_exercises.archived_at` ; policy d'écriture des affectations + `e.archived_at IS NULL` ; index public partiel `WHERE is_public AND archived_at IS NULL`. Lecture inchangée. Pas de trigger : archiver ne touche pas `updated_at` (clé du programme gardé par l'élève).
- **API** : `PATCH /api/blockly-exercises/[id]` `{ archive }` ; listes filtrées (`archived=true` pour l'onglet) ; donner un archivé → 409.
- **Pages** : onglets « En cours » / « Archivés » de « Mes exercices » (`?onglet=archives`), boutons Archiver / Désarchiver, « Donner » caché dans l'onglet « Archivés » ; page « Donner » : note, sans formulaire, affectations et « Retirer » gardés ; badge « Archivé » pour un prof sur la page de l'exercice.
- **Tests** (vus rouges sans la migration ni la route : 4 rouges) : `blocs-affectations-rls.test.ts` (archivé non donnable, par l'auteur ni public par un autre ; désarchivé donnable ; déjà donné lu par l'élève ; public archivé lu par anon ; archiver ce qui n'est pas à soi refusé) ; `blocs-affectations-routes.test.ts` (listes, 409, « Vérifier » encore, désarchiver ; 403 / 404 / 400).
- **Vu à l'écran** (Chromium, serveur du worktree 5177, compte prof, 1440 × 900) : onglets, icônes Archiver / Désarchiver, page « Donner » d'un archivé (note, « Déjà donné à », « Retirer ») ; 0 erreur de console.
- **Revue** `code-reviewer` + `security-auditor` (opus) : aucun bloquant. Corrigé : rollback écrit qui recrée l'index partiel emporté par le `DROP COLUMN`. **Assumé** : « Donner » reste sur la page d'un archivé (il mène aux affectations et à « Retirer ») ; ré-archiver réécrit la date d'archivage (sans effet sur `updated_at`).

## 6. (c) — chapitre de « Mon cours » (2026-12-13, #4008, chantier `mon-travail`)

Repris par `mon-travail` (journal archivé `docs/archive/wip/mon-travail-progress.md`, § « PR 5 (Blocs dans un chapitre) »). Q5 de la § 2 révisée par l'ADR 0053 : publier dans un chapitre **ouvre** l'exercice à la classe (affectation sans date ni nombre d'essais), il n'entre pas dans « Mon travail » ; dépublier ne le ferme pas (« Retirer » pour fermer) ; il entre dans un modèle de chapitre comme une fiche ; absent du lien de consultation du cours. Table `chapter_blockly_exercises` (migration `20261213135909`), module `src/lib/server/chapter-blockly.ts`.
