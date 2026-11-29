---
title: Chantier outil-compas-arcs — arcs de cercle (n° 84), puis reports bout à bout (n° 83)
date: 2026-11-29
status: outils 84 (#3353) et 83 livrés
---

# Chantier `outil-compas-arcs`

## Reprendre ici

_Mis à jour le 2026-11-29, outil 83 prêt pour la PR._

- **État** : outil 84 livré (#3353) ; outil 83 codé, revu (Opus), corrigé, rendu vu (juste / trop court) ;
  PR de `feat/outil-compas-arcs-83` ouverte. Les deux outils du lot sont faits.
- **Prochaine action** : CI verte → `pnpm pr:merger` ; puis clôture du chantier (versement, journal archivé).
- **En attente de David** : rien.
- **Pièges en cours** : `colorier-region` et `figure-codes` touchent la case « figure » : `merge origin/main`
  avant la PR ; capture d'écran du navigateur de test cassée : DOM par `console.warn` en morceaux de 6 000
  caractères, puis Playwright sur le fichier (CSS : animations à 0 s, sinon image pâle).
- **Worktree / branche** : `../ubumaths-wt-outil-compas-arcs` · `feat/outil-compas-arcs-83`.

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

## 2. Outil 83 — reports bout à bout au compas : phase 0

**Le besoin** (6G2C-2, CE2-043 « comparer des périmètres au compas », 6-148) : une figure est tracée (un
triangle DEF, par exemple), avec une demi-droite [Ax). L'élève reporte au compas, sur [Ax), le côté [DE],
puis [EF] à la suite, puis [FD] ; il obtient un point B tel que AB = le périmètre de DEF, et trace [AB].

**Ce qui existe déjà** : le Report (prendre un écartement, piquer ailleurs, un cercle entier), l'aimant sur les
intersections, et la règle « un point est construit s'il vient d'une intersection de traits construits ».
Piquer le Report en A coupe [Ax) en un point construit ; piquer en ce point, etc. Il manque seulement **la
vérification** (aucune ne juge une somme de longueurs) et son écriture.

**Comportements proposés**

- Nominal : DE = 3 cm, EF = 4 cm, FD = 2,5 cm. L'élève fait trois reports à la suite sur [Ax), trace [AB] :
  AB = 9,5 cm, B construit → juste.
- Limite : il reporte dans un autre ordre (FD, puis DE, puis EF) → juste (la longueur est la même).
- Erreur, trop court : il oublie [FD] → AB = 7 cm → faux, « Ton segment est trop court : as-tu reporté tous
  les côtés ? ».
- Erreur, à l'œil : il trace [AB] de 9,5 cm sans compas (bout posé à l'œil) → faux, « Reporte les côtés au
  compas, l'un après l'autre, sur [Ax). ».
- Erreur, hors de la demi-droite : « Trace ton segment sur la demi-droite [Ax). » (message existant).

**Questions à David**

1. **Jugé sur la longueur totale seulement** (recommandé) : on regarde que B est construit et que AB = la
   somme, pas l'ordre des reports. Cas rare : un triangle 3-4-5 dont l'élève reporte trois fois le côté de 4
   (4 + 4 + 4 = 12 = 3 + 4 + 5) serait compté juste. Ou bien vérifier aussi que chaque côté a été reporté une fois ?
2. **Ce que l'élève rend** : le segment [AB] tracé à la fin (recommandé, comme leur « tracer en bleu »), ou
   seulement le point B placé ?
3. **Écriture de l'auteur** (recommandé) : `verifier: segment AB = DE + EF + FD sur [Ax)` — la liste des
   segments à mettre bout à bout ; marche pour un triangle, un rectangle (4 côtés), une ligne brisée, et pour
   comparer deux figures (deux questions). Ou un raccourci `= perimetre(DEF)` en plus ?
4. **Outils proposés** : Report · Segment (recommandé), sans règle graduée (sinon on mesure au lieu de
   reporter) ni compas libre.
5. **Papier** : papier uni seulement (recommandé : sur quadrillage, on compterait les carreaux).

### 2 bis. Décisions (2026-11-29)

David : « je te suis » sur les 5 questions : longueur totale seulement (B construit, AB = la somme) ; l'élève
trace [AB] ; écriture `verifier: segment AB = DE + EF + FD sur [Ax)`, sans raccourci `perimetre` ; outils
Report · Segment ; papier uni seulement.

## Journal

- 2026-11-29 : outil 83 codé (agent Opus, genre `segment_somme`, module `segment-sum.ts`, 30 tests juge + 13
  parseur) ; rendu vu par les gestes réels (juste, trop court) ; revue Opus : 1 important corrigé (écartement
  de la figure déjà égal à la somme → erreur d'auteur, test rouge puis vert), 2 mineurs écrits dans
  `docs/systeme/questions.md` (point caché non refusé, noms d'une lettre).
- 2026-11-29 : phase 0 de l'outil 83 validée (« je te suis »).
- 2026-11-29 : branche `feat/outil-compas-arcs-83` ; outil 83 vérifié manquant ; phase 0 écrite (§ 2).
- 2026-11-29 : 84 passé au § 4 « Livré », lot `demi-droite` débloqué (958f882c8f) ; brouillon
  `zz-exemple-arc.test.ts` supprimé (accord de David).
- 2026-11-29 : #3353 mergée (outil 84) ; corrections de la revue dans 846ba6cde5.
- 2026-11-29 : outil 84 codé (agent), tests verts (59 juge, 11 parseur, 5 navigateur) ; rendu vu ; revue
  Opus : 1 important, 2 mineurs, juge sans faux faux sur 660 cas tirés au hasard.
- 2026-11-29 : phase 0 validée (« je te suis »).
- 2026-11-29 : session ouverte ; phase 0 de l'outil 84 écrite.
