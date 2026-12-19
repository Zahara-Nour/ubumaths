---
title: Lot d'écarts libelles-outils — journal
date: 2026-12-19
status: PR ouverte
---

# Lot `libelles-outils` (V295, V302, V314)

## Reprendre ici

- **État** : V295, V302, V314 corrigés sur la branche, PR ouverte (2026-12-19). Revues faites (code-reviewer, security-auditor : aucun bloquant).
- **Prochaine action** : PR mergée → `pnpm db:migrate` depuis `main` (migration de données `20261219202810`, additive, rollback en commentaire), puis barrer V295, V302, V314 au registre et clore le lot (`fait (#PR, date)`, journal archivé).
- **En attente de David** : rien.
- **Pièges** : les modèles système du tableau blanc n'existent pas dans la pile de test (le test les pose dans une transaction) ; la prod n'a pas pu être lue (MCP non autorisé), la migration ne vise donc que les anciens noms exacts et dédoublonne les thèmes.
- **Worktree** : `../ubumaths-wt-ecarts-libelles-outils`, branche `fix/ecarts-libelles-outils`, serveur de dev sur 5179.

## Vérification des écarts (2026-12-19)

- V295 : « Saisie dans Calcul » (`AtelierSettings.svelte:115`), « historique de Calcul » (`history-import.ts:36`), « Convertir » grisé (`actions.ts`, `NOT_YET_REASON`) : présents. La console s'appelle aujourd'hui « Console ».
- V302 : « Whiteboard » (`public-nav-items.ts:92`), titre d'onglet (`whiteboard/+page.svelte:23`), accents (`FloatingToolbar`, `WhiteboardToolbar`, `TemplatePickerModal`, `ColorPicker`), « Feutre » (barres) / « Marqueur » (`document.ts:782`), `Page {i}/{pageCount}` (`Whiteboard.svelte:949`), `prompt()` (`FileDrawer.svelte:675`) : présents. Noms des modèles (« Papier pointe », « Papier ligne », « Repere orthonorme », « Papier isometrique ») : lignes `whiteboard_templates` en base.
- V314 : thèmes = colonne `tags` de `dictionary_entries` ; trois mal écrits : `operations` (41 entrées), `calcul-littéral` (38), `racines-carrees` (5). « Niveau : » sans `whitespace-nowrap` (`glossaire/+page.svelte:229`).

## Phase 0 (validée par David le 2026-12-19)

1. « Convertir » : le clic écrit la valeur de la carte dans la console (`.convertir` agit sur le dernier résultat), puis prépare `.convertir ` ; l'élève tape l'unité.
2. Le stylo s'appelle « Feutre » partout (tableau blanc, mode annotation, diapositives).
3. « Page x/y » masqué tant qu'il n'y a aucune page.
4. « Local » : le nom se demande dans une fenêtre du site (`SaveAsDialog` réutilisé), plus par `prompt()`.
5. Noms en base : migration de données (modèles système accentués, thèmes `opérations`, `calcul littéral`, `racines carrées`).

## Fait

- V295 : Convertir câblé (`desk.svelte.ts`, liste `NOT_YET` retirée), « Saisie dans la console », « historique de la console », « Intersection : ». Vu à l'écran : `1200 m = 1,2 km` après un `3 kg` tapé entre-temps.
- V302 : menu et onglet « Tableau blanc », accents (barres, modèles, menu contextuel, instruments, styles), « Feutre », compteur de pages, fenêtre de nom. Vu à l'écran (`pnpm voir /whiteboard --compte prof`).
- V314 : thèmes lisibles (migration, sans doublon), « Niveau : » insécable. Vu à l'écran (`pnpm voir /glossaire --ordi`).
- Revues : code-reviewer (« Marqueur » restant dans les diapositives → corrigé) ; security-auditor (doublons possibles → dédoublonnage + test ; rollback réversible mais pas exact → dit dans son commentaire).
