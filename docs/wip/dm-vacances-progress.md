# DM de vacances 1re spé (annales de l'épreuve anticipée) — journal

## Reprendre ici

- **État** : PR #4216 **mergée** (2026-12-17 14:43, CI verte) : sources, script `scripts/create-dm-vacances-eam-1spe.ts` (revue `code-reviewer` sans bloquant ; cast `as never` retiré), migration `20261217130349_type_source_epreuve_anticipee.sql` (additive, jouée en LOCAL seulement). Fiche locale `f5e51ddd` vue à l'écran. Écart V315 au registre.
- **Prochaine action** : aucune côté session tant que David n'a pas publié ; ensuite compléter le § 1 de `docs/pratiques/fiches-exercices.md` avec les id de prod, puis verser le journal (archive).
- **En attente de David** : depuis `main`, `pnpm db:migrate` (pousse TOUTES les migrations en attente) puis `pnpm tsx scripts/create-dm-vacances-eam-1spe.ts --publier` (écriture en prod = David). La simulation en prod s'arrête tant que la migration n'est pas appliquée (voulu).
- **Pièges** : jamais le nom du site d'origine du LaTeX ; `data/` ignoré par git → `git add -f` ; `scripts/` hors du typecheck (`check:incremental`) : vérifier un script avec `tsgo -p` sur un tsconfig temporaire ; détail cosmétique : noms A et B un peu collés aux courbes sur le schéma du corrigé E3.
- **Worktree** : aucun (retiré au merge) ; le journal vit sur `main`.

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
