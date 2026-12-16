# Fiche « Fonction, dérivée, dérivée seconde : qui dit quoi ? » (T_SPE) — journal

## Reprendre ici

- **État** : 13 exercices rédigés (FR/EN, énoncés + corrigés), 111 assertions sympy OK,
  `check:ubumark` 0 problème, `fiche:verifier` 0 débord, pages relues par la session. Script
  `scripts/create-f-fprime-fseconde-tspe.ts` : **simulation OK** (1 fiche, 8 sections, 13 ex.).
- **Prochaine action** : `pnpm tsx scripts/create-f-fprime-fseconde-tspe.ts --publier` (accord de
  David), puis § 2.6 (`regen-depuis-base.ts`, compilation, débords), puis PR (script + sources) et
  § 1 de `docs/pratiques/fiches-exercices.md`.
- **En attente de David** : accord pour `--publier`.
- **Pièges** : titre LIBRE (`custom_title` vrai) ; primes Unicode interdits dans les titres de
  section (petites capitales → « F´ ») ; `nom=` d'une courbe peut tomber sur le tracé ; tableau de
  signes : un intervalle par case du domaine commun (sinon trait vertical trompeur) → tableaux
  séparés ; commit de `data/` : lint-staged affiche FAILED (prettier sur fichiers ignorés) mais le
  commit passe, contenu inchangé.
- **Worktree** : `../ubumaths-wt-fiche-convexite`, branche `feat/fiche-f-fprime-fseconde-tspe`.

## Décisions

- 2026-12-16 — David : niveau T_SPE ; une seule fiche (pas technique + applications) ; topic
  « Convexité » ; plan validé tel quel.
- Inventaire prod (lecture seule) : aucune fiche ni exercice T_SPE sur f/f′/f″ ; topic « Fonctions »
  de T_SPE = primitives et intégrales seulement.

## Sources

`data/fiches/f-fprime-fseconde-tspe/` : `CONVENTIONS.md`, `PLAN-EXERCICES.md`, `fiche/`.

## Rédaction (2026-12-16)

Écarts de l'agent au plan, acceptés : E03 fenêtre x ∈ [−4 ; 1.5] (noms superposés) ; E03 q2 sans C₂
(minimum invisible) ; E07 fonctions g et h (pas f₁, f₂) ; E09 f(2) = 2 et f(6) = 0 (aucun polynôme
simple avec les valeurs du plan), f(x) = x²(6 − x)/8 ; E13 q3 b) ajoutée (tangente par (6 ; 0) →
N′(10) = 125) ; erreur du plan corrigée (N′ = 500e^(…)/(1+e^(…))²) ; E04/E10 petits repères séparés,
`associer` hors liste. Retouches de la session : titres sans primes, noms de courbes retirés (E06,
E07, corrigé E13), tableaux de E09 séparés.
