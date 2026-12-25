# Chantier classiques-tspe-continuite — grands classiques de « Continuité » (Tle spé)

## Reprendre ici

_Clos le 2026-12-25._

- **État** : fini. Contenu mergé par #4597, écrit en prod par David le 2026-12-25 : « Grands classiques »
  `1a329c9c-21b4-4abf-8030-1cafaa244d57` et « Pour aller plus loin » `49f8c058-95af-43e8-87a6-c5b2e1a79e17`, en brouillon.
- **Contrôle en prod** : 8 exercices, 4 sections, 2 mentions « grand classique » ; 12 PDF (énoncés, réponses et corrigés,
  français et anglais) depuis la base, sans débord.
- **Reste à David** : relire et publier les deux brouillons.
- **Écart inscrit en route** : V386 (`\lfloor` et `\rfloor` en toutes lettres dans les PDF).

## Décisions

- Contenu : [liste de Tle spé](../../wip/classiques-liste-tspe.md), en entier, sans ajout. Sources et plan :
  `data/fiches/classiques-tspe-continuite/`.
- La démonstration du théorème des valeurs intermédiaires et l'équation f(x + y) = f(x) + f(y) sont des approfondissements du programme
  (TSPE-435, TSPE-436) : note et aucun point, comme « Les suites adjacentes » du chapitre précédent.
- Table bancale : modèle par la hauteur du sol sous les quatre pieds, où tout se démontre, au lieu des deux fonctions admises
  de la version habituelle.
- Validé par David le 2026-12-25, sans correction : l'approximation admise de la table bancale, le théorème des valeurs
  intermédiaires appliqué avec des limites à l'infini (polynômes de degré impair), les versions guidées à 6 questions.

## Relevé en base (prod, 2026-12-25)

- Aucun des huit titres n'existe. À marquer : `95703ab7` et `f0b8d4c6`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (3 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4597)
- [x] `--publier` par David, contrôle en base et PDF

## Rendu PDF

- `\lfloor` et `\rfloor` s'impriment en toutes lettres (V386) : contourné par les caractères ⌊ et ⌋.
- Déclarer une lettre dans `generic.txt` annule la liste par défaut : `P03: D,f,g`, sinon `g'(0)` ne se lit plus.
