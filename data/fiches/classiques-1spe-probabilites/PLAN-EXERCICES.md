# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats vérifiés par le calcul ; signaler toute erreur.

## Fiche « Probabilités · Grands classiques » → `classiques/`

Catégorie `application`. Sections : S1 « Aux origines des probabilités », S2 « Des jeux qui surprennent ».

- **C01 « Le pari du chevalier de Méré »** (A) — Pari 1 : obtenir au moins un 6 en 4 lancers d'un dé. Pari 2 : au moins un
  double 6 en 24 lancers de deux dés. Raisonnement faux attribué au joueur : 4/6 = 24/36, donc mêmes chances ; le réfuter
  (avec 6 lancers il donnerait une certitude). P1 = 1 − (5/6)⁴ = 671/1296 ≈ 0.518. Exactement un 6 : 4 chemins,
  4 × (1/6)(5/6)³ = 125/324 ≈ 0.386. P2 = 1 − (35/36)²⁴ ≈ 0.491. Mise d'un écu à égalité (gain net +1 ou −1), gain net G :
  E(G) = 2p − 1, soit 23/648 ≈ 0.035 pour le pari 1, ≈ −0.017 pour le pari 2. Sur 100 paris 1, gain moyen ≈ 3.5 écus
  (linéarité). Programme : plus petit nombre de lancers de deux dés qui rend le pari 2 favorable : 25 (≈ 0.506).
- **C02 « Le problème des partis »** (A) — Deux joueurs A et B, parties équitables et indépendantes, le premier à 3 parties
  gagnées emporte les 64 pistoles (32 chacun). Le jeu s'arrête avant la fin. Partage juste = espérance de ce que chacun
  recevrait. Score 2-1 : au plus 2 parties, arbre, A gagne avec 3/4 → 48 et 16. Score 2-0 : 7/8 → 56 et 8. Score 1-0 :
  moyenne de 2-0 (56) et 1-1 (32) → 44 et 20 (méthode de Pascal : probabilités totales). Méthode de Fermat à 1-0 : imaginer
  4 parties, toutes jouées, 16 issues équiprobables ; A l'emporte s'il en gagne au moins 2 : 11 issues, 11/16 × 64 = 44.
  Expliquer pourquoi jouer des parties inutiles ne change pas le vainqueur. Comparer avec le partage proportionnel aux
  parties gagnées (2-1 donnerait 42.67 à A ; 1-0 lui donnerait tout). Fin : si A gagne chaque partie avec la probabilité
  2/3, à 2-1 : 1 − (1/3)² = 8/9, soit ≈ 56.89 pistoles.
- **C03 « Le paradoxe du grand-duc de Toscane »** (A) — Trois dés, somme S. 9 et 10 s'écrivent chacun de 6 façons comme somme
  de trois nombres de 1 à 6, sans tenir compte de l'ordre (les lister), pourtant 10 sort plus souvent. Dés distingués
  (couleurs) : 216 issues équiprobables. Une décomposition compte 6, 3 ou 1 issues. P(S=9) = 25/216, P(S=10) = 27/216 = 1/8.
  Programme : trois boucles, compte les issues de somme s. Symétrie : retourner les dés (faces opposées de somme 7) change S en
  21 − S : P(S=11) = 27/216, P(S=12) = 25/216 ; E(S) = 10.5 (linéarité : 3 × 3.5). L'écart 2/216 = 1/108 < 1 % : le voir par
  simulation ? Y vaut 1 si la somme est 10, 0 sinon : E(Y) = 1/8, V(Y) = 7/64. Repère 2σ/√n du cours : pour qu'il passe sous
  1/108 il faut n > 4 × 108² × 7/64 = 5103. Mille lancers ne suffisent donc pas (2σ/√1000 ≈ 0.021).
