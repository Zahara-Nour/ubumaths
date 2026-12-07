# Évaluation de probabilités conditionnelles, 1re spé — journal

## Reprendre ici

_Mis à jour le 2026-12-07, après #3743._

- **État** : #3743 mergée (script générique `pnpm evaluation:creer` / `evaluation:verifier`, dossier `data/evaluations/probabilites-1spe/`) ; worktree retiré · **Prochaine action** : aucune côté Claude · **En attente de David** : `! pnpm evaluation:creer data/evaluations/probabilites-1spe --publier` depuis le dépôt principal (écriture en prod = David), puis clore le chantier (journal archivé) · **Pièges en cours** : `data/` ignoré par git (`git add -f`) ; dans un worktree, `PYTHON_FICHES` vers le venv du dépôt principal · **Worktree / branche** : aucun (retirés)

## Décisions de David (2026-12-07)

- Deux sujets (élèves voisins), calculatrice interdite, pas trop difficile ni trop facile.
- Partie 1 : **un seul exercice de questions courtes** (cours + technique) ; la question 6 calcule
  P(A∪B). Partie 2 : **un seul exercice sur un arbre** ; la question 6 (deux tirages
  indépendants) est retirée.
- **Pas de barème.** Durée **55 min**. Titres : « Évaluation : probabilités conditionnelles
  (sujet A/B) » ; exercices « Probabilités conditionnelles : questions courtes (sujet A/B) »,
  « Abonnements à une salle de sport (sujet A) », « Emprunts à la médiathèque (sujet B) ».
- Dégager **un script générique** pour les évaluations (validé : un dossier `data/evaluations/<nom>/`,
  deux commandes, mêmes garde-fous que les scripts d'avant) ; les anciens scripts restent tels quels.

## Vérifications

- Calculs : `python3 data/evaluations/probabilites-1spe/verif/assert_all.py` (fractions exactes).
- Rendu : `pnpm evaluation:verifier` — 169 formules sans problème, 0 débord, pages relues.
- Simulation `pnpm evaluation:creer` (lecture seule de la prod) : 4 exercices, 2 fiches validés.
