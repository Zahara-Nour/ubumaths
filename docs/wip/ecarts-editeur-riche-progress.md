# Lot d'écarts `editeur-riche` — journal

## Reprendre ici

- **État** : V323 et V322 codés sur la branche (2 commits), tests verts, relecture `code-reviewer` (Sonnet) lancée ; si son rapport est perdu après un `/clear`, la relancer sur `git diff origin/main...HEAD`. PR pas encore ouverte.
- **Prochaine action** : traiter les findings de la relecture, pousser, ouvrir la PR, `pnpm pr:merger <n>`, puis clore le lot (skill `prendre-lot` § 7).
- **En attente de David** : rien.
- **Pièges** : la section « Texte » de la barre est ouverte d'office (un clic la referme). Une règle `!important` de `app.css` masquait toute couleur dans l'éditeur. Une entrée `git stash` de cette session (app.css, déjà récupéré) reste dans la pile commune : à laisser à David.
- **Worktree** : `../ubumaths-wt-ecarts-editeur-riche`, branche `fix/ecarts-editeur-riche`.

## Écarts

- **V323** — corrigé : 9 infobulles accentuées dans `RichTextEditor.svelte`, « Plein écran » / « Quitter le plein écran », « Retour à l’éditeur ». Doc `docs/systeme/editeur-riche.md` : puce retirée de « Ce qu'on pourrait améliorer ».
- **V322** — choix de David (2026-12-21, critère « ne pas devoir revenir dessus ») : garder la couleur, écrite `[texte]{.nom}` (ADR 0042) ; retirer souligné, indice, exposant et alignement de paragraphe (aucune écriture ubumark ; un ajout restera possible plus tard sans rien défaire). Fait : `text-color.ts` (l'éditeur retient la valeur écran du nom, jamais une teinte), export et import, `TEXT_COLORS` en noms de la palette, bouton couleur seulement si l'éditeur écrit du markdown (ni message ni chat), extensions et dépendances retirées, alignement des cellules de tableau intact. Trouvé en vérifiant à l'écran : `app.css` forçait tous les mots de l'éditeur en couleur du texte (`!important`), la couleur n'y avait jamais été visible ; règle restreinte. Tests : `texte-colore.test.ts`, `RichTextEditor-barre-markdown.svelte.test.ts`.
