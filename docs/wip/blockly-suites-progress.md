# Chantier « blockly-suites » — suites de « Blocs »

## Reprendre ici

_Mis à jour le 2026-12-10, phase 0 validée._

- **État** : phase 0 validée (Q0 à Q6, question d'accès de (c)) · **Prochaine action** : PR (a) fonctions, branche `feat/blockly-fonctions` · **En attente de David** : rien · **Pièges en cours** : `creerMoteur` (tortue et calcul en prod) ne se touche pas, le moteur de « Blocs » est `src/lib/shared/blockly/programme/` · **Worktree / branche** : `ubumaths-wt-blockly-suites` / `feat/blockly-fonctions`.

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
