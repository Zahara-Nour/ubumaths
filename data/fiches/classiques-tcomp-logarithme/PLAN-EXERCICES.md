# Plan des exercices (mathématiques fixées)

Une seule fiche, « Grands classiques » → `classiques/` (la liste validée n'a pas de « Pour aller plus loin » pour ce chapitre).
Catégorie `application`. S1 « Aux origines du logarithme » (C01), S2 « Le logarithme dans les sciences » (C02, C03).
Chaque exercice a une version guidée et une version autonome. Signaler toute erreur.

## C01 « Neper : changer les multiplications en additions »

Contexte (seuls faits à donner) : en 1614, l'Écossais John Napier, Neper en français, publie une table de logarithmes ; elle remplace les longues multiplications des
astronomes et des navigateurs par des additions.

1. L'idée. Tableau n = 0 … 10 et 2ⁿ (en deux tableaux de 6 colonnes au plus, ou vertical). a) 16 × 64 : numéros 4 et 6, somme 10, produit 1 024. b) Pourquoi : 2ⁿ × 2^p = 2^(n+p).
   c) Division 512 ÷ 32 : 9 − 5 = 4, 16. d) Défaut : 3 ou 5 ne sont pas dans la table.
2. Une table plus serrée. t₀ = 1, t_(n+1) = 1.001 t_n. a) t_(n+1) = t_n + t_n/1 000 : chaque terme s'obtient par un décalage de virgule et une addition. t_n = 1.001ⁿ.
   b) Avec ln, le premier n tel que t_n ≥ 2 : n ≥ ln 2/ln 1.001 ≈ 693.49 (ln 1.001 > 0) : n = 694. c) Extrait donné : t₆₉₃ ≈ 1.9990, t₆₉₄ ≈ 2.0010,
   t₁₀₉₉ ≈ 2.9995, t₁₁₀₀ ≈ 3.0025, t₁₇₉₁ ≈ 5.9901, t₁₇₉₂ ≈ 5.9961, t₁₇₉₃ ≈ 6.0021. Numéros les plus proches de 2 et de 3 : 693 et 1 099 (écarts 0.0010 et 0.0005 ; pour 2, comparer
   2 − t₆₉₃ ≈ 0.00099 et t₆₉₄ − 2 ≈ 0.00101 : donner t₆₉₃ ≈ 1.99901 et t₆₉₄ ≈ 2.00101 à cinq décimales, et tout l'extrait de même : 2.99952, 3.00252, 5.99008, 5.99607, 6.00207).
   Somme 1 792 : on lit 5.99607, proche de 6 (erreur relative inférieure à 0.1 %).
3. D'où vient ln ? Pour h > 0, table de raison 1 + h ; le numéro (réel) de x > 0 est n_h(x) = ln x/ln(1 + h). a) numéro(ab) = numéro(a) + numéro(b).
   b) Neper multiplie les numéros par un nombre fixe pour garder des valeurs commodes ; on prend ici h (ne pas l'attribuer à Neper : « on multiplie par h ») : L_h(x) = h ln x/ln(1 + h). Pour x = 2 :
   h = 0.1 : 0.7273 ; 0.01 : 0.6966 ; 0.001 : 0.6935. c) ln(1 + h)/h est un taux de variation de ln entre 1 et 1 + h ; limite ln′(1) = 1 ; donc L_h(2) tend vers ln 2 ≈ 0.6931, et L_h(x)
   vers ln x : le logarithme népérien est le « numéro » dans une table infiniment serrée.
