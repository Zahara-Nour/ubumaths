# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats à vérifier par le calcul ; signaler toute erreur.

## Fiche « Grands classiques » → `classiques/`

Catégorie `application`. S1 « Prouver qu'un instant ou un lieu existe » (C01, C02, C03), S2 « Racines et points fixes » (C04, C05).

- **C01 « Le randonneur et le sentier »** (A) — Sentier de 15 km. Samedi : départ du bas à 8 h, arrivée au refuge à 18 h.
  Dimanche : départ du refuge à 8 h par le même sentier, arrivée en bas à 14 h, puis il y reste. t : heures écoulées depuis 8 h,
  sur [0 ; 10] ; m(t), d(t) : distance au bas du sentier, en km, mesurée le long du sentier, samedi et dimanche. m et d continues : dire
  pourquoi c'est raisonnable (pas de saut). m(0) = 0, m(10) = 15, d(0) = 15, d(10) = 0. h = m − d continue, h(0) = −15, h(10) = 15 : il existe
  un lieu du sentier où il passe à la même heure les deux jours. Image : deux randonneurs le même jour se croisent forcément.
  Modèle : m(t) = 0.45t² − 0.03t³ sur [0 ; 10] ; d(t) = 15 − 2.5t sur [0 ; 6], 0 sur [6 ; 10]. m(10) = 15 ; m'(t) = 0.09t(10 − t), m
  strictement croissante. Sur [0 ; 6], h strictement croissante, h(6) = 9.72 : solution unique α ; sur ]6 ; 10], h = m > 0, aucune.
  3.93 < α < 3.94 (h(3.93) ≈ −0.046, h(3.94) ≈ 0.0007), α ≈ 3.94, soit environ 11 h 56, à environ 5.2 km du bas (≈ 5.15).
  L'instant n'est pas toujours unique (deux pauses au même endroit qui se chevauchent), le lieu non plus (demi-tour le samedi).
  L'hypothèse des horaires : départ dimanche à 19 h, les deux trajets n'ont aucune heure commune, le raisonnement ne
  s'applique plus. Départ dimanche à 10 h, arrivée à 16 h, toujours vrai : h < 0 à 10 h (il n'est pas encore au refuge le
  samedi : préciser qu'il n'arrive au refuge qu'à 18 h), h > 0 à 16 h (il a quitté le bas : préciser qu'il n'y revient pas).
  Dernière question, m quelconque (continue, m(0) = 0, m(10) = 15) : existe-t-il 5 heures consécutives où il parcourt
  exactement 7.5 km (« s'élève de 7.5 km le long du sentier » : distance au bas) ? k(t) = m(t + 5) − m(t) sur [0 ; 5],
  k(0) + k(5) = 15, donc 7.5 est entre k(0) et k(5) : oui. Corrigé : ` ```courbe ` de m et d (modèle), point commun.
- **C02 « Deux points opposés de l'équateur »** (A) — Un point de l'équateur est repéré par un angle x en radians, x dans [0 ; 2π] ;
  T(x) sa température à un instant fixé ; T continue, T(0) = T(2π) (même point). Opposé de x, x dans [0 ; π] : x + π.
  g(x) = T(x + π) − T(x) sur [0 ; π] ; g(π) = T(2π) − T(π) = −g(0). Théorème : deux points opposés ont la même température.
  Exemple : T(x) = 26 + 3cos(x) + 2sin(2x) : g(x) = −6cos(x), nul sur [0 ; π] en π/2 seulement ; T(π/2) = T(3π/2) = 26.
  Peut-il y avoir plusieurs paires ? oui, T constante. Continuité indispensable : T = 20 sur [0 ; π[ et 30 sur [π ; 2π[, T(2π) = 20 :
  aucune paire opposée de même température. Quart de tour : T prolongée à ℝ par T(x + 2π) = T(x), toujours continue (dire pourquoi
  c'est naturel) ; q(x) = T(x + π/2) − T(x) ; q(0) + q(π/2) + q(π) + q(3π/2) = 0 ; les quatre nombres ne sont pas tous strictement positifs
  ni tous strictement négatifs ; donc q s'annule : deux points séparés d'un quart de tour ont la même température. Remarque
  finale : même preuve pour un tiers de tour, pour tout grand cercle, pour la pression. Figure d'énoncé : cercle, x et x + π.
- **C03 « La table bancale »** (A) — Table carrée, quatre pieds de même longueur ; bouts des pieds A, B, C, D (dans cet ordre),
  carré de centre O. On la tourne sur place autour de O ; vu de dessus, les pieds restent sur un cercle ; A en face de
  l'angle x, B : x + π/2, C : x + π, D : x + 3π/2. z(x) : hauteur du sol (cm) sous le point du cercle d'angle x, z continue sur ℝ,
  z(x + 2π) = z(x). Modèle : bosses petites, donc on admet que les pieds restent au-dessus de ces quatre points. Sol sous A et C :
  hauteur moyenne (z(x) + z(x + π))/2, celle du milieu ; de même B et D. La table est stable (quatre pieds au sol) si et seulement si
  ces deux moyennes sont égales : le faire justifier dans un sens (les diagonales d'un carré ont le même milieu), admettre l'autre.
  b(x) = z(x) + z(x + π) − z(x + π/2) − z(x + 3π/2). b(x + π/2) = −b(x). Donc b s'annule sur [0 ; π/2] : un quart de tour suffit.
  Exemple : z(x) = 2cos(2x) + cos(x). x = 0 : hauteurs 3, −2, 1, −2 ; b(0) = 8, bancale. b(x) = 8cos(2x), nul sur [0 ; π/2] en π/4 seulement.
  À π/4 : hauteurs √2/2, −√2/2, −√2/2, √2/2, sommes nulles : stable, mais pas horizontale. Limites : une marche (z non
  continue), le raisonnement ne s'applique plus. Table rectangulaire : pieds x, x + c, x + π, x + c + π, avec 0 < c < π ; après un tour d'angle c
  le signe ne s'inverse plus. s(x) = z(x) + z(x + π), s(x + π) = s(x), stable si s(x) = s(x + c). On admet que s atteint un
  maximum en un réel m. r(x) = s(x) − s(x + c) : r(m) ≥ 0, r(m − c) ≤ 0 ; donc r s'annule : une table rectangulaire se cale aussi.
  Figure d'énoncé : vue de dessus, cercle, carré ABCD, angle x.
- **C04 « Tout polynôme de degré impair a une racine »** (A) — Degré 3 d'abord : P(x) = x³ + ax² + bx + c ; factoriser x³, limites −∞ et +∞ ;
  il existe u et v, u < v, avec P(u) < 0 < P(v) (dire comment la définition de la limite les donne) ; théorème sur [u ; v]. Cas général : n impair,
  coefficient dominant 1 (sinon diviser par lui : mêmes racines). Où sert « impair » ? xⁿ → −∞ en −∞. Degré pair : x² + 1 n'a pas de
  racine ; mais n pair, coefficient dominant 1, P(0) < 0 : au moins deux racines, une de chaque signe. Exemple : P(x) = x⁵ − 3x² + 1. P(−1) = −3,
  P(0) = 1, P(1) = −1, P(2) = 21 : au moins trois racines. P'(x) = x(5x³ − 6) ; 5x³ = 6 a une unique solution β, 1 < β < 2 ; P croissante sur
  ]−∞ ; 0], décroissante sur [0 ; β], croissante ensuite ; P(β) < P(1) < 0 ; exactement trois racines. Où chercher ? M = 1 + somme des valeurs
  absolues des autres coefficients : ici M = 5, P(−5) = −3199, P(5) = 3051. Preuve pour le degré 3 : M = 1 + |a| + |b| + |c| ≥ 1, si |x| = M alors
  |ax² + bx + c| ≤ (|a| + |b| + |c|)M² = (M − 1)M² < M³ ; donc P(M) > 0 et P(−M) < 0. Programme : dichotomie sur [−5 ; 5], précision 0.001 :
  14 étapes, −0.5615234375 et −0.5609130859375 ; il ne donne qu'UNE racine, la négative (0 est le premier milieu, P(0) > 0).
  Racines ≈ −0.561, 0.599, 1.348. Autonome : preuve générale directement, degré pair, exemple, et M en degré n.
- **C05 « Une fonction continue de [0 ; 1] dans [0 ; 1] a un point fixe »** (A) — Titre français affiché : voir `plan.json`. Mise en scène :
  un ruban gradué de 0 à 1, froissé puis posé sur un ruban identique resté à plat, sans dépasser ; f(x) : graduation du ruban plat
  sous le point x. Un point est exactement au-dessus de sa propre graduation. Point fixe : f(c) = c. g(x) = f(x) − x ; g(0) = f(0) ≥ 0,
  g(1) = f(1) − 1 ≤ 0 ; théorème. Lecture graphique : la courbe rencontre la droite y = x (` ```courbe ` au corrigé). Hypothèses : non continue,
  f(x) = x + 1/2 sur [0 ; 1/2[ et x − 1/2 sur [1/2 ; 1], aucun point fixe ; intervalle ouvert, x² sur ]0 ; 1[ ; sur ℝ, x + 1. Unicité si f est
  décroissante (g strictement décroissante). Exemple cos (continue sur ℝ, admis) : pour 0 ≤ x ≤ 1, comme 1 < π/2, 0 ≤ cos(x) ≤ 1 et
  cos décroissante (lecture du cercle) ; point fixe unique c, 0.73 < c < 0.74 (cos(0.73) − 0.73 ≈ 0.0152 ; cos(0.74) − 0.74 ≈ −0.0015), c ≈ 0.739.
  Touche cos en boucle : u_0 = 0, u_{n+1} = cos(u_n) : 1, 0.5403, 0.8576, 0.6543, 0.7935… ; tous dans [0 ; 1] (récurrence) ; si la suite
  converge, sa limite est c (image d'une suite convergente par une fonction continue, unicité) ; on observe la convergence avec un
  programme, on ne la démontre pas : premier rang où |u_n − c| ≤ 10⁻⁶ (c ≈ 0.7390851332) : 33. Dernière question : f continue sur [0 ; 1], à
  valeurs dans ℝ, qui prend les valeurs 0 et 1 : f(a) = 0, f(b) = 1, donc g(a) = −a ≤ 0, g(b) = 1 − b ≥ 0 : encore un point fixe.

## Fiche « Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers le supérieur » (« Towards higher education »), S2 « Au-delà du programme »
(« Beyond the syllabus »).

- **S1 P01 « Démontrer le théorème des valeurs intermédiaires par dichotomie »** (A) — En Terminale il est admis. Essai :
  f(x) = x³ − 2 sur [1 ; 2] ; quatre étapes : [1 ; 3/2], [5/4 ; 3/2], [5/4 ; 11/8], [5/4 ; 21/16] (f(3/2) = 1.375, f(5/4) = −0.046875,
  f(11/8) ≈ 0.600, f(21/16) ≈ 0.261). Cas général : a < b, f continue sur [a ; b], f(a) ≤ 0 ≤ f(b). a_0 = a, b_0 = b,
  m_n = (a_n + b_n)/2 ; si f(m_n) ≤ 0 : a_{n+1} = m_n, b_{n+1} = b_n ; sinon a_{n+1} = a_n, b_{n+1} = m_n. Récurrence : a_n ≤ b_n, f(a_n) ≤ 0 ≤ f(b_n),
  b_n − a_n = (b − a)/2ⁿ. (a_n) croissante majorée par b : converge vers c ; b_n = a_n + (b − a)/2ⁿ → c ; a ≤ c ≤ b. Continuité :
  f(a_n) → f(c), donc f(c) ≤ 0 ; f(b_n) → f(c), donc f(c) ≥ 0 ; f(c) = 0. Cas d'une valeur k entre f(a) et f(b) : f − k, ou k − f si
  f(a) > f(b). Où casse la preuve ? (1) Sans continuité : f = −1 sur [0 ; 1/3[, 1 sur [1/3 ; 1] : (a_n), (b_n) convergent vers 1/3, mais f(a_n) = −1
  (a_n < 1/3) ne tend pas vers f(1/3) = 1. (2) Avec les seuls rationnels : x² − 2 entre 1 et 2, tous les a_n, b_n sont rationnels, leur limite
  √2 ne l'est pas (admis) : c'est la convergence des suites croissantes majorées qui demande tous les réels. Ne pas citer
  « suites adjacentes ». Ne pas utiliser le théorème des valeurs intermédiaires dans la preuve.
- **S1 P02 « Les fonctions continues telles que f(x + y) = f(x) + f(y) »** (A) — Titre affiché : `plan.json`. (E) : pour tous réels x, y. Les fonctions
  x ↦ ax conviennent ; y en a-t-il d'autres ? f(0) = 0 ; f(−x) = −f(x) ; f(nx) = nf(x) par récurrence, n entier naturel ; a = f(1) ; f(n) = an ;
  f(p/q) = ap/q (q f(p/q) = f(p)), p entier relatif, q ≥ 1. Réel x : d_n = ⌊10ⁿx⌋/10ⁿ (partie entière expliquée : le plus grand entier
  inférieur ou égal ; ⌊y⌋ ≤ y < ⌊y⌋ + 1), x − 10⁻ⁿ < d_n ≤ x, d_n rationnel, d_n → x ; exemple √2 : 1, 1.4, 1.41, 1.414. Continuité : f(x) = lim ad_n = ax.
  Conclusion : exactement les fonctions linéaires. Continuité en 0 seulement suffit : f(x + h) − f(x) = f(h) → f(0) = 0, donc continue
  partout. Application : fonctions continues qui conservent les milieux, f((x + y)/2) = (f(x) + f(y))/2 : g = f − f(0) vérifie la même
  relation et g(0) = 0 ; y = 0 donne g(x/2) = g(x)/2 ; donc g(x + y) = g(x) + g(y) ; donc f(x) = ax + b ; réciproque. Autonome : plus f(x + y) = f(x) + f(y) + 2xy :
  f(x) − x² vérifie (E), donc f(x) = x² + ax. Phrase finale : sans la continuité, d'autres solutions existent, très irrégulières (admis).
- **S2 P03 « Une fonction discontinue partout »** — Fonction de Dirichlet : D(x) = 1 si x est rationnel, 0 sinon. Rappel : rationnel, irrationnel,
  √2 irrationnel (admis). D(1/3), D(√2), D(0.75), D(1 + √2) (irrationnel, à justifier par l'absurde). On ne peut pas la tracer. Outil donné : si f est
  continue en c et u_n → c, alors f(u_n) → f(c) ; donc une suite u_n → c avec f(u_n) qui ne tend pas vers f(c) prouve que f n'est pas
  continue en c. En r rationnel : u_n = r + √2/n, n ≥ 1, irrationnel (absurde : √2 = n(u_n − r)), D(u_n) = 0, D(r) = 1. En x irrationnel : troncatures
  décimales d_n = ⌊10ⁿx⌋/10ⁿ (partie entière expliquée), rationnelles, D(d_n) = 1, D(x) = 0. Donc D n'est continue nulle part. Tout rationnel
  T > 0 est une période de D (x + T rationnel si et seulement si x rationnel) : pas de plus petite période. Puis f(x) = xD(x) : |f(x)| ≤ |x|, continue en 0 ;
  nulle part ailleurs (mêmes suites : f(u_n) = 0 et f(r) = r ≠ 0 ; f(d_n) = d_n → x ≠ 0 et f(x) = 0). Enfin g(x) = x²D(x) : (g(h) − g(0))/h = hD(h) → 0,
  dérivable en 0, g'(0) = 0 ; ailleurs pas continue (mêmes suites), donc pas dérivable : dérivable en un seul point. Une phrase : exemple
  donné par Dirichlet en 1829 ; il oblige à définir la continuité par les limites, pas par « le tracé sans lever le crayon ».
