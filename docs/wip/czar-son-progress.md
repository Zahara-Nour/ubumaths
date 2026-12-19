# Chantier `czar-son` — ambiance sonore et effets de la Bataille contre le Czar

## Reprendre ici

- **État** : phase 0 validée ; sons à choisir sur Freesound (CC0), code à écrire.
- **Prochaine action** : chef d'orchestre pur `src/lib/czar/czar-sounds.ts` + tests, puis lecteur
  `czar-audio.ts`, branchements du tableau, effets à l'écran.
- **En attente de David** : écoute des sons retenus avant le merge (comme pour le Grand Prix).
- **Pièges** : le sablier vide termine la bataille par une **relecture** (`refresh`), pas
  forcément par l'annonce `finished` : les sons de fin doivent suivre les deux chemins.
- **Worktree** : `../ubumaths-wt-czar-son`, branche `feat/czar-son`.

## Phase 0 (validée par David le 2026-12-19)

Demande : « comme pour le grand prix, je voudrais ajouter des effets sonores à la bataille contre
le czar, ou autres effets ». Modèle : chantier `grand-prix-son`
([journal](../archive/grand-prix-son-progress.md)).

Comme au Grand Prix : son au **tableau projeté seulement** (appareils des élèves muets), onglet
caché = silence, « Abandonner » = silence, vrais enregistrements **CC0**, aucune voix
intelligible.

| Moment                                 | Son                                                                              |
| -------------------------------------- | -------------------------------------------------------------------------------- |
| Un bouclier arrive (attente)           | « tchink » métallique, au plus un toutes les 0,4 s                               |
| Compte à rebours 3, 2, 1               | 3 coups de tambour                                                               |
| « En garde ! »                         | cor de guerre                                                                    |
| Pendant la bataille                    | fond : vent de neige + tambours lents en boucle                                  |
| Coup juste « −1 »                      | coup sourd sur une armure, au plus un toutes les 0,3 s                           |
| Coup « étoile »                        | tintement plus clair                                                             |
| Passage sous 25 % (furieux)            | tonnerre + grognement du Czar (une fois) ; fond plus fort, tambours plus rapides |
| « Dernière poignée » de PV             | roulement de tambour (une fois)                                                  |
| 15 dernières secondes du sablier       | tic-tac discret                                                                  |
| Victoire                               | fracas (le Czar tombe), clameur, fanfare                                         |
| Sablier vide / « Arrêter » avec des PV | **ricanement du Czar** (remplace le gong proposé d'abord)                        |

Réponses de David :

- **Un seul réglage « Son »** pour le Grand Prix et la bataille (le choix déjà retenu au Grand
  Prix vaut pour la bataille).
- Tic-tac sur les **15** dernières secondes, discret.
- Fond **vent + tambours lents**.
- Grognement quand il devient furieux : oui. Ricanement à la fin perdue : oui (« un ricanement me
  va très bien » ; la règle « jamais un écran d'échec » porte sur l'affichage, pas sur le son).
- Roulement de tambour pour la dernière poignée : oui.
- Effets à l'écran : **éclairs** au passage furieux (et de temps en temps ensuite), **sablier qui
  pulse** sur les 15 dernières secondes, **chute du Czar** et **flocons dorés** à la victoire ;
  rien de tout ça si l'ordinateur demande moins d'animations.

## Fait

(rien encore)
