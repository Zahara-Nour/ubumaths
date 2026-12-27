# Chantier `tester-series` — tester une série comme un élève, aperçu fidèle

## Reprendre ici

_Mis à jour le 2026-12-27, PR 1 ouverte._

- **État** : PR 1 (séries) prête : l'aperçu lance les séries, ▶ « Tester » dans l'éditeur, « Tester » sur la page de la série.
- **Prochaine action** : PR 2, l'aperçu fidèle pour les exercices, les fiches et les objectifs.
- **En attente de David** : rien.
- **Pièges** : les pages `dashboard/student/**` refusent un prof (`+layout.server.ts`) ; la page élève d'un exercice écrit (`view`, `complete`), l'aperçu ne doit rien écrire.
- **Worktree / branche** : PR 1 `../ubumaths-wt-tester-series`, `feat/tester-series-modele`.

## Demande de David (2026-12-27)

Dans « Je vérifie que j'ai compris » d'un modèle de chapitre, le prof ne peut pas tester les séries, ni
dans l'éditeur ni dans « Voir comme un élève », qui ouvre la page de modification. « Voir comme un
élève doit se comporter exactement comme l'interface de l'élève. »

Cette demande **remplace** la réponse Q1 = (b) du chantier `apercu-modele-chapitre` (2026-12-03).

## Découpage

1. **Séries** (PR 1) : lancement depuis l'aperçu, l'éditeur (modèle et chapitre de classe) et la page
   de la série ; « Quitter » ramène à la page de départ ; maîtrise à zéro sur les cartes.
2. **Le reste de l'aperçu** (PR 2) : un exercice et une fiche s'ouvrent comme chez l'élève, sans rien
   enregistrer ; les objectifs montrent leurs cases.

## Journal

- 2026-12-27 : PR 1. Parcours joué dans un navigateur (aperçu et modèle → série → « Quitter ») : aucune
  écriture. `code-reviewer` sans bloquant, trois remarques mineures corrigées.
