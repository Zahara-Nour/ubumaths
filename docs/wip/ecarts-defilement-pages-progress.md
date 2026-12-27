---
title: Lot defilement-pages — une page neuve s'ouvre en haut (V423)
date: 2026-12-27
status: PR ouverte
---

# Lot `defilement-pages` (V423)

## Reprendre ici

_Mis à jour le 2026-12-27, avant la PR._

- **État** : codé, relu, tests verts (unitaires et à l'écran), PR ouverte.
- **Prochaine action** : merger quand la CI est verte (`pnpm pr:merger`), puis clore le lot (étape 7 de
  `/prendre-lot`).
- **En attente de David** : rien.
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-defilement-pages`, `fix/ecarts-defilement-pages`.

## Mesures (Chromium, 393 × 852, base locale)

| Essai                                          | Avant le clic | Après le clic | Après « Précédent » |
| ---------------------------------------------- | ------------- | ------------- | ------------------- |
| Exercices → un exercice                        | 4212          | 4212          | 4212                |
| Exercices → un exercice, remonté en haut avant | 4212          | 4212, puis 0  | 0                   |
| Fiches → une fiche                             | 1388          | 1388          | 1388                |
| Shtam, `/shtam` → `/shtam?page=2` (même page)  | 1036          | 2817          | non mesuré          |

`window.scrollY` vaut 0 partout. Cause : le défilement vit dans le `<main id="contenu-principal">`
(`src/routes/+layout.svelte` et `src/routes/(protected)/dashboard/+layout.svelte`), alors que
SvelteKit ne remet en haut, ne mémorise et ne rétablit que la fenêtre. Passage d'une page publique
à une autre : même structure dans le code, pas encore mesuré.

## Phase 0 (validée par David le 2026-12-27, choix A pour le retour)

- **Nominal** : un clic vers une autre page l'ouvre en haut, tableau de bord et reste du site.
- **Retour** : « Précédent » retrouve la page là où on l'avait laissée.
- **Nominal** : page suivante d'une liste (`/shtam?page=2`) : en haut aussi. Aujourd'hui on arrive
  tout en bas de la page 2 du Shtam.
- **Limite** : filtre ou onglet qui change l'adresse sans changer de page : rien ne bouge.
- **Limite** : lien vers une ancre (`#…`) : l'ancre reste visée.
- **Limite** : au retour, si la page est devenue plus courte, on s'arrête à son bas.

## Fait

- `src/lib/utils/defilement-des-pages.ts`, appelé par le layout racine : `afterNavigate` remet le
  cadre en haut, `snapshot` de SvelteKit garde la position de chaque entrée de l'historique.
- Banque d'exercices : la pagination par `fetch` remonte en haut ; `history.replaceState({}, …)`
  effaçait les repères de SvelteKit, « Précédent » n'y ramenait plus (test rouge avec `{}`, vert
  avec `history.state`). Même correction sur `/exercice/[slug]` et `/python`, sans test propre.
- Tests : `defilement-des-pages.test.ts` (15), `e2e/verifs/defilement-pages.spec.ts` (5).
- Ancre vers une autre page (`/shtam?page=2#…`) : essayée à la main dans Chromium, elle y mène.

## Revue (`code-reviewer`, rien de bloquant)

- Corrigé : au retour, une liste chargée après l'affichage perdait la position (« Mes documents » :
  3000 → 1018) ; la position est rendue quand la page a grandi. « Mes documents » remonte en paginant.
- Laissé : modération et signalements, tableaux au milieu d'une page, restent en place.
- Laissé (déjà le cas avant) : « Précédent » après une ancre de la même page reste sur l'ancre
  (écrit dans `coquille-et-caches.md`) ; banque d'exercices en page 2, le lien du menu vers la même
  banque ne remonte pas, SvelteKit ignorant l'adresse réécrite à la main.