4. Le logarithme de Neper lui-même. Ce n'est pas ln : dans la notation d'aujourd'hui, N(x) = 10⁷ ln(10⁷/x) pour 0 < x ≤ 10⁷. a) N(10⁷) = 0 ; N′(x) = −10⁷/x : décroissante ; limite +∞ en 0.
   b) N(ab) n'est pas N(a) + N(b) ; N(ab/10⁷) = N(a) + N(b). c) Proportion (a, b, c, d dans ]0 ; 10⁷]) : a/b = c/d ⇔ N(a) − N(b) = N(c) − N(d). d) ln concave : courbe sous sa tangente en 1 :
   ln X ≤ X − 1 pour X > 0. Avec X = 9 999 999/10⁷ puis X = 10⁷/9 999 999 : 1 ≤ N(9 999 999) ≤ 10⁷/9 999 999 ≈ 1.0000001. C'est l'encadrement par lequel Neper commence sa table.
5. Se servir d'une table. On donne ln 2 ≈ 0.69315, ln 3 ≈ 1.09861, ln 7 ≈ 1.94591. a) ln 84 = 2 ln 2 + ln 3 + ln 7 ≈ 4.43082. Pourquoi suffit-il de calculer les logarithmes des nombres premiers ? (produit de facteurs premiers.)
   b) √2 : ln √2 = (ln 2)/2 ≈ 0.34657. Table : ln 1.41 ≈ 0.34359 ; ln 1.42 ≈ 0.35066. Donc 1.41 < √2 < 1.42 (ln strictement croissante). c) Entre deux lignes de la table on
   remplace la courbe par la corde : 1.41 + 0.01 × (0.34657 − 0.34359)/(0.35066 − 0.34359) ≈ 1.4142. Une racine carrée est devenue une division par 2.
6. Y a-t-il d'autres fonctions qui changent les produits en sommes ? f dérivable sur ]0 ; +∞[ avec f(xy) = f(x) + f(y) pour tous x, y > 0. a) f(1) = 0. b) y fixé, dériver x ↦ f(xy) : y f′(xy) = f′(x) ; en x = 1, avec k = f′(1) : f′(y) = k/y.
   c) g(x) = f(x) − k ln x : g′ = 0, g constante, g(1) = 0 : f = k ln. Réciproquement ces fonctions conviennent. Il n'y a donc, à un facteur près, qu'un seul logarithme.

Pas de figure. Lettres : u non utilisée ; N et L déclarées si besoin. Autonome : la table 1.001 (numéros de 2 et 3, le produit 6) ; le lien avec ln quand h → 0 ; le logarithme de Neper
(définition donnée ; variations, proportions, encadrement de N(9 999 999)) ; √2 par la table ; les seules fonctions (indication : dériver x ↦ f(xy) à y fixé).

## C02 « La fusée de Tsiolkovski »

Contexte (seul fait à donner) : en 1903, le Russe Constantin Tsiolkovski publie la formule qui donne la vitesse gagnée par une fusée. Données simplifiées (le dire).
Une fusée au repos dans l'espace, loin de tout astre, de masse m₀ (propergol compris), éjecte des gaz à la vitesse w par rapport à elle. Quand sa masse n'est plus que m, elle a gagné la vitesse
v = w ln(m₀/m) (km/s) ; pesanteur et frottement de l'air négligés. R = m₀/m₁ : rapport de la masse au départ à la masse à l'arrêt des moteurs. Le propergol est ce que la fusée brûle et éjecte.

1. La formule, avec w = 3. a) v pour R = 2, 4, 8 : 2.08 ; 4.16 ; 6.24 km/s. Doubler R ajoute toujours 3 ln 2 ≈ 2.08. b) La fusée peut-elle aller plus vite que ses gaz ? v > w ⇔ R > e ≈ 2.72. c) m₀ fixée, m₀ = 100 tonnes :
   v(m) = 3 ln(100/m), v′(m) = −3/m : brûler une tonne fait gagner environ 0.03 km/s à 100 t, 0.3 km/s à 10 t : le propergol est plus efficace à la fin, quand la fusée est légère.
2. Aller en orbite. Pour une orbite basse, on compte 9.4 km/s à fournir (pesanteur et air compris). a) R = e^(9.4/3) ≈ 22.95. b) Part du propergol dans la masse au départ :
   1 − 1/R ≈ 95.6 %. c) Chaque km/s de plus multiplie R par e^(1/3) ≈ 1.40. d) Avec de l'hydrogène, w = 4.4 : R ≈ 8.47, part 88.2 %.
