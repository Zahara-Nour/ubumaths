# Plan des exercices (mathématiques fixées)

(A) = variante autonome demandée en plus de la guidée. Résultats à vérifier par le calcul ; signaler toute erreur.

## Fiche « Suites · Grands classiques » → `classiques/`

Catégorie `application`. S1 « Un prix, une dépense » (C01, C03), S2 « Des populations en mouvement » (C02, C04).

- **C01 « Le marché en toile d'araignée »** (A) — Des maraîchers décident au printemps de la quantité à planter d'après le prix de
  l'**année précédente** ; toute la récolte est vendue, et le prix s'ajuste à la demande. p_n : prix d'une caisse, en euros, l'année n.
  Quantités en milliers de caisses : demandée 120 − 5p_n, offerte 4p_{n−1} + 12. Donc 120 − 5p_{n+1} = 4p_n + 12, soit
  p_{n+1} = −0.8p_n + 21.6 ; p_0 = 2. Premiers termes : 20 ; 5.6 ; 17.12 ; 7.904. Ni croissante ni décroissante. Suite constante solution :
  12 = prix d'équilibre, où l'offre et la demande valent toutes deux 60. Escalier (bloc `courbe`, droites y = −0.8x + 21.6 et y = x) : énoncé =
  les deux droites seules, à compléter ; corrigé = la « toile » tracée, qui s'enroule vers le point (12 ; 12). v_n = p_n − 12, géométrique de
  raison −0.8, v_0 = −10 ; p_n = 12 − 10 × (−0.8)ⁿ. Limite : −10 × 0.8ⁿ ≤ v_n ≤ 10 × 0.8ⁿ (distinguer n pair, n impair), gendarmes : 12.
  Écart ≤ 0.10 € pour toujours à partir de n = 21 (0.8²⁰ ≈ 0.0115, 0.8²¹ ≈ 0.0092), par programme.
  Producteurs plus réactifs : offre 6p_{n−1} − 12, même équilibre 12 ; p_{n+1} = −1.2p_n + 26.4 ; p_0 = 11, tout près de l'équilibre ;
  p_n = 12 − (−1.2)ⁿ : 13.2 ; 10.56 ; 13.728 ; l'écart 1.2ⁿ devient aussi grand qu'on veut ; prix négatif en n = 14 (≈ −0.84) : le modèle
  n'a plus de sens avant. Offre 5p_{n−1} : p_{n+1} = 24 − p_n, le prix alterne sans fin (2, 22, 2, …). Conclusion : le prix se
  stabilise quand l'offre réagit moins que la demande (4 < 5 < 6).
- **C03 « Le multiplicateur de Keynes »** (A) — L'État dépense 10 milliards d'euros en travaux. Ceux qui reçoivent cet argent en
  dépensent 80 % dans le pays, ce qui devient le revenu d'autres personnes, et ainsi de suite. d_n = 10 × 0.8ⁿ (vague n, d_0 = 10).
  S_n = d_0 + … + d_n = 50(1 − 0.8ⁿ⁺¹) ; S_1 = 18, S_2 = 24.4, S_3 = 29.52. Démontrer la formule de la somme (multiplier par 0.8 et
  soustraire). Limite 50 : le revenu total créé vaut 5 fois la dépense, 5 est le multiplicateur. Premier n avec S_n ≥ 45 : n = 10
  (S_9 ≈ 44.63, S_10 ≈ 45.71), par programme. Où passent les 10 milliards ? À chaque vague 20 % est épargné : épargne totale
  0.2 × 50 = 10. Cas général : part dépensée c, 0 < c < 1 : multiplicateur 1/(1 − c). c = 0.75 : 4, donc 40 milliards : 5 points d'épargne
  de plus font perdre 10 milliards. Multiplicateur 2 : c = 0.5. Plus réaliste : sur 100 € reçus, 25 € d'impôts ; sur les 75 € restants,
  80 % dépensés, soit 60 € ; un sixième de cette somme achète des produits étrangers, reste 50 € dépensés dans le pays : c = 0.5,
  multiplicateur 2. Critique du modèle en une ou deux phrases (il suppose qu'on puisse produire davantage, que les prix ne montent pas,
  que chacun dépense toujours la même part). Histoire : Keynes, 1936, une phrase. Ne pas donner de multiplicateur réel.