- **C04 « Des dés qui se battent en rond »** (A) — A : 3,3,3,3,3,6 ; B : 2,2,2,5,5,5 ; C : 1,4,4,4,4,4. Le plus grand
  numéro gagne, pas d'égalité possible. P(A bat B) = 7/12, P(B bat C) = 7/12, P(C bat A) = 25/36. Les trois espérances valent
  3.5 ; variances 5/4, 9/4, 5/4 : l'espérance ne dit pas qui gagne. Jeu : l'adversaire choisit son dé, on choisit ensuite ;
  stratégie ; pour 1 € misé de chaque côté (gain net ±1), espérance au moins 1/6 €. Surprise finale : chacun lance son
  dé deux fois et additionne. Lois : A₂ : 6, 9, 12 (25/36, 10/36, 1/36) ; B₂ : 4, 7, 10 (1/4, 1/2, 1/4) ; C₂ : 2, 5, 8
  (1/36, 10/36, 25/36). P(A₂ > B₂) = 59/144 < 1/2 : l'ordre s'inverse. En guidée, aussi P(B₂ > C₂) = 59/144 et
  P(C₂ > A₂) = 625/1296 < 1/2 : le cercle tourne en entier dans l'autre sens.
- **C05 « Doubler sa mise à chaque perte »** (A) — Roulette française, rouge 18/37 (rouge : on récupère la mise et autant).
  Première mise 10 €, doublée après chaque perte ; on s'arrête au premier rouge, ou après n pertes. Mise au tour k : 10 × 2^(k−1) ;
  pertes après n tours : 10(2ⁿ − 1) ; un premier rouge au tour k donne toujours +10 €. Avec 1 270 €, n = 7. Loi du gain net G :
  +10 avec 1 − q⁷, −1 270 avec q⁷, q = 19/37, q⁷ ≈ 0.0094. E(G) ≈ −2.05 €. Cas général : E = 10(1 − (2q)ⁿ) = 10(1 − (38/37)ⁿ) < 0,
  de plus en plus négatif quand n augmente. Pièce équilibrée : 2q = 1, E = 0. 100 soirées : ne jamais tout perdre :
  (1 − q⁷)¹⁰⁰ ≈ 0.388. Programme : simuler une soirée. Conclusion : la stratégie échange de petits gains fréquents contre une
  grosse perte rare, sans changer le signe de l'espérance.
- **C06 « Le paradoxe de Saint-Pétersbourg »** (A) — On lance une pièce équilibrée jusqu'au premier pile, n lancers au plus.
  Premier pile au lancer k : on reçoit 2ᵏ € ; aucun pile en n lancers : rien. Arbre pour n = 3. Loi de X (somme reçue) :
  P(X = 2ᵏ) = 1/2ᵏ, P(X = 0) = 1/2ⁿ. E(X) = n : prix équitable n €. Pour n = 20 : 20 € ; P(X > 20) = P(k ≥ 5) =
  1/2⁴ − 1/2²⁰ ≈ 0.0625 : on perd de l'argent plus de 93 fois sur 100. V(X) = 2ⁿ⁺¹ − 2 − n² ; n = 20 : 2 096 750, σ ≈ 1 448 €.
  Gain maximal 2²⁰ = 1 048 576 €. Paradoxe : en augmentant n, le prix équitable dépasse tout nombre, personne ne le paierait.
  Issue par la racine carrée (Gabriel Cramer) : satisfaction √X ; E(√X) = somme des (1/√2)ᵏ pour k de 1 à n < 1/(√2 − 1) =
  1 + √2 ; une somme sûre de même satisfaction reste sous (1 + √2)² = 3 + 2√2 ≈ 5.83 €, quel que soit n. Programme de
  simulation (guidée).

## Fiche « Probabilités · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. Sections : S1 « Vers la Terminale », S2 « Au-delà du programme ».

