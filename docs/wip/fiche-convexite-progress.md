# Fiche « Fonction, dérivée, dérivée seconde : qui dit quoi ? » (T_SPE) — journal

## Reprendre ici

- **État** : fiche **publiée en brouillon** par David le 2026-12-16 : `1ee7fc4e-f55f-4f98-af98-94a8bb4f7e38`
  (8 sections, 13 exercices rangés, notion Convexité, titre libre). Vérifiée en base (MCP lecture) et
  PDF régénérés depuis la base : FR/EN, 6 + 8 p., 0 débord. Doc § 1 à jour. PR du script + sources.
- **Prochaine action** : merger la PR (CI verte) ; puis chantier clos → archiver ce journal.
- **En attente de David** : passer la fiche de brouillon à publiée (éditeur) quand il l'aura relue.
- **Pièges** : voir § 1 de `docs/pratiques/fiches-exercices.md` (primes dans les titres, `nom=`,
  tableaux `variation`) ; corrigé compilé avec `compile-prod.mjs --polices-corrige`.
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
