---
title: Lot d'outils perspective-tracer (outil n° 102)
date: 2026-11-29
status: phase 0 écrite, en attente de David
---

# Lot `perspective-tracer`

## Reprendre ici

_Mis à jour le 2026-11-29, avant la première PR._

- **État** : phase 0 de l'outil 102 écrite ci-dessous, rien codé.
- **Prochaine action** : réponse de David aux questions Q1 à Q4, puis tests rouges.
- **En attente de David** : Q1 (où vit le geste), Q2 (bouton tirets), Q3 (traits en trop), Q4 (noms).
- **Pièges en cours** : la figure à compléter est aussi touchée par `triangle-losange` et `figure-composee-plus` (en cours) : `merge origin/main` avant la PR.
- **Worktree / branche** : `../ubumaths-wt-outil-perspective-tracer` · `feat/outil-perspective-tracer`.

## Outil 102 — tracer les arêtes qui manquent d'une perspective cavalière

Point du programme : 5-048. Source de l'idée : leur 6G41 (copie locale
`extern/banque-exercices/src/exercices/6e/6G41.ts`) : la face de devant ABCD et une fuyante [AE]
sont dessinées sur quadrillage, l'élève complète le cube ou le pavé, arêtes cachées en pointillés.
La fuyante part dans une direction quelconque (haut-droite, haut-gauche, bas-droite, bas-gauche),
son bout tombe sur un nœud.

Ce qui existe : ` ```solide ` dessine un solide déjà fini (rien à tracer, fuyantes à 45° réduites
de moitié : elles ne tombent pas sur les nœuds) ; la figure à compléter sur quadrillage (`grille:`)
a l'outil segment de nœud en nœud (« terminer un carré »), sans trait en tirets.

### Phase 0 (proposée le 2026-11-29)

**Proposition** : une vérification de plus dans la figure à compléter,
`verifier: pave A ; B ; C ; D ; E` (le cube est un pavé dont la face de devant est un carré).

````
```figure-a-completer
fenetre: 0 ; 14 ; 0 ; 10
grille: 1
verifier: pave A ; B ; C ; D ; E
---
A = point(3, 2)
B = point(8, 2)
C = point(8, 7)
D = point(3, 7)
E = point(5, 4)
polygone(A, B, C, D)
segment(A, E)
````

````

L'élève reçoit l'outil segment (de nœud en nœud) et un interrupteur « trait plein / tirets ».

- **Nominal** : fuyante [AE] vers le haut à droite. L'élève trace [BF], [CG], [DH] parallèles à
  [AE], puis [EF], [FG], [GH], [HE]. E est derrière la face de devant : [AE], [EF], [EH] sont
  cachées. Le bloc dessine lui-même la fuyante donnée [AE] en tirets. L'élève trace [EF] et [EH]
  en tirets, le reste en trait plein → juste.
- **Limite** : une arête tracée en deux morceaux (deux segments bout à bout) compte comme une seule,
  comme pour le carré. Fuyante vers le bas à gauche : le sommet caché change (c'est G, derrière C,
  qui est caché : [CG], [FG], [GH] en tirets), le bloc le calcule.
- **Erreurs**, une phrase chacune, puis la figure juste en vert :
  - arête oubliée : « Il manque une arête : celle qui part de C. » ;
  - arête cachée en trait plein : « [EF] est cachée par la face de devant : trace-la en tirets. » ;
  - arête visible en tirets : « [FG] se voit : trace-la en trait plein. » ;
  - fuyante pas parallèle ou pas de la même longueur que [AE] : « [CG] doit être parallèle à [AE]
    et de la même longueur. ».
- **Refus à l'écriture** (pour le prof) : ABCD n'est pas un rectangle aux bords du quadrillage,
  E n'est pas sur un nœud, [AE] horizontale ou verticale, le pavé sort de la fenêtre, sans `grille:`.

### Questions à David

- **Q1 — où vit le geste ?** (a, recommandé) dans la figure à compléter : quadrillage, segment de
  nœud en nœud, messages et correction déjà là ; elle est aussi touchée par deux lots en cours
  (`merge` avant la PR). (b) dans ` ```solide ` : il faudrait d'abord lui apprendre le quadrillage
  et des fuyantes qui tombent sur les nœuds.
- **Q2 — tirets** : un interrupteur « trait plein / tirets » sur l'outil segment (recommandé), ou
  toucher un trait déjà tracé pour le passer en tirets ?
- **Q3 — traits en trop** (une diagonale de face, une arête repassée) : un trait qui n'est pas une
  arête est faux (« Ce trait n'est pas une arête du pavé. ») ; une arête donnée repassée ne compte
  pas. D'accord ?
- **Q4 — noms** : sommets nommés comme dans l'exemple (les messages disent [EF]), et sans noms
  (`visible=faux`) les messages disent « l'arête qui part du coin en haut à droite ». Les deux ?
````
