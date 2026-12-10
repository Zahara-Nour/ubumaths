# Chantier « blockly-suites » — suites de « Blocs »

## Reprendre ici

_Mis à jour le 2026-12-10, après #3831._

- **État** : (a) fonctions (#3827) et (b) « demander un nombre » + « renvoyer » (#3831) mergées, pas en prod (`deploy:prod` sur demande de David) · **Prochaine action** : (d) « Archiver » un exercice de « Mes exercices » (Q6 A, § 2) : nouveau worktree `ubumaths-wt-blockly-suites-archiver`, branche `feat/blockly-archiver` (migration probable : poser d'abord la question d'accès à David) ; puis (c) chapitre de « Mon cours » · **En attente de David** : rien · **Pièges en cours** : `creerMoteur` ne se touche pas ; `IMBRICATION_EXECUTION_MAX` (1 000) garde la pile JS · **Worktree / branche** : aucun.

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
