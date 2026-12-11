# Chantier `simulateur-moyennes` : page `/moyennes` pour les élèves

## Reprendre ici

_Mis à jour le 2026-12-11, après #3853. Chantier **clos**, journal archivé._

- **État** : la page `/moyennes` est mergée (#3853). Doc durable : `docs/systeme/simulateur-moyennes.md`.
- **Prochaine action** : aucune. La page sera en ligne au prochain `pnpm deploy:prod`, lancé sur demande de David.
- **En attente de David** : la mise en prod, quand il le voudra.
- **Pièges** : `main p, main li` impose 1rem en `!important`. Le `Slider` de bits-ui réécrit sa valeur liée quand `max` change, et sa poignée n'a pas de nom accessible.
- **Worktree / branche** : retirés.

## Phase 0 (validée par David le 2026-12-11)

Demande : une page pour les élèves qui simule des moyennes. Les notes peuvent être ramenées sur 20 ou comptées au total des points, avec ou sans coefficients. La page explore plusieurs scénarios, montre l'influence d'une nouvelle note et donne la note qu'il faut pour gagner +0,5, +1…

Comportements validés :

1. Saisie note / barème / coefficient, avec ajout et retrait de lignes, et la virgule française.
2. Trois méthodes côte à côte, chacune avec son calcul en nombres (exemple de départ : 4/10 et 30/40, qui donnent 11,5 en A et 13,6 en C).
3. Une prochaine note (barème, coefficient, curseur) : la nouvelle moyenne de chaque méthode et son écart. La question inverse « Je veux X de moyenne ».
4. (3 bis) « Je veux gagner + … » (+0,5, +1, +2, autre) : la note qu'il faut, et « Au mieux : +… avec le barème ». La page affiche « impossible en un seul devoir », « déjà acquis » ou « — » sans note.
5. Des scénarios avec une phrase « À regarder ».
6. Cas limites : aucune note, note plus grande que le barème, barème ≤ 0, texte, coefficient 0. Arrondi au centième à l'affichage seulement.

Choix tranchés par David (recommandations acceptées en bloc) :

1. Page publique `/moyennes`, sans compte, avec un lien depuis `/eleves`.
2. Notes gardées **sur l'appareil seulement** (`localStorage`), bouton « Effacer mes notes ».
3. Graphique « moyenne selon la nouvelle note », petit, sous les cartes.
4. Coefficients **intégrés à la méthode C**, sans 4ᵉ carte.

## Journal

- 2026-12-11 : tests d'abord (calculs, textes, scénarios : 48 tests) puis implémentation, et rendu testé dans le navigateur (7 tests). Vu à l'écran : la droite B se confondait avec A, elle est passée en pointillés ; la moyenne s'affichait en petit (règle globale des `<p>`), elle est passée dans un `<div>`. Doc système : `docs/systeme/simulateur-moyennes.md`.
- 2026-12-11 : revue `code-reviewer`, 8 findings corrigés :
  1. le curseur bits-ui oubliait la note en retapant le barème, remplacé par `<input type="range">` ;
  2. les cases sont bornées à 20 caractères, sinon l'état gardé était rejeté en entier ;
  3. jamais de « -0 » affiché ;
  4. la note annoncée est plafonnée au barème ;
  5. « Effacer » remet aussi la prochaine note à zéro et ne garde rien ;
  6. la bulle du scénario disparaît dès qu'on modifie une note ;
  7. l'erreur de la prochaine note est reliée à ses champs, et il n'y a plus d'`aria-live` sur le curseur ;
  8. le message est juste pour des coefficients tous nuls.
