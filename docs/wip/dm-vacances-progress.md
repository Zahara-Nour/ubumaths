# DM de vacances 1re spé (annales de l'épreuve anticipée) — journal

## Reprendre ici

- **État** : sources vérifiées (assert_all OK, check:ubumark 0, débords 0) ; pages PDF (fiche 2 p., corrigé 3 p.) relues par la session : justes ; script `scripts/create-dm-vacances-eam-1spe.ts` : `--essai-local` réussi, puis `--local` écrit (fiche locale `f5e51ddd`, vue avec `pnpm voir` : devoir maison, 3 exercices, 0 erreur de console) ; migration jouée en LOCAL, **acceptée par David** ; écart V315 au registre.
- **Prochaine action** : revue `code-reviewer` (Sonnet) du script, puis `gh pr create`, `pnpm pr:merger <n>` en fond, merge au vert.
- **En attente de David** (après merge) : `pnpm db:migrate` depuis `main` puis `pnpm tsx scripts/create-dm-vacances-eam-1spe.ts --publier` (écriture en prod = David) ; ensuite § 1 de `docs/pratiques/fiches-exercices.md` à compléter avec les id de prod.
- **Pièges** : jamais le nom du site d'origine du LaTeX ; `data/` ignoré par git → `git add -f` ; `pnpm fiche:verifier` exige sections + en/ (lancé sur une copie au scratchpad) ; détail cosmétique : noms A et B un peu collés aux courbes sur le schéma du corrigé E3.
- **Worktree** : `../ubumaths-wt-dm-vacances`, branche `feat/dm-vacances-eam-1spe` (poussée).

## Décisions de David (2026-12-17)

- 3 exercices d'annales de l'épreuve anticipée, fournis en LaTeX : E1 juin 2026 Antilles Ex 2 (cinéma, probabilités conditionnelles et variable aléatoire), E2 sujet 0 (2025) Ex 2 (population, suite arithmético-géométrique), E3 septembre 2026 Antilles Ex 1 (parabole et droite, position relative).
- Nouveau type de source **« Épreuve anticipée »** (migration, comme « Bac » et « Concours ») ; titres « EAM … Ex n ».
- **Un thème par exercice** : Probabilités, Suites, Second degré.
- Fiche de type **devoir maison** (`homework`, première en base), « DM de vacances — annales de l'épreuve anticipée », brouillon.
- **Énoncés mot pour mot**, **corrigés plus détaillés** que l'original (élèves seuls pendant les vacances).

- **Migration du type de source acceptée** (2026-12-17) : question d'accès tranchée (aucun changement d'accès).

## Choix faits sans David (à signaler)

- Catégorie des exercices : `synthese` (exercice d'annales qui mêle plusieurs capacités).
- Rangement : E1 → probabilités totales + loi d'une variable aléatoire ; E2 → suite auxiliaire ; E3 → Second degré (Fonctions) + position relative de deux courbes.
