# Évaluation « suites », 1re spé — journal

## Reprendre ici

_Mis à jour le 2026-12-16, avant la PR._

- **État** : script `scripts/create-evaluation-suites-1spe.ts` écrit, simulation verte (20 modèles retrouvés, 8 séries validées), PDF des 2 sujets compilés et relus (5 p. par sujet, corrigé 4 p.), écriture essayée en base locale (`--essai-local`, tout effacé ensuite).
- **Prochaine action** : merger la PR, puis David lance `--publier` (écriture en prod = David).
- **En attente de David** : (1) les 20 modèles retenus (question posée deux fois, pas encore de réponse) ; (2) taille des cadres des QCM (petits cadres fixés par le script, ou réglage dans la fiche).
- **Pièges** : une ligne de fiche exige `worksheet_version_id` et `line_id` (ADR 0050) — les anciens scripts de fiches ne le font pas (écart L208) ; `data/` est ignoré par git (les PDF se refont par la simulation) ; un exercice figé ne suit plus son modèle.
- **Worktree / branche** : `../ubumaths-wt-evaluation-suites`, `feat/evaluation-suites-1spe`.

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
