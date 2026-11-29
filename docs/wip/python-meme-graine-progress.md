# Chantier « python-meme-graine » — même hasard pour l'élève et la solution dans la case Python

> Petit chantier à part du chantier `questions-2de-programmes` (décision D2 de David, 2026-11-29). Il prépare
> le lot 2 de ce chantier (points 230, 234, 392 : programmes qui tirent au hasard).

## Reprendre ici

_Mis à jour le 2026-11-29, PR ouverte._

- **État** : correctif écrit (graine refixée avant l'appel de la solution et avant celui de l'élève,
  `runOneGeneratorRefCase`), tests au vrai Pyodide verts, PR ouverte. · **Prochaine action** : CI verte →
  merge, puis lot 2 de `questions-2de-programmes`. · **En attente de David** : rien. · **Pièges en cours** :
  le test au vrai Pyodide ne tourne pas en CI ordinaire (tâche de nuit, `RUN_PYODIDE_REAL=1`) ; un test placé
  après celui de la boucle sans fin trouve le worker bloqué. · **Worktree / branche** :
  `ubumaths-wt-python-meme-graine`, `fix/python-meme-graine`.

## Phase 0 (validée par David le 2026-11-29, « go »)

- Normal : départ avec `de = randint(1, 6)` donné, l'élève compte les 6 → mêmes dés que la solution → juste.
- Limite : `randint(0, 5) + 1` donne les mêmes dés ; `random()` ou un tirage de plus → autres dés → faux
  (d'où la consigne « garde la ligne qui lance le dé »).
- Erreur : l'élève compte les 5 → message habituel « lancer(50) : ta fonction rend …, on attendait … ».
- Programmes sans hasard : inchangés. Tous les essais d'une question partent de la même graine (graine 0).

## Fait

- Test rouge d'abord : la solution elle-même, jouée comme élève, était comptée fausse (« lancer(50) : ta
  fonction rend 5, on attendait 6. »).
- `runners.ts` : `_chiphre_random.seed(...)` avant l'appel de la solution et avant celui de l'élève.
- Tests : `judge-python-case-real.svelte.test.ts` (3 cas du hasard, 8/8), `exercise-validation-real`,
  `checkpoint-validation-real` (73), `python-exercises` + `messages.checkpoints` (65), juge simulé (13).
- Revue `code-reviewer` (Opus) : aucun bloquant. Ajouté sur sa remarque : chemin des exercices (`count: 3`,
  solution qui tire au hasard) dans `exercise-validation-real` (rouge sans le correctif, 58/58 avec). Hors
  périmètre, déjà vrai avant : les cas fixes (`runOneFixedRefCase`) ne refixent pas la graine.
- Doc : `docs/systeme/ubumark.md` § Programme Python exécuté, paragraphe « Hasard ».
