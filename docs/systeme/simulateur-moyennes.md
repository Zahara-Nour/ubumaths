---
couvre:
  - 'src/lib/averages/**'
  - 'src/lib/components/averages/**'
  - 'src/routes/(public)/moyennes/**'
verifie: 2026-12-11
---

# Simulateur de moyennes (`/moyennes`)

> Page publique, sans compte, pour les élèves : comparer les façons de calculer une moyenne et
> voir l'effet d'une nouvelle note. Phase 0 validée par David le 2026-12-11 (journal du chantier
> `simulateur-moyennes`).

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
- La page est listée sur `/eleves` (bloc « Sans compte ») et dans le plan du site.

## Tests

- `src/lib/averages/__tests__/` : les calculs, les cas limites, les textes, les scénarios et la relecture.
- `src/lib/components/averages/__tests__/AverageSimulator.svelte.test.ts` : le rendu dans le
  navigateur (calculs affichés, note nécessaire, ligne fausse, scénario, stockage).
