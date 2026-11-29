---
title: Chantier outil-compas-arcs — arcs de cercle (n° 84), puis reports bout à bout (n° 83)
date: 2026-11-29
status: phase 0 de l'outil 84 écrite, en attente de David
---

# Chantier `outil-compas-arcs`

## Reprendre ici

_Mis à jour le 2026-11-29, avant toute PR._

- **État** : lot réservé (542f0780ea) ; phase 0 de l'outil 84 validée (§ 1 bis) ; code en cours.
- **Prochaine action** : tests rouges, puis juge, geste du Compas, correction.
- **En attente de David** : rien.
- **Pièges en cours** : `colorier-region` touche aussi la case « figure » : `merge origin/main` avant la PR.
- **Worktree / branche** : `../ubumaths-wt-outil-compas-arcs` · `feat/outil-compas-arcs`.

## 1. Outil 84 — arcs de cercle : phase 0

**Ce qui existe** : le Compas de la case « figure » trace un cercle entier en deux touches (le centre, puis
un point du cercle ; réponse `cercle(cx;cy;x;y)`). Le langage des figures sait déjà DESSINER un arc
(`arc(A, O, B)` : centre O, de A à B, sens inverse des aiguilles d'une montre), donc le modèle à
reproduire peut être montré. Ce qui manque : tracer un arc à l'écran, et le juger.

**Cas réel** (exercice d'origine des arcs, relevé 6G2 de `idees-6e-cercles`) : un carré de 9 carreaux,
des points nommés sur son bord tous les 3 carreaux ; une forme faite de quarts et de demi-cercles centrés
sur ces points. L'élève la reproduit dans un carré vide. Points du programme : CM1-105, CM2-095 (« figure
composée… de cercles ») ; 6-148 plus tard.

**Proposition**

- Le modèle à gauche (dessiné), le carré vide à droite avec les mêmes points ; l'élève trace les arcs.
- **Geste** : Compas ; il touche le centre, puis le point de départ (l'ouverture), puis il tourne : l'arc
  suit son doigt (ou la souris) comme la mine d'un vrai compas, et il touche le point d'arrivée. Le point
  d'arrivée s'aimante sur le cercle (et aux nœuds du quadrillage).
- **Syntaxe d'auteur** : `verifier: arc(A, O, B)`, une ligne par arc, même écriture que le langage des
  figures (centre au milieu, de A à B dans le sens inverse des aiguilles d'une montre).

**Exemple d'élève** — la forme est « le demi-cercle de centre B de A à C, puis le quart de cercle de
centre D de C à E ».

- Nominal : il trace les deux arcs, dans n'importe quel ordre → **juste**.
- Limite : il trace le premier de C vers A (dans l'autre sens) → **juste**, c'est le même arc.
- Limite : il trace le quart de cercle en deux morceaux qui se suivent → **juste** (question 4).
- Erreur : il oublie le quart de cercle → « Il manque l'arc de C à E. »
- Erreur : bons bouts, mauvais centre (l'arc bombe trop ou pas assez) → « Ton arc de A à C n'a pas le
  bon centre. »
- Erreur : bon cercle, mais il passe de l'autre côté (le grand arc au lieu du petit) → « Ton arc de C à E
  passe du mauvais côté. »
- Erreur : il trace le cercle entier → « Trace seulement l'arc de C à E, pas le cercle entier. »
- Erreur : un arc qui n'est pas dans le modèle → « Ta forme a un arc de trop. »
- Correction : les arcs attendus en vert sur sa figure.

**Questions à David**

1. Le geste « l'arc suit le doigt » te va ? Autre choix : trois touches (centre, départ, arrivée) et l'arc
   pris est toujours le plus court — plus simple, mais un demi-cercle a deux côtés possibles et il faudrait
   un 4ᵉ geste. Reco : l'arc suit le doigt.
2. Dans une question d'arcs, le Compas ne fait que des arcs (un tour complet = le cercle entier) ; ou un
   outil « Arc » à côté du Compas ? Reco : le Compas seul, comme sur le cahier.
3. Un arc de trop = faux (c'est la forme qui est jugée, pas des traits de construction) ? Reco : faux.
4. Un arc tracé en deux morceaux qui se suivent : juste ? Reco : juste (un élève lève parfois le compas).
5. Quadrillage seulement d'abord (le cas réel), papier uni avec points nommés ensuite ? Reco : les deux
   tout de suite, le juge est le même ; seule l'aimantation change.
6. « Ou en écrire le programme » (la ligne de l'outil) : l'élève écrit « arc de centre B de A à C » ;
   je le laisse hors de cet outil (c'est une case texte ou un choix, pas un tracé) ? Reco : hors de l'outil.

### 1 bis. Décisions (2026-11-29)

David : « je te suis » sur les 6 questions : l'arc suit le doigt ; le Compas seul (un tour complet = le
cercle entier) ; un arc de trop = faux ; deux morceaux qui se suivent = juste ; quadrillage et papier uni
tout de suite ; l'écriture du programme hors de l'outil.

## Journal

- 2026-11-29 : phase 0 validée (« je te suis »).
- 2026-11-29 : session ouverte ; phase 0 de l'outil 84 écrite.