- **S1 P01 « La planche de Galton »** (A) — Bille, n rangées de clous, à chaque clou droite ou gauche avec 1/2, indépendamment.
  X = nombre de rebonds à droite = numéro de la case. Figure : planche de 4 rangées (clous, cases numérotées 0 à 4).
  Définir : le nombre de chemins de n rebonds dont k à droite se note $\binom{n}{k}$ (« k parmi n »). Entraînement : n = 2, 3 en listant.
  Relation : dernier rebond → $\binom{n}{k}=\binom{n-1}{k-1}+\binom{n-1}{k}$, d'où le triangle. n = 4 : 1, 4, 6, 4, 1. Loi : P(X = k) = (nombre de chemins)/2ⁿ.
  n = 8 : 1, 8, 28, 56, 70, 56, 28, 8, 1 sur 256 ; P(X = 4) = 70/256 ≈ 0.273 ; P(3 ≤ X ≤ 5) = 182/256 ≈ 0.711 ; diagramme en
  barres au corrigé (cloche). E(X) = n/2 par linéarité (1 par rebond à droite, 0 sinon). 1 000 billes : environ 273 au milieu.
  Planche penchée, droite avec p : un chemin de k droites a la probabilité pᵏ(1 − p)ⁿ⁻ᵏ ; loi binomiale (la nommer) ; n = 4,
  p = 0.6 : 0.0256, 0.1536, 0.3456, 0.3456, 0.1296 ; E = 2.4. Programme : simuler une bille, puis 1 000.
- **S1 P02 « L'inégalité de Bienaymé-Tchebychev »** (A) — Question : que dit la variance sur la probabilité d'être loin de
  l'espérance ? Énoncer : P(|X − μ| ≥ δ) ≤ V(X)/δ², pour δ > 0. Entraînement, un dé : μ = 3.5, V = 35/12, δ = 2 : exact
  1/3, borne 35/48 ≈ 0.729. Démonstration guidée : dans V = Σ pᵢ(xᵢ − μ)², ne garder que les xᵢ à distance ≥ δ. Avec δ = kσ : 1/k² (au
  moins 75 % à moins de 2σ). La borne peut être atteinte : X vaut −1, 0, 1 avec 1/8, 3/4, 1/8 : μ = 0, V = 1/4, δ = 1 : 1/4
  des deux côtés. Paquets de farine, μ = 500 g, σ = 4 g : P(490 < X < 510) ≥ 1 − 16/100 = 0.84. Pièce équilibrée lancée n
  fois, fréquence F des piles : on admet E(F) = 1/2 et V(F) = 1/(4n) ; P(|F − 1/2| ≥ 0.1) ≤ 25/n ; n = 500 garantit au plus 0.05 ; pour
  n = 100 la borne donne 0.25 alors que la valeur exacte est ≈ 0.057 : la borne est sûre mais grossière.
- **S2 P03 « La ruine du joueur »** — Fortune k €, 1 € par partie, probabilité p de gagner chaque partie (q = 1 − p) ; arrêt à 0
  (ruine) ou N € (but). On admet que la partie s'arrête toujours et que uₖ = probabilité d'atteindre N en partant de k existe.
  u₀ = 0, u_N = 1, uₖ = p uₖ₊₁ + q uₖ₋₁ (probabilités totales sur la première partie, expliqué). Entraînement : p = 1/2, N = 4 : 1/4, 1/2, 3/4.
  Cas p = 1/2 : suite arithmétique, uₖ = k/N. Cas p ≠ 1/2 : dₖ = uₖ₊₁ − uₖ géométrique de raison r = q/p ; uₖ = (1 − rᵏ)/(1 − rᴺ).
  Rouge à la roulette p = 18/37, r = 19/18 : k = 10, N = 20 : ≈ 0.368 ; k = 50, N = 100 : ≈ 0.063 ; k = 100, N = 200 : ≈ 0.0045.
  Tout miser d'un coup pour doubler : 18/37 ≈ 0.486. Conclusion : un petit désavantage, répété, devient une quasi-certitude de
  ruine. Programme de simulation d'une partie (non obligatoire à l'élève : à compléter).
