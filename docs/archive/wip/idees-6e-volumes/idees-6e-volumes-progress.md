# Chantier `idees-6e-volumes` — idées reprises d'ailleurs, 6e, Volumes (6M3)

## Reprendre ici

_Mis à jour le 2026-11-29, chantier clos._

- **État** : clos. Rubrique « publiée » ; les 3 variations sont en prod, validées par David (« je valide », 2026-11-29). · **Prochaine action** : aucune. · **En attente de David** : rien. · **Worktree / branche** : aucun.

## Historique

- 2026-11-29 : David valide la relecture (« je valide », aucun verdict « À revoir » en base). Rubrique passée à « publiée », journal versé dans `docs/archive/wip/idees-6e-volumes/`.

- 2026-11-29 : #3347 mergée (CI verte) ; `db:migrate` (seule migration en attente, 4 conditions réunies, `security-auditor` sans finding bloquant) ; prod relue : 5db370fc, 0464c3f6, 650dcfc6 à 4 variations. Réservations des 3 modèles levées.

- 2026-11-29 : phase 0 validée par David (« oui » aux 3 fiches). Modèles réservés (691d5ec731), exportés de prod
  dans `scripts/questions/idees-6e-volumes-publies/`, variations ajoutées par
  `docs/wip/questions/idees-6e-volumes-publies.py` : 5db370fc +1 (texte à trous, 2 phrases), 0464c3f6 +1
  (assemblage face à un pavé 2 × l × h, à 2 cubes près, « le plus petit »), 650dcfc6 +1 (pavé 4–6 × 3–5 × 3–5,
  3 erreurs prévues : cubes visibles, l + p + h, un étage). Specs vertes (13 + 15 + 14, 300 tirages par
  variation), `create-questions` en simulation vert, migration `20261129074849_…_contenu.sql` + fixture,
  test d'intégration vert. Copies « — essai » en base locale vues dans l'aperçu (iPhone, Chromium : WebKit
  ne démarrait pas, machine chargée), puis supprimées.

- 2026-11-29 : réservation (commit direct sur `main`), relevé des 3 exercices, phase 0.

## Phase 0 — fiches (validées le 2026-11-29)

1. **6M3A → `5db370fc` v4** (6-153) : texte à trous « 1 cm³ est [le volume] d'un [cube] de [1 cm] d'arête. », intrus tirés parmi l'aire, le périmètre, carré, pavé, 1 cm², 1 mm. Erreurs prévues : aire, carré, 1 cm².
2. **6M3B → `0464c3f6` v4** (6-154) : assemblage irrégulier (2 × 3, hauteurs ≤ 3) face à un pavé droit l × p × h de volume proche ; « lequel a le plus **petit** volume ? » (A, B, le même). Erreurs prévues : le plus haut, le plus large.
3. **6M3C → `650dcfc6` v4** (6-155) : grand pavé l 4–6, p 3–5, h 3–5 (36 à 150 cubes), réponse en cm³ ; coup de pouce : un étage, puis le nombre d'étages. Erreurs prévues : cubes visibles seulement, l + p + h, l × p (un étage).

Question d'accès de la migration : personne ne gagne d'accès (variations ajoutées à des modèles publiés).
