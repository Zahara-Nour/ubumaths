# Publier les ressources d'un chapitre par section

## Reprendre ici

_Mis à jour le 2026-12-29, avant la PR._

- **État** : phase 0 validée par David le 2026-12-29 ; code, doc, revue et audit faits, une seule PR.
- **Prochaine action** : merger la PR si la CI est verte, puis archiver ce journal ; visible en prod au prochain `deploy:prod` de David.
- **En attente de David** : rien.
- **Pièges** : publier une fiche la distribue, publier un exercice l'ouvre : passer par `setContentPublication`.
- **Worktree / branche** : `../ubumaths-wt-publier-par-section`, `feat/publier-par-section`.

## Comportements validés (David, 2026-12-29)

- « Tout publier (n) » en tête de chaque section, de « Non classé », du bloc « Je vérifie que j'ai
  compris », et de chaque groupe affiché de ce bloc (une notion, « Bilan »…). n = éléments préparés.
- Une confirmation dit ce qui part ; fiches distribuées et exercices ouverts à la classe, comme à l'unité.
- Déjà publié : date gardée. Masqué : jamais publié. Rien à publier, section masquée, modèle : pas de bouton.
- Pas de « Tout retirer » : « Masquer la section » dépublie déjà.
- Un élément refusé n'arrête pas les autres ; le message le nomme et dit pourquoi.
- Ni migration, ni accès nouveau.