- **C02 « Ville et campagne : où s'arrête l'exode ? »** (A) — Région de 1 000 milliers d'habitants, total constant. Chaque année 8 % des ruraux
  partent en ville et 2 % des citadins partent à la campagne. r_n ruraux, v_n citadins, en milliers ; r_0 = 700, v_0 = 300. r_1 = 650,
  v_1 = 350. r_{n+1} = 0.92r_n + 0.02v_n = 0.9r_n + 20. Suite constante solution 200 ; r_n = 200 + 500 × 0.9ⁿ ; décroissante ; limite 200 ;
  v_n → 800. La ville devient majoritaire en n = 5 (r_5 = 495.245 ; r_4 = 528.05), par calcul. Ruraux ≤ 210 milliers : n = 38, par programme.
  Où s'arrête l'exode ? Il ne s'arrête pas : à l'équilibre 8 % de 200 = 16 et 2 % de 800 = 16 ; seize mille personnes partent dans
  chaque sens chaque année, les départs se compensent. Autre point de départ, r_0 = 50 : r_n = 200 − 150 × 0.9ⁿ, croissante, même limite.
  La région veut garder 400 milliers de ruraux à long terme, en agissant sur la part t des citadins qui s'installent à la campagne :
  l'équilibre exige 0.08 × 400 = t × 600, t = 4/75 ≈ 5.3 %. Vérifier : r_{n+1} = (0.92 − t)r_n + 1 000t, raison 13/15 entre 0 et 1, donc
  la limite est bien 400.
- **C04 « Lynx et lièvres »** (A) — Dans le Grand Nord canadien, les populations de lynx et de lièvres d'Amérique montent et descendent sur un
  cycle d'environ dix ans ; les registres de la Compagnie de la Baie d'Hudson en gardent la trace (une ou deux phrases). Modèle au mois :
  u_n lièvres (milliers), v_n lynx (centaines) ; u_0 = 40, v_0 = 10.
  u_{n+1} = u_n + 0.05u_n − 0.005 u_n × v_n ; v_{n+1} = v_n − 0.05v_n + 0.001 u_n × v_n. Interpréter chaque terme (le produit : plus il y a des
  deux, plus il y a de rencontres). Sans lynx : u géométrique, raison 1.05, double en 15 mois ; sans lièvres : v géométrique, raison 0.95, tend
  vers 0, moitié perdue en 14 mois. Termes : u_1 = 40, v_1 = 9.9 ; u_2 = 40.02, v_2 = 9.801. Équilibre (suites constantes, non nulles) :
  u = 50, v = 10. u_{n+1} − u_n = 0.005u_n(10 − v_n), v_{n+1} − v_n = 0.001v_n(u_n − 50) : tant que les termes sont positifs, les lièvres
  augmentent quand v_n < 10, les lynx quand u_n > 50 : raconter le cycle et expliquer le **retard** des lynx. Programme Python (deux listes ;
  affectation double, sinon v_{n+1} utilise le nouveau u). Lecture des valeurs calculées : maximums de lièvres aux mois 67, 193, 320 (≈ 62.5 ;
  64.9 ; 67.7), de lynx aux mois 95, 221, 348 (≈ 12.6 ; 13.1 ; 13.7) : cycle ≈ 126 mois, soit dix ans et demi ; retard 28 mois. Les sommets
  montent de cycle en cycle : cette suite ne s'approche pas de l'équilibre. Second modèle, nourriture des lièvres limitée :
  u_{n+1} = u_n + 0.05u_n(1 − u_n/100) − 0.005 u_n × v_n, v inchangé. Équilibre u = 50, v = 5 ; mêmes départs ; sommets de lièvres aux mois 122,
  310, 498 (≈ 57.7 ; 50.8 ; 50.1) : les oscillations s'amortissent ; à partir du mois 303, lièvres à moins de 1 et lynx à moins de 0.1 de
  l'équilibre (conjecture par le calcul, à présenter comme telle). Doubler la nourriture (200 au lieu de 100) : équilibre u = 50, v = 7.5 :
  ce sont les lynx qui en profitent, pas les lièvres. Si le bloc `courbe` accepte une liste de points lisible, tracer au corrigé u_n et v_n du
  premier modèle ; sinon un tableau de valeurs. L'élève sans ordinateur doit pouvoir faire la suite : donner un tableau de valeurs dans
  l'énoncé, après la question de programmation.

