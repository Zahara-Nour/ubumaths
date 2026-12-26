# Lot d'écarts `editeur-riche` — journal

## Reprendre ici

- **État** : V323 et V322 codés, findings R1 à R5 de la relecture corrigés (§ Relecture), PR ouverte.
- **Prochaine action** : `pnpm pr:merger <n>` jusqu'au merge, puis clore le lot (skill `prendre-lot` § 7).
- **En attente de David** : rien.
- **Pièges** : la section « Texte » de la barre est ouverte d'office (un clic la referme). Une entrée `git stash` de cette session (app.css, déjà récupéré) reste dans la pile commune : à laisser à David.
- **Worktree** : `../ubumaths-wt-ecarts-editeur-riche`, branche `fix/ecarts-editeur-riche`.

## Relecture (code-reviewer, 2026-12-21)

- **R1 (important)** : `]` ou `[` dans un mot coloré corrompt l'enregistrement (`markdown-export.ts`, pas d'échappement). `a]b` rouge → `[a]b]{.rouge}`, relu en texte brut ; `a[b` → couleur décalée. Vérifier si le parseur relit `\[` `\]` ; sinon ne pas colorer ce nœud. Ajouter les cas au test d'aller-retour.
- **R2 (important)** : un lien coloré perd sa couleur à la réouverture : `[[x]{.rouge}](url)` relu avec la seule marque `link`. Soit le nœud lien du parseur porte `color` (extension de l'ADR 0042 → phase 0), soit pas de couleur écrite sur un texte lié.
- **R3 (mineur)** : formule en ligne sélectionnée avec le texte : couleur perdue à l'export (le parseur sait `color` sur `math-inline`, l'export ne l'écrit que sur le texte). Traiter ou documenter comme limite.
- **R4 (mineur)** : `@tiptap/extension-underline` encore dans `package.json`, importé nulle part → `pnpm remove`.
- **R5 (mineur)** : commentaires périmés : `types.ts:36-38` (Underline, Subscript, Superscript, Text alignment), `// Check alignment` orphelin dans `RichTextEditor.svelte` (~l. 452), `editor-config.ts:52`.
- **Corrigés le 2026-12-21** : R1 et R2 → pas de couleur écrite sur un texte lié ni sur un texte ou une formule à crochet (limites dites dans `editeur-riche.md`, aucune extension de l'ADR 0042) ; R3 → la formule en ligne colorée s'écrit `[$x$]{.nom}` et se relit ; R4 → dépendance retirée ; R5 → commentaires. Tests dans `texte-colore.test.ts` (rouges avant).
- Vérifiés sans problème : contenus HTML existants (`<u>`, `<sub>` ignorés, sans erreur), alignement des cellules de tableau, règle `app.css` (puces, liens, titres, mode sombre), bouton couleur selon `writesMarkdown`.

## Écarts

- **V323** — corrigé : 9 infobulles accentuées dans `RichTextEditor.svelte`, « Plein écran » / « Quitter le plein écran », « Retour à l’éditeur ». Doc `docs/systeme/editeur-riche.md` : puce retirée de « Ce qu'on pourrait améliorer ».
- **V322** — choix de David (2026-12-21, critère « ne pas devoir revenir dessus ») : garder la couleur, écrite `[texte]{.nom}` (ADR 0042) ; retirer souligné, indice, exposant et alignement de paragraphe (aucune écriture ubumark ; un ajout restera possible plus tard sans rien défaire). Fait : `text-color.ts` (l'éditeur retient la valeur écran du nom, jamais une teinte), export et import, `TEXT_COLORS` en noms de la palette, bouton couleur seulement si l'éditeur écrit du markdown (ni message ni chat), extensions et dépendances retirées, alignement des cellules de tableau intact. Trouvé en vérifiant à l'écran : `app.css` forçait tous les mots de l'éditeur en couleur du texte (`!important`), la couleur n'y avait jamais été visible ; règle restreinte. Tests : `texte-colore.test.ts`, `RichTextEditor-barre-markdown.svelte.test.ts`.
