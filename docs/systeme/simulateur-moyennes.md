---
rubrique: site-public
couvre:
  - 'src/lib/averages/**'
  - 'src/lib/components/averages/**'
  - 'src/routes/(public)/moyennes/**'
verifie: 2026-12-11
---

# Le simulateur de moyennes

> Page publique, sans compte, pour les élèves : comparer les façons de calculer une moyenne et
> voir l'effet d'une nouvelle note. Phase 0 validée par David le 2026-12-11 (journal du chantier
> `simulateur-moyennes`).

## En clair

### Ce que ça fait

Le **simulateur de moyennes** est une page ouverte à tous, sans compte. Il montre à un élève que
**sa moyenne dépend de la façon de la calculer**, et ce que changerait sa prochaine note.

L'élève tape ses notes, une ligne par note : la note, le barème (sur 10, sur 20, sur 40…) et le
coefficient. La première fois, la page s'ouvre sur un exemple, 4/10 et 30/40 ; ensuite, sur les
dernières notes tapées. Elle calcule la moyenne de **trois façons**, côte à côte, et écrit chaque
calcul en nombres :

- **A. Ramenées sur 20** : chaque note est mise sur 20, puis on fait la moyenne simple. Les
  coefficients ne comptent pas, et la carte le dit dès qu'une note a un coefficient autre que 1.
  Pour l'exemple :
  (8 + 15) ÷ 2 = 11,5 ;
- **B. Sur 20, avec coefficients** : chaque note sur 20 compte autant de fois que son coefficient ;
- **C. Total des points** : les points obtenus divisés par les points possibles, puis × 20. Pour
  l'exemple : (4 + 30) ÷ (10 + 40) × 20 = 13,6. Une note sur 40 y pèse quatre fois plus qu'une
  note sur 10.

<!-- capture: /moyennes format=ordi zone="section[aria-labelledby='trois-facons']" -->

![Les trois façons de calculer, côte à côte sur ordinateur, pour 4/10 et 30/40 : 11,5 ramenées sur 20, 11,5 avec coefficients, 13,6 au total des points](images/simulateur-moyennes-trois-facons.webp)

Une ligne fausse (note plus grande que le barème, note ou coefficient négatif, barème nul, texte…)
est signalée en rouge avec sa raison, et ne compte pas. Une note vide est ignorée, et un coefficient
vide vaut 1.

Sous les lignes de notes, « Ou essaie un scénario : » propose quatre exemples à charger d'un clic.
Chacun affiche une phrase « À regarder », qui disparaît dès qu'on modifie une note :

- le 0 du début de trimestre ;
- la petite interro sur 5 face au gros contrôle sur 40 ;
- le coefficient 3 ;
- la fin de trimestre, où une nouvelle note ne fait presque plus bouger la moyenne.

Sous les trois cartes :

- **Et avec une nouvelle note ?** L'élève choisit le barème et le coefficient de sa prochaine note,
  puis la fait glisser avec un curseur. Chaque moyenne affiche son écart : en vert si elle monte, en
  rouge si elle baisse, « inchangée » sinon. Un petit graphique trace la moyenne selon la nouvelle
  note, une droite par façon de calculer ;
- **Quelle note me faut-il ?** Pour « Gagner des points » (+0,5, +1, +2 ou une autre valeur) ou
  « Atteindre une moyenne », la page donne, pour chaque façon de calculer, la note qu'il faut :
  « Il faut 14,5 / 20 ». Elle peut aussi répondre « Impossible en un seul devoir » ou « Déjà acquis,
  même avec 0 ». Elle ajoute la meilleure moyenne possible, avec la note maximale.

### Comment s'en servir

1. **Élève** : ouvrir la page « Pour les élèves » du site, bloc « Sans compte, tout de suite »,
   puis « Simulateur de moyennes ». Taper ses notes, comparer les trois cartes, puis bouger le
   curseur de la prochaine note.
2. **Élève qui vise un objectif** : « Quelle note me faut-il ? » → « Gagner des points » ou
   « Atteindre une moyenne ».
