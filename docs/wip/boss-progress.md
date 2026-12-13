# Chantier `boss` — toute la classe contre un monstre

## Reprendre ici

_Mis à jour le 2026-12-13 : chantier ouvert, rien de codé._

- **État** : idée retenue par David le 2026-12-13 (chantier `inspiration`, proposition 11). Rien n'est tranché au-delà de l'idée.
- **Prochaine action** : phase 0. Lire l'ADR 0051 et l'ADR 0052 (Grand Prix) et l'archive `docs/archive/course-chevaux-progress.md`, puis poser à David les questions ci-dessous, en mots simples avec un exemple. Ensuite, faire une maquette complète (artefact), comme pour le Grand Prix, et attendre sa validation avant tout code.
- **En attente de David** : réponses aux questions de phase 0 (pas encore posées).
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-boss` · `feat/boss`.

## L'idée (proposée à David le 2026-12-10, retenue le 2026-12-13)

Une grosse créature du Royaume est projetée au tableau avec sa barre de vie. Toute la classe répond sur ses appareils : chaque bonne réponse lui retire des points de vie, chaque erreur lui en rend un peu, et un sablier tourne. Exemple : « Le Grand Palotin a 120 PV, il reste 4 minutes. » La classe gagne ou perd **ensemble**.

Pourquoi : c'est l'inverse émotionnel du Grand Prix. Le jeu est coopératif, personne ne perd seul, et les élèves faibles contribuent sans être exposés. Il pourrait préparer les combats prévus pour les Mathoux.

## À reprendre du Grand Prix (à vérifier dans le code, pas à croire)

- Lancement par le prof en classe, piste projetée, élèves qui rejoignent par code ou QR (ADR 0051).
- Correction côté serveur et course éphémère (ADR 0052) : `src/lib/server/grand-prix/`, `src/lib/grand-prix/`, `src/routes/(protected)/grand-prix/`, migrations `*_grand_prix_*`.
- Jamais un prénom au tableau, aucune gidouille, bilan personnel seulement sur l'appareil de l'élève (ADR 0051, points 6 et 7).
- Retour sur les questions les moins réussies à la fin (idée de David pour le Grand Prix).

## Questions de phase 0 (à poser, rien de tranché)

1. **Forme** : septième forme de série, ou variante du Grand Prix (même lancement, autre écran) ?
2. **Le monstre** : lequel, dans le lore (Compendium) ? Un seul, ou plusieurs selon le niveau ?
3. **Points de vie** : calculés d'après le nombre d'élèves connectés et la durée, pour que la victoire soit possible mais pas acquise ?
4. **Une erreur** : rend-elle des PV au monstre ? Bloque-t-elle l'élève quelques secondes, comme le cavalier qui trébuche ?
5. **Fin** : sablier seul, ou aussi une limite de questions ? Que voit la classe quand elle perd ?
6. **Rythme** : chacun à son rythme (comme le Grand Prix) ou même question pour tous ?
7. **Spectacle au tableau** : coups visibles, attaques du monstre, phases (le monstre enragé sous 25 % de PV) ?
