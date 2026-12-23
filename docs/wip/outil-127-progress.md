# Chantier `outil-127` : tri animé (outil n° 127)

Lot `127` d'[outils-lots.md](outils-lots.md). Ligne n° 127 d'[outils-manquants.md](outils-manquants.md).
Né de la relecture de l'article 34 du Shtam, « Le tri des Palotins »
([journal](shtam-relecture-progress.md)) ; barres validées par David le 2026-12-23.

## Reprendre ici

_Mis à jour le 2026-12-23, avant la PR._

- **État** : phase 0 validée ; bloc codé, branché, documenté, posé dans l'article 34, vérifié à
  l'écran (clair, sombre, mouvement réduit) · **Prochaine action** : revue, PR, puis clore le lot
  (outil au § 4 « Livré », ligne `fait`, journal archivé) · **En attente de David** : rien ·
  **Pièges** : article 34 daté du 2027-01-14, introuvable avant (404) : pour le voir, avancer sa
  date en local sans la commiter · **Worktree / branche** : `ubumaths-wt-outil-127`,
  `feat/outil-127`.

## Phase 0 (envoyée le 2026-12-23)

Besoin : voir un tri à bulles se dérouler, barre par barre. Syntaxe d'auteur proposée :

````text
```tri
valeurs: 5 ; 2 ; 4 ; 1 ; 3
méthode: bulles
légende: Chaque barre est un Palotin.
```
````

- **Cas normal** : cinq barres, hauteur proportionnelle au nombre écrit dessus. La paire comparée
  change de couleur ; si la barre de gauche est plus grande, les deux glissent et changent de
  place. À la fin d'un passage, la barre arrivée à sa place définitive prend la couleur « rangée ».
  Pour 5 ; 2 ; 4 ; 1 ; 3 : 10 comparaisons, 7 échanges.
- **Boutons** : Lecture / Pause, Pas suivant (une comparaison, et son échange s'il y en a un),
  Recommencer. Rien ne démarre tout seul. Compteurs de comparaisons et d'échanges toujours visibles.
- **Règle du tri** : chaque passage s'arrête avant les barres déjà rangées ; un passage sans aucun
  échange termine le tri. Liste déjà triée de 5 barres : 4 comparaisons, 0 échange.
- **Limites** : de 2 à 12 barres, nombres entiers de 1 à 100. Deux nombres égaux ne s'échangent pas.
- **Mouvement réduit** : les barres changent de place sans glisser ; mêmes boutons.
- **Lecteur d'écran** : chaque pas fait à la main est dit (« 5 et 2 : échange »), et le bilan final.
- **PDF** : les barres dans l'ordre de départ, sans bouton ni compteur.
- **Erreurs d'auteur** (message au prof, cadre neutre pour l'élève) : une seule valeur, plus de 12,
  nombre non entier ou hors de 1 à 100, méthode inconnue.
- **Méthode** : `bulles` seule, et par défaut ; les autres tris viendront sous la même clé.
- **Découpage** : une PR, bloc (écran, PDF, fiche du catalogue, doc) et bloc posé dans l'article 34.

Question à David :

- **Où le tri s'anime** : partout où le bloc est écrit, énoncé compris (reco : l'article n'est pas
  une correction, et l'auteur choisit où il met le bloc), ou, dans une question, seulement au
  corrigé comme les engrenages ?

Réponse : **partout, énoncé compris** (David, 2026-12-23) ; phase 0 validée.