3. Un seul étage ne suffit pas. Il faut aussi des réservoirs et des moteurs : la structure. Hypothèse : 1 tonne de structure pour 9 tonnes de propergol. Charge utile c > 0, structure s > 0 (tonnes) :
   m₀ = c + 10s, m₁ = c + s. a) R(s) = (c + 10s)/(c + s) = 10 − 9c/(c + s). b) R croissante (R′ = 9c/(c + s)²), limite 10 en +∞, R < 10. c) avec w = 3 : v < 3 ln 10 ≈ 6.91 < 9.4 : impossible, si
   grosse que soit la fusée. d) Vitesse d'éjection minimale : w > 9.4/ln 10 ≈ 4.08.
4. Deux étages (w = 3). Premier étage vidé, on le largue ; le second continue. Les vitesses s'ajoutent : v = 3 ln R₁ + 3 ln R₂ = 3 ln(R₁R₂). a) Un étage qui porte la charge c avec le rapport R
   (1 < R < 10) : s = (R − 1)c/(10 − R), masse au départ 9R/(10 − R) × c. b) R₁ = R₂ : R² = e^(9.4/3), R = e^(4.7/3) ≈ 4.79 ; facteur ≈ 8.277 par étage ; la charge du premier étage est
   le second étage chargé : facteur total ≈ 68.5. Pour 10 tonnes en orbite : ≈ 685 tonnes au départ, charge utile 1.5 % de la masse. c) Trois étages égaux : R = e^(9.4/9) ≈ 2.84,
   facteur 3.573³ ≈ 45.6 : 456 tonnes. Quatre : R ≈ 2.19, facteur ≈ 40.4 : 404 tonnes : le gain devient faible.
5. Pourquoi partager également ? R₁ = eˣ, S = 9.4/3, R₂ = e^(S − x). Les deux rapports sont inférieurs à 10 : x dans I = ]S − ln 10 ; ln 10[ (≈ ]0.83 ; 2.30[). g(x) = ln(9eˣ/(10 − eˣ)) = ln 9 + x − ln(10 − eˣ) sur ]−∞ ; ln 10[. a) g′(x) = 10/(10 − eˣ) (positive), strictement croissante. b) h(x) = g(x) + g(S − x) : logarithme
   du facteur total ; h′(x) = g′(x) − g′(S − x) ; du signe de x − S/2. Minimum en S/2, soit R₁ = R₂. c) Contrôle : R₁ = 3 donne R₂ ≈ 7.65 et le facteur 113 au lieu de 68.5.

Figure : corrigé 3 seulement, courbe de R pour c = 1 (s de 0 à 40) avec l'asymptote y = 10 (la nommer) ; ou de v = 3 ln(R) avec y = 6.91 et y = 9.4 si elle est plus parlante. Lettres déclarées : v, g, h, R.
Autonome : formule et doublement ; la fusée à un étage (propergol 95.6 %, impossibilité avec la structure) ; deux étages égaux pour 10 tonnes ; montrer que le partage égal est le meilleur (g donnée).

## C03 « La loi de Weber et Fechner : la sensation et le stimulus »

Contexte (seuls faits à donner) : au XIXe siècle, Ernst Weber remarque que la plus petite différence perceptible entre deux poids n'est pas fixe : elle est proportionnelle au poids. Gustav Fechner en tire en 1860 une loi de la sensation.

1. Le seuil. On prend 5 % (valeur simplifiée, le dire) : à partir d'un poids de masse x, on remarque l'ajout s'il est d'au moins 0.05x. a) 100 g : 5 g ; 1 kg : 50 g. b) On ajoute 60 g à un sac de 2 kg : seuil 100 g, on ne remarque rien ; à 500 g :
   seuil 25 g, on le remarque.
