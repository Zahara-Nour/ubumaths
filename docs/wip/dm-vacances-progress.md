# DM de vacances 1re spé (annales de l'épreuve anticipée) — journal

## Reprendre ici

- **État** : sources rédigées et vérifiées (`data/fiches/dm-vacances-eam-1spe/` : assert_all OK, check:ubumark 0 problème, débords 0) ; script `scripts/create-dm-vacances-eam-1spe.ts` écrit (`--essai-local` réussi) ; migration du type de source jouée en LOCAL seulement ; écart V315 (paragraphe entre deux sous-listes) au registre, contourné dans le contenu.
- **Prochaine action** : relire les PNG de `fiche.pdf` / `corrige.pdf` (compilés), `--local` + `pnpm voir` de la fiche, revue `code-reviewer`, PR.
- **En attente de David** : (1) accord sur la migration `20261217130349_type_source_epreuve_anticipee.sql` (accès : aucun changement) ; (2) `db:migrate` puis `--publier` (écriture en prod = David).
- **Pièges** : jamais le nom du site d'origine du LaTeX ; `data/` ignoré par git → `git add -f` ; `pnpm fiche:verifier` exige sections + en/ (lancé sur une copie au scratchpad).
- **Worktree** : `../ubumaths-wt-dm-vacances`, branche `feat/dm-vacances-eam-1spe`.

## Décisions de David (2026-12-17)

- 3 exercices d'annales de l'épreuve anticipée, fournis en LaTeX : E1 juin 2026 Antilles Ex 2 (cinéma, probabilités conditionnelles et variable aléatoire), E2 sujet 0 (2025) Ex 2 (population, suite arithmético-géométrique), E3 septembre 2026 Antilles Ex 1 (parabole et droite, position relative).
- Nouveau type de source **« Épreuve anticipée »** (migration, comme « Bac » et « Concours ») ; titres « EAM … Ex n ».
- **Un thème par exercice** : Probabilités, Suites, Second degré.
- Fiche de type **devoir maison** (`homework`, première en base), « DM de vacances — annales de l'épreuve anticipée », brouillon.
- **Énoncés mot pour mot**, **corrigés plus détaillés** que l'original (élèves seuls pendant les vacances).

## Choix faits sans David (à signaler)

- Catégorie des exercices : `synthese` (exercice d'annales qui mêle plusieurs capacités).
- Rangement : E1 → probabilités totales + loi d'une variable aléatoire ; E2 → suite auxiliaire ; E3 → Second degré (Fonctions) + position relative de deux courbes.
