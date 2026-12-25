# Chantier classiques-tspe-continuite — grands classiques de « Continuité » (Tle spé)

## Reprendre ici

_2026-12-25._

- **État** : conventions, plan et rangement écrits ; rédaction en cours (un agent par fiche).
- **Prochaine action** : relire les écarts au plan, `pnpm fiche:verifier` sur les deux fiches, relire les pages.
- **En attente de David** : rien.
- **Pièges** : `\varepsilon` et `\varphi` font échouer tout le PDF ; `scripts/fiches/.venv` n'a pas sympy.
- **Worktree** : `../ubumaths-wt-classiques-tspe-continuite`, branche `feat/classiques-tspe-continuite`.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout. Sources et plan :
  `data/fiches/classiques-tspe-continuite/`.
- La démonstration du théorème des valeurs intermédiaires et l'équation f(x + y) = f(x) + f(y) sont des approfondissements du programme
  (TSPE-435, TSPE-436) : note et aucun point, comme « Les suites adjacentes » du chapitre précédent.
- Table bancale : modèle par la hauteur du sol sous les quatre pieds, où tout se démontre, au lieu des deux fonctions admises
  de la version habituelle.

## Relevé en base (prod, 2026-12-25)

- Aucun des huit titres n'existe. À marquer : `95703ab7` et `f0b8d4c6`.

## Découpage

- [x] Conventions, plan, rangement
- [ ] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [ ] Rédaction « Pour aller plus loin » (3 exercices, 2 variantes autonomes), pages relues
- [ ] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
