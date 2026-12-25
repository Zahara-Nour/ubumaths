# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats contrôlés par sympy le 2026-12-25 ; à revérifier dans
`assert_all.py` ; signaler toute erreur.

## Fiche « Fonctions trigonométriques · Grands classiques » → `classiques/`

Catégorie `application`. S1 « Mesurer avec des arcs » (C01, C03), S2 « Des valeurs exactes » (C04, C02).

- **C01 « Ératosthène mesure la Terre »** (A) — IIIe siècle av. J.-C. À midi, le jour du solstice d'été, le Soleil est à la
  verticale de Syène ; au même moment, à Alexandrie, les rayons font avec la verticale un angle égal à 1/50 de tour. Hypothèses
  (énoncé) : rayons parallèles, Terre sphérique, les deux villes sur un même méridien, distantes de 5000 stades. Angle : 2π/50 = π/25 rad =
  7.2°. Angles alternes-internes : c'est l'angle au centre. Longueur d'arc : 5000 = R × π/25, R = 125000/π ≈ 39 789 stades,
  tour de la Terre 250 000 stades. La longueur du stade est discutée par les historiens : avec 157.5 m, tour 39 375 km (écart d'environ
  1.6 % avec 40 008 km, tour actuel par les pôles) et R ≈ 6267 km ; avec 185 m, 46 250 km (≈ 15.6 % de trop). Mesurer l'angle sans instrument : un bâton
  vertical de 1 m, ombre 12.6 cm, tan α = 0.126, α ≈ 7.2° (la calculatrice donne 7.18°). Autre méthode, attribuée à Al-Biruni (vers l'an 1000) : du
  sommet d'une montagne de hauteur H, le regard vers l'horizon est tangent à la Terre et fait un angle α avec l'horizontale ;
  triangle rectangle : cos α = R/(R + H), donc R = H cos α/(1 − cos α). Données fictives : H = 1 km, α = 1.02° : R ≈ 6310 km ; α = 1.01° :
  ≈ 6435 km. Un centième de degré change R de plus de 120 km : la mesure doit être très précise. Expliquer pourquoi l'angle au
  centre est aussi α. Figure 1 : coupe de la Terre, S, A, O, rayons parallèles, angle marqué sans valeur. Figure 2 : montagne et
  tangente (échelle exagérée, le dire).
- **C03 « La courroie entre deux poulies »** (A) — Poulies de centres O et O′, rayons 25 cm et 5 cm, OO′ = 40 cm ; courroie tendue,
  non croisée, tangente aux deux cercles (rappel : tangente perpendiculaire au rayon). T, T′ points de contact du brin du haut ; H projeté de O′ sur (OT) :
  OTT′O′ trapèze rectangle, HTT′O′ rectangle, OH = 20, cos(HOO′) = 20/40, angle π/3. TT′ = √(40² − 20²) = 20√3. Arc de
  la grande poulie : angle 2π − 2π/3 = 4π/3, longueur 100π/3. Petite poulie : 2π/3 (justifier : (OT) et (O′T′) parallèles), longueur 10π/3.
  Total 40√3 + 110π/3 ≈ 184.5 cm. Vitesses : la courroie ne glisse pas ; la grande fait 1 tour par seconde : 50π cm/s ≈ 157 cm/s ; la petite fait
  5 tours par seconde, soit 10π rad/s. Poulies écartées à OO′ = 60 cm et courroie **croisée** (les poulies tournent alors en sens contraires) : la droite
  (OT) et la parallèle au brin menée par O′ donnent cos = (25 + 5)/60 = 1/2, angle π/3 ; brin √(60² − 30²) = 30√3 ; les deux arcs
  ont le même angle 4π/3 ; total 60√3 + 40π ≈ 229.6 cm. Croisée, la longueur ne dépend que de la somme s des rayons et de la distance d :
  L = 2√(d² − s²) + 2s(π − β), cos β = s/d : avec 20 et 10 cm, même courroie. Prolongement : non croisée à 60 cm, cos α = 1/3, α ≈ 1.231 rad,
  L = 80√2 + 50π − 40α ≈ 221.0 cm. Figure : les deux poulies, la courroie, T, T′, H (non croisée) ; seconde figure pour la croisée.
- **C04 « Le cosinus de 15° par une figure »** (A) — ABC rectangle en B, angle en A de 30° (π/6), BC = 1 : AC = 2, AB = √3. D sur la demi-droite
  [BA) au-delà de A, AD = AC = 2. ACD isocèle : l'angle ADC vaut 15° = π/12 (angle CAD = 150°). DB = 2 + √3 ; DC² = 8 + 4√3 = (√6 + √2)², donc DC = √6 + √2.
  cos(π/12) = (2 + √3)/(√6 + √2) = (√6 + √2)/4 ≈ 0.9659 ; sin(π/12) = 1/(√6 + √2) = (√6 − √2)/4 ≈ 0.2588 ; tan 15° = 2 − √3. Même
  figure avec 45° (AB = BC = 1) : cos(π/8) = √(2 + √2)/2, sin(π/8) = √(2 − √2)/2. En général, x dans ]0 ; π/2[, AC = 1 :
  AB = cos x, BC = sin x, DC² = 2 + 2cos x, cos²(x/2) = (1 + cos x)/2. Angles associés, par lecture du cercle : cos(5π/12) = sin(π/12), cos(11π/12) = −cos(π/12),
  sin(13π/12) = −sin(π/12). Prolongement : dodécagone régulier inscrit dans le cercle de rayon 1 : côté 2 sin(π/12) = (√6 − √2)/2,
  aire exactement 3 (12 triangles d'aire 1/4, hauteur issue d'un sommet = sin(π/6)), donc π > 3. Figure : les triangles ABC et ACD, sans valeur.
- **C02 « Le pentagone régulier et cos 36° »** (A) — Les pythagoriciens et l'étoile à cinq branches (une phrase prudente). Pentagone régulier ABCDE :
  angle au centre 72°, angle au sommet 108° ; triangle ABE isocèle en A : angles à la base 36° ; donc l'angle CAD = 108 − 2 × 36 = 36°,
  et ACD est isocèle en A d'angles 36°, 72°, 72°. On prend CD = 1 et AC = AD = x. Bissectrice de l'angle en C, coupant [AD] en F : ACF isocèle en F
  (36°, 36°), CDF isocèle en C (72°, 72°) : CF = FA = CD = 1 et FD = x − 1. ACD et CDF semblables : x/1 = 1/(x − 1), donc x² − x − 1 = 0,
  x = (1 + √5)/2 (nombre d'or). Dans ACF, le projeté de F sur (AC) est le milieu de [AC] : cos(π/5) = x/2 = (1 + √5)/4 ≈ 0.8090. Dans ACD, la hauteur issue de A : cos(2π/5) =
  1/(2x) = (√5 − 1)/4 ≈ 0.3090. sin(π/5) = √(10 − 2√5)/4. Pentagone sur le cercle trigonométrique, sommets images de 0, 2π/5, 4π/5, 6π/5, 8π/5 :
  cos(4π/5) = −(1 + √5)/4 ; la somme des cinq abscisses est nulle ; côté 2 sin(π/5) = √(10 − 2√5)/2 ≈ 1.1756. Construction à la règle et au compas : K(−1/2 ; 0),
  J(0 ; 1), KJ = √5/2 ; le cercle de centre K passant par J coupe la demi-droite [OI) en P d'abscisse (√5 − 1)/2 = 2cos(2π/5) ; la médiatrice de [OP] coupe le cercle
  aux points images de 2π/5 et −2π/5. Figure : le pentagone avec les diagonales issues de A et la bissectrice (F).

## Fiche « Fonctions trigonométriques · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers la Terminale » (P01), S2 « Au-delà du programme » (P02, P03).

- **S1 P01 « Pourquoi sin x est proche de x »** (A) — Observation à la calculatrice (radians) : sin 0.1 ≈ 0.09983. Cercle trigonométrique,
  0 < x < π/2, M image de x, T le point de la demi-droite [OM) d'abscisse 1. Aires : triangle OIM sin x/2, secteur x/2 (proportionnel à l'angle),
  triangle OIT (sin x/cos x)/2 par Thalès. Donc sin x < x < sin x/cos x, puis cos x < sin x/x < 1. IM² = 2 − 2cos x et corde ≤ arc : cos x ≥ 1 − x²/2.
  Donc 1 − x²/2 ≤ sin x/x < 1 : l'erreur x − sin x est comprise entre 0 et x³/2 (à x = 0.1 : au plus 0.0005). x < 0 par symétrie
  (sin(−x) = −sin x). Le quotient sin x/x = (sin x − sin 0)/(x − 0) se rapproche de 1 : la fonction sinus est dérivable en 0, nombre dérivé 1, tangente y = x.
  (cos h − 1)/h est compris entre −h/2 et 0 pour h > 0 (l'inverse pour h < 0) : se rapproche de 0. Outil admis, énoncé clairement : sin(a + h) =
  sin a cos h + cos a sin h (contrôle demandé avec a = π/6, h = π/3). Taux de variation en a : sin a (cos h − 1)/h + cos a sin h/h, donc la dérivée de
  sinus est cosinus. Tangente à la courbe de sinus en π/3 : y = (1/2)(x − π/3) + √3/2. Applications : 1° = π/180 ≈ 0.017453 et sin 1° ≈
  0.017452 ; un objet de 1 m vu à 60 m sous un angle d'environ 1° (1/60 rad ≈ 0.95°) ; diamètre apparent de la Lune (3474 km à 384 400 km) ≈ 0.0090 rad ≈ 0.52°. En degrés, tout
  change : la dérivée porterait un facteur π/180, d'où le radian. Figure : cercle, M, T, secteur et triangles.
- **S2 P02 « Les formules d'addition »** — Preuve par les distances, sans produit scalaire : M(cos a ; sin a), N(cos b ; sin b),
  MN² = 2 − 2(cos a cos b + sin a sin b). Une rotation de centre O amène N sur I et M sur l'image de a − b (expliqué, distances
  conservées) : MN² = 2 − 2cos(a − b). D'où cos(a − b) = cos a cos b + sin a sin b. b remplacé par −b : cos(a + b). sin t = cos(π/2 − t) :
  sin(a + b) = sin a cos b + cos a sin b, puis sin(a − b). Valeurs : 7π/12 = π/3 + π/4 : cos = (√2 − √6)/4, sin = (√6 + √2)/4. Piège :
  cos(a + b) ≠ cos a + cos b (contre-exemple à donner). Duplication : cos 2a = 2cos² a − 1 = 1 − 2sin² a, sin 2a = 2 sin a cos a. Applications :
  cos x + sin x = √2 cos(x − π/4), maximum √2 ; portée d'un ballon frappé à la vitesse v avec l'angle α, sans frottement (formule donnée) : 2v² sin α cos α/g = v² sin(2α)/g,
  maximale pour α = π/4, égale pour α et π/2 − α ; v = 20 m/s, g = 9.81 : 40.8 m à 45°, 35.3 m à 30° et à 60°. cos 3a = 4cos³ a − 3cos a, donc c = cos(π/9) vérifie
  8c³ − 6c − 1 = 0 (trisection de l'angle de 60° : on démontre, admis, que la règle et le compas ne suffisent pas). Figure : cercle, M, N, corde ; et la corde tournée.
- **S2 P03 « Approcher le sinus par un polynôme »** — Admis, expliqué dans l'énoncé (x en radians) : sinus a pour dérivée cosinus, cosinus a pour dérivée
  −sinus. Entraînement : dériver x − sin x, cos x + x². Principe : si f(0) = 0 et f′ ≥ 0 sur [0 ; +∞[, alors f ≥ 0 sur [0 ; +∞[. Escalier, pour x ≥ 0 : sin x ≤ x (f′ = 1 − cos x) ;
  cos x ≥ 1 − x²/2 ; sin x ≥ x − x³/6 ; cos x ≤ 1 − x²/2 + x⁴/24 ; sin x ≤ x − x³/6 + x⁵/120. sin 0.5 entre 0.479166 et 0.479428 ; 10° = π/18 : x − x³/6 ≈ 0.173647, erreur au
  plus x⁵/120 < 1.4 × 10⁻⁶. Suite des termes : t_0 = x, t_{k+1} = −t_k × x²/((2k + 2)(2k + 3)). Admis : pour 0 ≤ x ≤ 1, l'erreur est au plus la valeur absolue du premier terme
  négligé. Python `sinus(x, n)` (n termes) à compléter. Pour sin 1 à 10⁻⁶ près, 5 termes suffisent (premier négligé 1/11! ≈ 2.5 × 10⁻⁸ ; avec 4, 1/9! ≈ 2.8 × 10⁻⁶ ne le
  garantit pas) : 305353/362880 ≈ 0.841471. Se ramener à [0 ; π/2] pour un grand angle : sin 2 = sin(π − 2). L'école du Kerala, en Inde, connaissait ces
  sommes avant l'Europe (une phrase). Figure (`courbe`) : sinus, x, x − x³/6, x − x³/6 + x⁵/120.
