---
title: Chantier outil-compas-arcs — arcs de cercle (n° 84), puis reports bout à bout (n° 83)
date: 2026-11-29
status: phase 0 de l'outil 84 écrite, en attente de David
---

# Chantier `outil-compas-arcs`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3353._

- **État** : outil 84 (arcs de cercle) livré, #3353 mergée (CI verte) ; corrections de la revue comprises
  (reprise d'un arc levé, rotation au clavier, drapeaux du chemin testés).
- **Prochaine action** : outil 83 (reports bout à bout au compas) sur une branche NEUVE
  `feat/outil-compas-arcs-83` depuis `origin/main` (David, 2026-11-29), même worktree ; vérifier qu'il
  manque, puis phase 0 (question de fond : longueur totale seule, ou aussi reports qui se suivent ?).
- **En attente de David** : rien.
- **Pièges en cours** : `colorier-region` touche aussi la case « figure » : `merge origin/main` avant chaque
  PR ; la branche `feat/outil-compas-arcs` est mergée : pour le 83, `merge origin/main` d'abord (ou nouvelle
  branche) ; capture d'écran du navigateur de test cassée (`page.screenshot`) : exporter le DOM par
  `console.warn` en morceaux de 6 000 caractères, puis Playwright sur le fichier.
- **Worktree / branche** : `../ubumaths-wt-outil-compas-arcs` · `feat/outil-compas-arcs`.
- **À la clôture du lot** : `demi-droite` déjà débloqué (958f882c8f, accord de David) ; rien à y refaire.
- **Worktree / branche** : `../ubumaths-wt-outil-compas-arcs` · `feat/outil-compas-arcs`.
- **À la clôture du lot** (demande de la session « outils », 2026-11-29) : dans le même commit de doc sur
  `main`, retirer de « Notes » du lot `demi-droite` (`outils-lots.md`) le début « attend la fin de
  `compas-arcs` (même code : figure composée) ; » (garder « CM2-095 sans modèle, CM2-088 ») et y ajouter en
  une ligne : nouveau genre `arc` (`verifier: arc(A, O, B)`, `ArcCheck`) dans `CONSTRUCTION_CHECK_KINDS` /
  `CHECK_TOOL`, hors figure composée (refus dans `coherenceError`) ; touchés : `types/construction.ts`,
  `construction-parser.ts`, `judge.ts`, `drawing.ts`, `FigureACompleterView.svelte`, `answer.ts`.
- **Worktree / branche** : `../ubumaths-wt-outil-compas-arcs` · `feat/outil-compas-arcs` · serveur de dev 5177.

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

- 2026-11-29 : 84 passé au § 4 « Livré », lot `demi-droite` débloqué (958f882c8f) ; brouillon
  `zz-exemple-arc.test.ts` supprimé (accord de David).
- 2026-11-29 : #3353 mergée (outil 84) ; corrections de la revue dans 846ba6cde5.
- 2026-11-29 : outil 84 codé (agent), tests verts (59 juge, 11 parseur, 5 navigateur) ; rendu vu ; revue
  Opus : 1 important, 2 mineurs, juge sans faux faux sur 660 cas tirés au hasard.
- 2026-11-29 : phase 0 validée (« je te suis »).
- 2026-11-29 : session ouverte ; phase 0 de l'outil 84 écrite.
