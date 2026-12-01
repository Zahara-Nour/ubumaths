---
title: Lot d'outils barres-empilees (outil 114)
date: 2026-12-02
status: phase 0 posée, en attente de David
---

# Lot `barres-empilees` : outil 114

## Reprendre ici

_Mis à jour le 2026-12-02, avant toute PR._

- **État** : phase 0 de l'outil 114 posée à David (ci-dessous), rien de codé.
- **Prochaine action** : lire la réponse de David, l'écrire ici, puis tests rouges.
- **En attente de David** : les 5 questions de la phase 0.
- **Pièges en cours** : `courbe-axes` (lot en cours) touchera peut-être aussi ` ```barres ` (second axe) :
  `merge origin/main` avant la PR.
- **Worktree / branche** : `../ubumaths-wt-outil-barres-empilees` · `feat/outil-barres-empilees`.

## Outil 114 : diagramme en barres empilées

Source : `outils-manquants.md` § 1, ligne 114 ; relevé `automatismes-lycee-statistiques` S01-10 (1re,
5-110, 5-137) : « quelle année la part des prêts a-t-elle été la plus faible ? », une couche qui ne part
pas de l'axe.

Existant : ` ```barres ` porte une valeur par barre (`Football = 12`), ou deux séries côte à côte
lues sur des données brutes (`données Garçons: …`, Q115) ; `couleur:`, `valeurs:`, `axe:`, `placer:`.

### Phase 0 (posée le 2026-12-02)

Syntaxe proposée, calquée sur ` ```tableau-croise ` :

````text
```barres
titre: Dépenses de la famille (en €)
couches: Loyer ; Courses ; Loisirs
2021 = 600 ; 300 ; 100
2022 = 620 ; 280 ; 150
2023 = 650 ; 320 ; 80
```
````

- **Nominal** : trois barres (2021, 2022, 2023), chacune faite de trois morceaux posés l'un sur
  l'autre, Loyer en bas, Loisirs en haut ; une légende dit quelle couleur est quelle couche. L'élève
  lit « en 2023, les loisirs vont de 970 à 1050, donc 80 € ».
- **Limite** : une couche à 0 dans une barre (pas de morceau, la légende la garde) ; une seule
  couche (refus : c'est un diagramme ordinaire) ; des pourcentages qui font 100 par barre.
- **Erreur** : une ligne avec 2 nombres pour 3 couches → « 2023 : 3 nombres attendus (Loyer ;
  Courses ; Loisirs), 2 reçus » ; `couches:` avec `placer:`, `axe: à choisir` ou `données:` → refus.

Questions :

1. Syntaxe `couches: A ; B ; C` puis `2021 = 600 ; 300 ; 100` : d'accord ?
2. Couches distinguées par des **couleurs et des hachures** à la fois (lisible sur un PDF en noir et
   blanc), légende sous le dessin ?
3. `valeurs: oui` écrit le nombre dans chaque morceau ; le total en haut de la barre jamais (sinon
   la lecture est donnée) ?
4. Au plus 4 couches ?
5. Barres à construire (`placer:`) en empilé : hors de cet outil ?
