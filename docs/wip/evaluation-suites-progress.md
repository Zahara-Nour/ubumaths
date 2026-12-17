# Évaluation « suites », 1re spé — journal

## Reprendre ici

_Mis à jour le 2026-12-17, PR des cases à cocher._

- **État** : #4203, #4204 mergées ; 3e PR : QCM en cases à cocher (`buildSerie` option `choix: 'cases'`, case dessinée au PDF par `escapeTypst`), cadres des questions à rédiger fixés à 5 lignes ; 3 pages par sujet ; tests, check, cliquet, essai local verts.
- **Prochaine action** : merger, puis David lance depuis le dépôt principal `pnpm tsx scripts/create-evaluation-suites-1spe.ts --publier`.
- **En attente de David** : faire des cases le défaut de toutes les séries figées ? (aujourd'hui : option, lettres par défaut) ; le `--publier`.
- **Pièges** : pas de crochets dans la case Typst (le corrigé ré-échappe `[ ]`) ; `data/` ignoré par git ; anciens scripts de fiches sans version de fiche (L208).
- **Worktree / branche** : `../ubumaths-wt-serie-choix-cases`, `feat/serie-choix-cases`.

## Demande (2026-12-16)

David a donné aux élèves une série de 47 modèles (suites, 1re spé) pour préparer l'évaluation, et veut
une fiche d'évaluation de 20 questions tirée de ces modèles : **2 sujets**, **un cadre de réponse sous
chaque question**, titre « Évaluation sur les suites », **1 h**, **sans calculatrice**.

## Choix

- Fiche d'automatismes (ADR 0011, séries figées par graine) de type `assessment`, `answers_on_sheet`
  (ADR 0030, mode `question`) : ces outils existent, aucun code de l'appli touché.
- Cartes de cours exclues (6 sur 47). Doublons de titre : un seul gardé.
- Chaque sujet : 4 exercices (généralités 4, arithmétiques 7, géométriques 6, sens de variation 3).
  Sujets A et B : mêmes modèles, mêmes places, graines 101-120 et 201-220.

## Relecture de la simulation

- Aucune question dégénérée (raison 0 ou 1, doublon) dans les deux sujets.
- Les variations tirées diffèrent parfois d'un sujet à l'autre (ex. 1 q. 2 : récurrence en A, forme
  explicite en B) : mêmes notions, pas la même question mot pour mot.
- Sujet B : ex. 2 q. 1 (5 ; 10 ; 20 ; 40 ; 80, pas arithmétique) et ex. 3 q. 1 (80 ; 40 ; 20 ; 10 ; 5,
  géométrique) se ressemblent beaucoup.
- Cadres : estimés d'après le corrigé rédigé, donc grands même pour un QCM.

## Écriture

- Les scripts de fiches copiés (fonctions affines, automatismes) n'écrivent ni `worksheet_version_id`
  ni `line_id`, obligatoires depuis ADR 0050 : un `--publier` aurait échoué. Corrigé ici
  (`editedWorksheetVersionId` après l'insert : v1 créée par `worksheets_first_version`) ; les 34
  autres scripts → écart L208.
- `--essai-local` : même écriture sur la base locale (auteur = un prof local), relecture des lignes,
  puis tout effacé par le retour arrière. Vert le 2026-12-16.

## Relecture (code-reviewer, Sonnet)

- Corrigé : titres d'exercice courts en base (« Généralités sur les suites »…, imprimés tels quels
  dans « Exercice 1 : … ») et simulation qui imprime les vrais titres (fiche « … — sujet A ») ;
  école lue dans le profil de l'auteur (plus codée en dur) ; garde de base sur le nom d'hôte exact.
- Non corrigé (mineur, comme le script de 2nde) : Ctrl-C pendant l'écriture ne défait rien (la
  relance est arrêtée par la garde sur le titre des fiches) ; orphelin si `createExercise` échoue
  puis rate son propre retrait.

## Réponses de David (2026-12-17)

- Les 20 modèles : oui.
- Cadres des QCM : « pourquoi des cadres ? il suffit que l'élève entoure la bonne réponse » → aucun
  cadre pour une question à choix (12 par sujet), cadre estimé pour les 8 autres.
- Doublon du sujet B : « je suis ta reco » → graine 228 pour ex. 2 q. 1 (8 ; 5 ; 2 ; 1 ; −2, pas
  arithmétique), au lieu de 5 ; 10 ; 20 ; 40 ; 80.

## Cases à cocher (2026-12-17)

David : « je préférerais avoir des cases à cocher plutôt que des numéros ou des lettres ». Option
`choix: 'cases'` de `buildSerie` (défaut inchangé : lettres, aucune fiche existante touchée) :
`☐ …` à l'énoncé, `☑ **…**` au corrigé sans « Réponse : ». Le caractère ☐ de la police est trop petit
(hauteur d'une minuscule) : `escapeTypst` le remplace par `#box(0,85 em, trait 0,6 pt)`, ☑ par la même
boîte avec ✓. Premier essai avec `[]` : le corrigé ré-échappe les crochets → « missing argument: body » ;
d'où une case sans crochets. Les cases grandissent un peu les lignes : sujet B sur 4 pages pour une
ligne → cadres des questions à rédiger fixés à 5 lignes (l'estimation donnait 5 ou 8 sans cohérence).
