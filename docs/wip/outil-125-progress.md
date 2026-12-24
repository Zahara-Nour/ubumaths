---
title: Outil 125 — nombre aléatoire dans le programme de calcul à écrire
date: 2026-12-23
status: code et revue faits, PR ouverte le 2026-12-24
---

# Outil 125 : « nombre aléatoire entre a et b » dans le bloc `calcul`

## Reprendre ici

- **État** : codé, revu, vérifié à l'écran ; PR ouverte le 2026-12-24 depuis `feat/outil-125`.
- **Prochaine action** : après le merge, clore le lot : n° 125 au § 4 « Livré »
  d'`outils-manquants.md`, « Pris par » d'`outils-lots.md`, archiver ce journal.
- **En attente de David** : rien.
- **Pièges** : la tortue de 3e partage le moteur et la notation du calcul (ne pas lui donner le bloc
  sans le dire) ; `nombre` et `et` sont déjà des mots de la notation ; `CalculCorrige` rejoue les
  programmes de son côté (tableau par nombre d'essai).
- **Worktree** : `../ubumaths-wt-outil-125`, branche `feat/outil-125`.

## Constat dans le code (2026-12-23)

- `calcul/interpreteur.ts`, `notation.ts`, `toolbox.ts` : aucun tirage au hasard. L'outil manque bien.
- La page « Blocs » et les exercices de blocs l'ont déjà (`math_random_int`, `programme/interpreteur.ts`,
  bornes comprises, ordre indifférent). Les exercices comparent la solution et l'élève avec **les mêmes
  tirages dans le même ordre** (`exercices/verification.ts`).
- Le jugement actuel de `calcul` compare les nombres affichés, essai par essai : inutilisable tel quel
  avec du hasard.
- Points du programme : 3-034 (simuler des expériences indépendantes), 3-051 (écrire un programme).

## Phase 0 (validée par David le 2026-12-24, « ok je te suis »)

**Nominal**

1. Bloc « nombre aléatoire entre [1] et [6] », catégorie Calcul, niveau 3e seulement (questions déjà
   publiées de 3e comprises). Entier, bornes comprises, ordre des bornes indifférent.
2. « Lancer » tire de nouveaux nombres à chaque fois. Programme qui tire au hasard sans « nombre
   choisi » : le champ « Essayer avec » disparaît.
3. Auteur : `attendu: afficher nombre aléatoire entre 1 et 6 + nombre aléatoire entre 1 et 6`
   (niveau: 3e) ; une borne calculée se met entre parenthèses, comme pour `reste de a par b`.

**Jugement** : le bilan de l'élève comparé à celui de l'attendu (mêmes résultats, mêmes chances)

4. Rien n'est tiré au hasard : le bloc prend chaque valeur possible, tous les cas sont examinés
   (deux dés : 36), et on compare exactement les bilans « affichage → chances ». Pour chaque nombre
   d'essai.
5. Trop de cas dans `attendu:` (100 lancers imposés, « jusqu'à obtenir un 6 ») : refusé à la
   publication, avec un message clair. Une longue simulation prend le nombre de lancers comme
   « nombre choisi » (`répéter nombre [ … ]`), jugée sur de petits `essais:` (1 ; 2).
6. Écartés avec David : mêmes tirages dans le même ordre (« gagné si 1 » et « gagné si 2 » sur une
   pièce s'opposent) ; comparaison approchée sur des centaines de lancements ; vérification
   structurelle (refuse des écritures justes, accepte de mauvaises combinaisons ; possible plus tard
   en complément). Limite acceptée : juste pour 1 et 2 lancers n'est pas une preuve pour 100.

**Limite et erreur**

7. Borne non entière : arrêt avec « il faut deux nombres entiers ». Limite de 10 000 pas gardée
   (à mesurer pour 1 000 lancers).
8. Corrigé : les résultats possibles et leurs chances, pour l'élève et pour l'attendu, à la place du
   tableau par nombre choisi.
9. Attendu sans hasard, élève avec hasard (ou l'inverse) : faux, avec un message qui le dit.

**Hors du lot** : le bloc dans la tortue ; les modèles de questions qui s'en serviront.

## Fait (2026-12-24)

- `calcul/bilan.ts` (neuf), `parcourirCas` dans l'interpréteur, `jugerAvecHasard`, bloc
  `calcul_nombre_aleatoire`, notation, éditeur, corrigé, fiche d'aide.
- Vérifié à l'écran sur `/programmes-de-calcul` (ordinateur 1200 px, iPhone 13 simulé, Chromium) : bloc
  glissé dans « afficher », 12 lancers de 1 à 6, « Essayer avec » disparaît ; corrigé à 390 px.
- Revue (`code-reviewer`, Opus) : rien de bloquant. Corrigés avec tests : dépendance au nombre non
  mesurable comptée fausse ; variable `aléatoire` interdite ; `CAS_MAX` 5 000 → 20 000 (30 sur 100
  pour 3 sur 10) ; deux messages trompeurs.
- Laissés : simulation juste à plus de 20 000 cas (limite écrite dans `blockly.md`) ; au-delà de 10⁹,
  deux entiers voisins sont égaux à la marge du calcul (déjà vrai sans hasard).
