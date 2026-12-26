# Évaluation « suites », 1re spé — journal

## Reprendre ici

_Mis à jour le 2026-12-17, après #4208. Chantier terminé._

- **État** : #4203, #4204, #4205, #4207, #4208 mergées. Prod : fiches `039e9e20` (A) et `d6b0e6dd` (B), cases à cocher, QCM sans cadre, autres questions cadre 5 lignes, brouillons, 0 distribution (vérifié en lecture). Anciennes fiches retirées par `--retirer --confirmer`. Cases à cocher = forme par défaut des QCM imprimés.
- **Prochaine action** : aucune ; à la clôture, verser le durable (déjà dans `docs/systeme/` et `docs/pratiques/fiches-exercices.md`) et archiver ce journal.
- **En attente de David** : rien (distribution des fiches depuis l'appli quand il veut).
- **Pièges** : `--publier` seulement depuis `main` à jour ; L208.
- **Worktree / branche** : aucun.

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

## Création en prod trop tôt (2026-12-17)

David a lancé `--publier` depuis le dépôt principal pendant la CI de #4205 : `main` avait la version
« lettres à entourer » (vérifié en lecture : `answer_frame_lines` [null,0,…], énoncés `**a)**`, 0
distribution). Pour refaire avec les cases : option `--retirer` (liste, `--confirmer` supprime ; refuse
si une fiche n'est pas un brouillon de David, est distribuée, ou si un exercice sert ailleurs).

## Cases à cocher par défaut (2026-12-17)

David : « oui » (cases à cocher, forme par défaut des QCM). `buildSerie` : `choix` par défaut `cases`
(`lettres` reste en option) ; bloc ` ```choix ` hors série figée au PDF : une case par choix au lieu de
« A) … ». Les fiches déjà en base ne changent pas (énoncés figés). Leçon : sa réponse « oui pour les
cases à cocher dans les questions QCM » valait déjà pour le défaut ; je l'ai reposée à tort.
Relecture : les scripts `create-automatismes-*` rejoués produiront désormais des cases (voulu : décision
de David) ; les séries déjà en base restent en lettres. Un choix qui est un bloc (horloge) : case
au-dessus du dessin, comme « A) » avant (PDF vu).