2. L'échelle des sensations. m₀ = 100 g ; m_(n+1) est le plus petit poids que l'on distingue de m_n en plus lourd. a) m_n = 100 × 1.05ⁿ, géométrique. b) Plus petit n avec m_n ≥ 200 : ln 2/ln 1.05 ≈ 14.21, n = 15. c) Le numéro d'échelon de
   x ≥ 100, prolongé aux réels : E(x) = ln(x/100)/ln 1.05. De 100 à 200 g, et de 200 à 400 g, le même nombre 14.2 ; de 100 g à 1 kg : 47.2.
3. La loi de Fechner. a) E(100) = 0, E(1.05x) = E(x) + 1, E(ax) − E(x) ne dépend que de a : quand le stimulus est multiplié par un même nombre, la sensation augmente d'une même quantité. b) E′(x) = 1/(x ln 1.05), E″ < 0 : croissante, concave : la même quantité ajoutée
   se remarque de moins en moins. c) E′(100) ≈ 0.205 et E′(1 000) ≈ 0.0205 par gramme : dix fois moins. d) Pour atteindre l'échelon 60 : x = 100 × 1.05⁶⁰ = 100 e^(60 ln 1.05) ≈ 1 868 g.
4. L'éclat des étoiles. Dans l'Antiquité, on rangeait les étoiles visibles à l'œil nu en six classes, de la magnitude 1 (les plus brillantes) à 6 (à peine visibles) : une échelle de sensations. Définition moderne : éclat x > 0 (énergie lumineuse reçue), x₀ éclat d'une étoile de magnitude 0,
   M(x) = −(5/ln 100) ln(x/x₀). a) Éclat divisé par 100 : + 5. Le signe − : plus l'astre brille, plus sa magnitude est petite. b) Une magnitude de moins : éclat multiplié par e^(ln(100)/5) ≈ 2.51. c) Sirius −1.46 ; étoile à peine visible 6 : rapport e^(7.46 ln(100)/5) ≈ 960 (963.8 : écrire ≈ 964).
   d) Soleil −26.7, pleine Lune −12.7 : rapport e^(14 ln(100)/5) = 100^2.8 ≈ 398 000, environ 400 000. e) Deux étoiles de magnitude 3 si proches que l'œil les confond : l'éclat double : 3 − 5 ln 2/ln 100 ≈ 2.25, pas 6.
5. Une loi discutée. Au XXe siècle, Stanley Stevens propose une autre loi : la sensation est F(x) = k xᵃ, avec xᵃ = e^(a ln x), k > 0, a > 0. a) Doubler x multiplie F par e^(a ln 2) = 2ᵃ : c'est le quotient, et non la différence, qui est constant. b) Données **fictives** (le dire) : stimulus 1, 2, 4, 8, 16 ;
   sensation notée par des volontaires 10 ; 13.2 ; 17.4 ; 23.0 ; 30.3. Différences 3.2 ; 4.2 ; 5.6 ; 7.3 : pas constantes, Fechner ne convient pas ; quotients 1.32 ; 1.32 ; 1.32 ; 1.32 : Stevens convient. c) k = 10 ; 2ᵃ ≈ 1.32, a ≈ ln 1.32/ln 2 ≈ 0.40. Prévision pour 32 : 40. d) ln F(x) = ln k + a ln x : fonction affine de ln x :
   en portant ln x en abscisse et ln F en ordonnée, les points sont alignés.

Figure : corrigé 3 seulement (courbe de E sur [100 ; 1 000], et les points d'abscisses 100, 200, 400, 800 : hauteurs régulièrement espacées). Lettres déclarées : E, M, F.
Attention : E n'est pas une espérance ici (la nommer « le niveau de sensation »).
Autonome : seuil et suite ; E (propriétés, concavité, interprétation) ; magnitudes (Sirius, Soleil et Lune, étoile double) ; choisir entre Fechner et Stevens sur les données fictives.
