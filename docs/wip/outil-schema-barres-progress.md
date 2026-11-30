---
title: Lot d'outils schema-barres (outils 33, puis 32)
date: 2026-11-30
status: phase 0 de l'outil 33 posée, en attente de David
---

# Lot `schema-barres` — outils 33, puis 32

## Reprendre ici

_Mis à jour le 2026-11-30, à l'ouverture._

- **État** : lot réservé (5f22d5fe4e) ; outil 33 vérifié manquant (`= texte` couvre toute la barre, `schema-barres-parser.ts`) ; phase 0 du 33 ci-dessous.
- **Prochaine action** : réponse de David à la phase 0 du 33, puis tests rouges (parseur, scène, Typst).
- **En attente de David** : questions 1 à 4 du § 1.
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-outil-schema-barres` · `feat/outil-schema-barres`.

## 1. Outil 33 : accolade sur une partie de barre — phase 0

Cas réel : modèle 3 v2 du lot 13 (6-142), « Léa a 3 fois plus de billes que Tom, soit 48 de plus ». Aujourd'hui
l'écart 48 reste dans l'énoncé : `= 48` mettrait l'accolade sous toute la barre de Léa.

**Syntaxe proposée** : des crochets autour des segments couverts, `= texte` en fin de ligne comme aujourd'hui.

````text
```schema-barres
Tom : ?
Léa : ? ; [? ; ?] = 48
```
````

- **Nominal** : l'accolade est dessinée sous les seuls segments entre crochets (ici les 2 derniers), le texte
  « 48 » centré dessous. Sans crochets, rien ne change (`= 9 €` sous toute la barre).
- **Partie manquante** dans les crochets : `Bronze : ? (2,5) ; [-80 (1,5)] = 80` met l'accolade sous les
  pointillés (« 80 de moins »).
- **Limite** : crochets au début (`[? ; ?] ; ? = 30`) ou autour d'un seul segment (`? ; [?] ; ? = 16`) :
  accolade sous ces segments-là. Écran et PDF pareils.
- **Erreurs** (« Ligne N : … », pour le prof seul) : `[` sans `]` ; deux paires de crochets sur une ligne ;
  crochets sans `= texte` ; crochets vides ; `=` écrit dans les crochets.

**Questions** :

1. Syntaxe des crochets `[? ; ?] = 48` ? (recommandé : se lit comme « ces parts-là valent 48 »)
2. Une seule accolade par barre (entière **ou** partielle) ? (recommandé : deux accolades sous une barre se
   chevauchent)
3. Accolade toujours **sous** la barre, comme aujourd'hui ? (recommandé)
4. Le modèle 3 v2 qui s'en servirait n'est pas dans le lot (règle 5) : le noter pour les sessions « questions » ?
