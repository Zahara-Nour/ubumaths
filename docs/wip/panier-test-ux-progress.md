# Chantier `panier-test-ux` — « Ma série » et passage d'une série

## Reprendre ici

_Mis à jour le 2026-12-09, revue de la PR A corrigée, PR en cours d'ouverture._

- **État** : PR A (panier) codée, revue corrigée (totaux sans les lignes à 0 dans l'aperçu et la barre du catalogue ; infobulle d'`IconActionButton` ouverte au focus clavier, un seul arrêt de tabulation), tests verts, rendu vu dans Chrome. PR A ouverte, `pnpm pr:merger` en cours.
- **Prochaine action** : PR A mergée → PR B.
- **Ensuite, PR B** : worktree `../ubumaths-wt-panier-test-ux-serie` (branche `feat/panier-test-ux-serie`, vide, depuis main). Repérage fait : page `src/routes/(public)/automaths/test/+page.svelte` ; niveau 2 = calque `position:fixed; inset:0; z-50` comme `.atelier.plein-ecran` (`AtelierContainer.svelte`, l. ~1534) ; « En classe » a déjà son plein écran (`deck.toggleFullscreen`, `ClassroomSeries.svelte` l. 197-200), à ne pas casser ; lenteur = `questionTemplatesCache` lit `/api/questions/templates/all` → lecture par identifiants à créer ; message « Remplissez les blancs » et ☰ = `FillBlanksInput.svelte` (l. ~2021 et `::part(menu-toggle)`) ; cadre = `alignedComparisonMarkdown` de `src/lib/questions/expected-result-markdown.ts`, comparer sur `/dev/cadres`.
- **En attente de David** : rien.
- **Pièges en cours** : le plein écran du navigateur exige un clic (pas d'entrée automatique sur un lien ouvert directement ; iPhone : niveau 2 seul) ; `pnpm pr:merger` retire le worktree de la PR A, d'où le second worktree pour la PR B ; serveur de dev du worktree sur le port 5177 (5176 pris par une autre session ; arrêté), lancé par `env -u PUBLIC_SUPABASE_URL …` ; données de test : modèle local `e32c95b0-6da2-42bd-8628-5aced23320c2` (« Équation linéaire du premier degré »).
- **Worktree / branche** : `../ubumaths-wt-panier-test-ux`, `feat/panier-test-ux` (PR A) · `../ubumaths-wt-panier-test-ux-serie`, `feat/panier-test-ux-serie` (PR B).

## Décisions de phase 0 (David, 2026-12-09)

1. Panier : la carte « Actions disponibles » devient une barre sous le titre, icônes seules + infobulles ; Partager ouvre une fenêtre ; Vider rejoint la barre ; Commencer seul en couleur d'accent. **Export PDF gardé** (encore une alerte « à venir »).
2. Répétitions à 0 : la ligne reste, atténuée, « 0 question : ignorée » ; seule la corbeille la retire ; les lignes à 0 n'entrent ni dans le test, ni dans le lien, ni dans l'enregistrement ; toutes à 0 → actions indisponibles.
3. Plein écran : niveau 2 (sans en-tête ni menu, comme l'Atelier) automatique, niveau 1 (navigateur) au clic qui lance ; **toutes les formes** de série.
4. Lenteur : la page de test lit tous les modèles publiés (15,6 Mo, 3 Mo compressés, 2,4 à 4,6 s avant le premier octet, mesuré en prod le 2026-12-09) → ne lire que ceux de la série.
5. Champ de réponse : ☰ retiré et « Remplissez les blancs » supprimé **partout** ; centré **dans les séries seulement**.
6. Cadre de la correction : contournement `\htmlStyle` déjà en place (commit `7d31315`, PR MathLive arnog/mathlive#3108 toujours ouverte) ; défaut restant dans le bloc `aligned` (réponse fausse + solution).

## Journal

- 2026-12-09 — PR A : `questionCart` accepte 0 (`activeItems`), `CartQuestionCard` atténuée à 0, `IconActionButton`, barre d'actions et fenêtre de partage. Tests : store (rouges sans le correctif), page, carte. Rendu vu (Playwright, ordi) : barre, infobulle, ligne à 0, fenêtre de partage.
- 2026-12-09 — Revue Sonnet de la PR A : 3 points (totaux du catalogue avec lignes à 0, infobulle au clavier, « Ajouter » d'un lien qui remet une ligne à 0 en jeu). Arrêt pour `/clear` avant les corrections.

### 2026-12-09 — revue de la PR A corrigée

- `MySeriesPreview` et `MySeriesDock` comptent sur `activeItems` : « 1 question · environ 1 min · 1 à 0 », ligne à 0 listée en « ×0 », estompée ; la barre du téléphone reste tant qu'il y a des lignes.
- `IconActionButton` : les propriétés du déclencheur passent de l'enveloppe au bouton (l'enveloppe était un second arrêt de tabulation et le focus du bouton n'ouvrait rien) ; le bouton indisponible garde le survol (`aria-disabled:pointer-events-auto`). Test rouge sur l'ancienne version, vert après.
