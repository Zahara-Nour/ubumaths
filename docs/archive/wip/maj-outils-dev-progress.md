# Mises à jour des outils de développement (suite de #4201)

## Clôture (2026-12-26)

#4670 mergée : 25 paquets montés. La suite (`prettier`, écritures Svelte dépassées) est dans
`docs/wip/futurs-chantiers.md`, section « Sécurité et outillage ». Lint complet à froid : 8 Go de
mémoire et 51 minutes ; limite portée à 90 minutes.

## Ce qui a changé dans le code

- `enhance` du projet : SvelteKit 3.7 ajoute la forme `{@attach enhance(…)}` ; la nôtre ne garde que `use:enhance`.
- Démineur multijoueur : la requête sur `minesweeper_player_stats` demandait des colonnes absentes (`difficulty`, `win_rate`), échouait à chaque visite et n'était lue nulle part : retirée.
- `StatChart` (test) : Chromium 161 ne donne plus de boîte à un rectangle de hauteur nulle.
- `CubesTourner` (test) : le bouton « Vue de départ » part au rendu suivant, le test l'attend.
- Atelier : bits-ui 2.22 donne `role="dialog"` à toute bulle (`Popover.Content`) ; Ctrl+Z et Ctrl+Entrée ne marchaient plus depuis « Couleur et trait ». `WINDOW_SELECTOR` (`console-key.ts`) écarte les bulles.

## À savoir

- Svelte 5.62 et SvelteKit 3.7 déclarent dépassés `use:`, `class:`, `{@const}` et `use:enhance` : environ 1 900 avertissements au contrôle des types, et des messages dans la console de dev. Rien n'est cassé.
- Après le merge : `pnpm install`, puis `pnpm exec playwright install chromium webkit` dans chaque worktree qui reprend `main` (une fois par machine suffit pour les navigateurs).