3. **Sur un ordinateur partagé** : « Effacer mes notes » avant de partir.
4. **Prof** : rien à régler. On peut donner l'adresse aux élèves, ou ouvrir un scénario en classe
   pour en discuter (le 0 du début de trimestre, l'interro sur 5).

La page n'apparaît ni dans la barre de gauche ni sur le tableau de bord de l'élève : on y arrive par
la page « Pour les élèves », par Google ou par son adresse.

### Les décisions et pourquoi

Toutes du 2026-12-11 (phase 0 validée par David) :

- **Page publique, sans compte** : un élève peut calculer sa moyenne sans être dans une classe de
  Chiphre.
- **Les notes restent sur l'appareil** : rien ne part au serveur, Chiphre ne voit pas les notes
  d'un élève mineur. La page le dit sous « Mes notes ». Le bouton « Effacer mes notes » sert sur un
  ordinateur partagé.
- **Les coefficients entrent dans le total des points (C)**, sans quatrième carte : trois façons
  suffisent pour voir que le résultat change.
- **La note qu'il faut est arrondie au centième vers le haut** : la note annoncée suffit toujours.
  Seul l'affichage est arrondi, jamais le calcul.
- **La droite B est en pointillés** sur le graphique : sans coefficients, elle se confond avec la
  droite A, et on ne la verrait plus.

### Ce qu'on pourrait améliorer

Aucune limite connue à ce jour : le registre des écarts ne porte rien sur cette page.

## Ce que fait la page

1. **Mes notes** : une ligne par note, avec la note, le barème et le coefficient. Une ligne fausse
   (note plus grande que le barème, barème ≤ 0, coefficient négatif, texte) passe en rouge avec sa
   raison et ne compte pas. Une note vide est ignorée sans erreur ; un coefficient vide vaut 1.
2. **Trois façons de calculer**, côte à côte, chacune avec son calcul écrit en nombres :
   - **A, ramenées sur 20** (`scaled`) : moyenne simple des notes sur 20 ; les coefficients sont
     ignorés, et la carte le dit dès qu'il y en a ;
   - **B, sur 20 avec coefficients** (`weighted`) ;
   - **C, total des points** (`points`) : Σ coef × note ÷ Σ coef × barème × 20. Sans coefficient
     différent de 1, c'est le total simple. On n'a pas fait de 4ᵉ carte (choix 4 de la phase 0).
3. **Et avec une nouvelle note ?** : barème et coefficient de la prochaine note, un curseur de 0 au
   barème, l'écart de chaque moyenne (vert, rouge, « inchangée ») et le graphique « moyenne selon la
   nouvelle note ». Il a une droite par méthode, et la droite B est en pointillés : sans
   coefficients, elle se confond avec A.
4. **Quelle note me faut-il ?** : « Gagner des points » (+0,5, +1, +2 ou une valeur) ou « Atteindre
   une moyenne ». Pour chaque méthode, la page affiche l'un de ces messages :
   - « Il faut … » ;
   - « Impossible en un seul devoir : il faudrait … » ;
   - « Déjà acquis, même avec 0 » ;
   - « coefficient 0 ».

   Elle affiche aussi la meilleure moyenne possible avec la note maximale.

5. **Scénarios** : le 0 du début de trimestre, l'interro sur 5 face au contrôle sur 40, le
   coefficient 3, la fin de trimestre. Chacun affiche une phrase « À regarder ».

## Comment c'est fait

- `src/lib/averages/averages.ts` contient les calculs purs. Avec une nouvelle note x, chaque moyenne est
  affine en x : `averageLine` rend l'ordonnée à l'origine et la pente, et `requiredScore` résout.
  La note nécessaire est affichée **arrondie au centième par excès** (`roundUpHundredth`), pour
  que la note annoncée suffise toujours.
- `calculation-text.ts` : le calcul écrit (« (8 + 15) ÷ 2 = 11,5 », « ≈ » si arrondi) et les
  phrases de la note nécessaire.
- `scenarios.ts` : les scénarios, l'état de départ (4/10 et 30/40) et la relecture de l'état gardé.
- **Données** : les notes sont gardées dans le `localStorage` de l'appareil (clé
  `chiphre:simulateur-moyennes`), relues par un schéma Zod borné (50 lignes, 20 caractères par
  case). **Rien ne part au serveur.** Le bouton « Effacer mes notes » vide la clé, pour un
  ordinateur partagé.
- La page est listée sur `/eleves` (bloc « Sans compte, tout de suite », `STUDENT_VIEW` de
  `src/lib/kingdom-tour/views.ts`) et dans le plan du site ; ni la barre de gauche ni le tableau de
  bord de l'élève n'y mènent.

## Tests

- `src/lib/averages/__tests__/` : les calculs, les cas limites, les textes, les scénarios et la relecture.
- `src/lib/components/averages/__tests__/AverageSimulator.svelte.test.ts` : le rendu dans le
  navigateur (calculs affichés, note nécessaire, ligne fausse, scénario, stockage).
