# Chantier classiques-1spe-trigonometrie — grands classiques de la trigonométrie (1re spé)

## Reprendre ici

_Clos le 2026-12-25._

- **État** : terminé. PR #4579 mergée et fiches écrites en prod le 2026-12-25, en brouillon : « Fonctions trigonométriques ·
  Grands classiques » `0e6c5db7` (4 exercices, 2 sections) et « Fonctions trigonométriques · Pour aller plus loin »
  `354947db` (3 exercices, 2 sections). Base contrôlée, PDF refaits depuis la base (débords : 0).
- **En attente de David** : relecture et publication des brouillons.
- **Tranché** (2026-12-25) : la question d'Al-Biruni (Ératosthène) reste.
- **Phrase sur l'école du Kerala** (« Approcher le sinus par un polynôme ») : précisée après la création en prod, dans les
  sources (#4586), puis en base par la migration `20261225102441_exercices_phrase_kerala.sql`. Vérifiée :
  [MacTutor](https://mathshistory.st-andrews.ac.uk/Biographies/Madhava/),
  [Wikipédia](https://en.wikipedia.org/wiki/Madhava_series) ; aucun texte conservé de Madhava ne contient ces sommes,
  d'où « attribuées à ».
- **Pièges** : le produit scalaire vient APRÈS ce chapitre ; formules d'addition = maths expertes (points TEXP), section « Au-delà ».
- **Défaut connu** : V380 (lot `typst-formules-3`), chapeau d'angle décalé dans le PDF des corrigés ; notation gardée.

## Relevé en base (prod, 2026-12-25)

- Aucun des sept titres n'existe. À marquer : « Approcher π comme Archimède », « Du méridien au mètre ».
- Notion unique des fiches : « Fonctions trigonométriques ».

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (4 exercices, 4 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (3 exercices, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [x] PR #4579
- [x] `--publier` par David, contrôle en base et PDF