## Fiche « Suites · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers le supérieur » (« Towards higher education »).

- **P01 « Les chaînes de Markov »** (A) — Une phrase d'histoire : Andreï Markov, début du XXe siècle ; en 1913 il étudie la suite des voyelles et
  des consonnes dans Eugène Onéguine de Pouchkine. Notion à expliquer entièrement : états ; chaque passage ne dépend que de l'état
  présent ; graphe orienté pondéré (les flèches qui partent d'un état ont pour somme 1) ; matrice de transition = tableau, ligne = état de
  départ, colonne = état d'arrivée ; distribution = ligne de probabilités ; ligne × matrice = formule des probabilités totales écrite en
  tableau (exemple chiffré fait dans l'énoncé, sur des nombres qui ne servent pas ensuite) ; distribution invariante.
  1. **Deux états**, le temps qu'il fait (modèle) : sec → sec 0.8, sec → pluie 0.2, pluie → sec 0.4, pluie → pluie 0.6. Graphe et matrice.
     Aujourd'hui sec : s_0 = 1, s_1 = 0.8, s_2 = 0.72. s_{n+1} = 0.8s_n + 0.4(1 − s_n) = 0.4s_n + 0.4 ; suite constante 2/3 ;
     s_n = 2/3 + (1/3) × 0.4ⁿ → 2/3. Aujourd'hui pluie : s_n = 2/3 − (2/3) × 0.4ⁿ, même limite (0 ; 0.4 ; 0.56 ; 0.624) : la chaîne oublie son
     départ. Deux jours à l'avance : P² = (0.72 0.28 ; 0.56 0.44), ligne par ligne ; sens du 0.56 : sec dans deux jours sachant pluie aujourd'hui.
  2. **Trois états**, clients de trois opérateurs téléphoniques A, B, C, chaque année : A → (0.8 ; 0.1 ; 0.1), B → (0.2 ; 0.7 ; 0.1),
     C → (0.2 ; 0.2 ; 0.6). Départ (0.2 ; 0.3 ; 0.5), puis (0.32 ; 0.33 ; 0.35). a_{n+1} = 0.8a_n + 0.2(1 − a_n) = 0.6a_n + 0.2 ;
     c_{n+1} = 0.5c_n + 0.1. a_n = 0.5 − 0.3 × 0.6ⁿ, c_n = 0.2 + 0.3 × 0.5ⁿ, b_n = 1 − a_n − c_n = 0.3 + 0.3 × 0.6ⁿ − 0.3 × 0.5ⁿ. Limite
     (0.5 ; 0.3 ; 0.2) : vérifier qu'elle est invariante. Les parts de marché se figent, pas les clients : 20 % des clients de A partent chaque
     année, 0.2 × 0.5 = 0.1, et 0.2 × (0.3 + 0.2) = 0.1 arrivent.
  3. **Toujours une limite ?** Deux états échangés à chaque étape (probabilités 1) : la distribution (0.5 ; 0.5) est invariante, mais partant de
     (1 ; 0) on alterne (0 ; 1), (1 ; 0) : pas de limite.
  Le graphe se dessine en bloc `figure` ou `courbe` si le rendu est propre (deux états dans l'énoncé pour l'exemple de la notion) ; sinon le
  graphe se décrit par une liste de flèches. L'exemple de la notion prend d'autres nombres que les questions.
