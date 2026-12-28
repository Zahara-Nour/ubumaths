# Chantier `nuit-dependances`

## Reprendre ici

_Mis à jour le 2026-12-28._

- **État** : chantier clos. Bilan de la nuit du 28 lu, les deux correctifs de #4702 tiennent (§ « Nuit du 28 »). Le durable est dans `docs/pratiques/tache-de-nuit.md`.
- **En attente de David** : rien.
- **Worktree** : retiré.

## But

David, 2026-12-26 : des PR de dépendances restaient ouvertes sans que rien ne le dise. Trois corrections validées :

1. fausse alerte de montée majeure (`semver` 5 → 7, #4376), qui privait la PR des failles de l'auto-merge et bloquait les lundis suivants ;
2. chaque nuit, relance des PR de Dependabot rouges, en conflit, ou vertes sur une CI de plus de 7 jours ;
3. bilan : PR de mise à jour ouvertes depuis plus de 7 jours.

Les montées majeures restent à relire par David.

## Nuit du 27

1. **Relance dite faite, jamais lue.** Le bilan écrit « relancées : #4685 », mais Dependabot n'a ni réagi (il met un 👍 sur chaque relance lue) ni remis la branche sur `main`, plus de sept heures après. Une relance seule peut donc se perdre aussi : la pause de 15 s ne suffit pas. Cause de la perte inconnue. Corrigé : attendre le 👍 environ une minute, renvoyer une fois, sinon l'écrire au bilan (« relance pas lue »).
2. **Vérifications à l'écran pas jouées.** #4670 a monté Playwright en 1.66.1 sans que son Firefox (1589) soit installé sur le Mac mini ; le bilan ne disait que « Command failed with exit code 1 ». Firefox installé le 27 au matin (`PLAYWRIGHT_SKIP_BROWSER_GC=1`, pour garder les navigateurs des worktrees en 1.64 et 1.65), la suite se charge (7 130 tests listés, pas joués). Corrigé : la nuit installe elle-même les navigateurs qui manquent avant la suite, et le bilan montre la vraie cause d'un échec.

## Nuit du 28

1. **Relance lue** : 👍 de Dependabot sur la relance de #4685 (04:11 UTC). Trois minutes après, il l'a fermée et remplacée par #4747 (`prettier`, `prettier-plugin-svelte` et `vite`), rouge au lint seulement : reformatage à faire (`futurs-chantiers.md`).
2. **Vérifications à l'écran jouées** : 6 517 verts, 26 rouges, 9 instables, 648 sautés. Les 21 rouges nouveaux relèvent du tri du matin (`trier-nuit`), pas de ce chantier.
