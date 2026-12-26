# Plan des exercices (mathématiques fixées)

Une seule fiche, « Grands classiques » → `classiques/` (la liste validée n'a pas de « Pour aller plus loin » pour ce chapitre).
Catégorie `application`. S1 « L'argent et le temps » (C01, C02), S2 « Le corps et la mémoire » (C03, C04).
Chaque exercice a une version guidée et une version autonome. Signaler toute erreur.

## C01 « 12 % par an, est-ce 1 % par mois ? »

Contexte : une banque **imaginaire** propose deux placements de 1 000 € : A, 1 % par mois ; B, 12 % par an. « C'est pareil », dit Tom : 12 × 1 = 12. Intérêts composés dans les deux cas (dire ce que c'est : chaque
intérêt s'ajoute au capital et rapporte à son tour). Taux élevés, choisis pour que l'écart se voie (le dire).

1. Est-ce pareil ? a) A après un an : 1 000 × 1.01¹² ≈ 1 126.83 €. b) Taux annuel de A : 12.68 % (à 0.01 près). c) Pourquoi plus de 12 % ? Les intérêts des premiers mois rapportent eux-mêmes des intérêts.
2. Le bon taux mensuel. Quel taux mensuel donne exactement 12 % par an ? a) c : coefficient multiplicateur mensuel ; justifier c¹² = 1.12, donc c = 1.12^(1/12). b) c ≈ 1.00949 : taux ≈ 0.95 % par mois. c) Contrôle : (1.12^(1/12))¹² = 1.12.
3. À tout moment. B, à la date x en années : f(x) = 1 000 × 1.12ˣ, x ≥ 0. a) f(0.5) ≈ 1 058.30 ; f(1.25) ≈ 1 152.19 (un an et trois mois). b) f(x + 1) = 1.12 f(x) : + 12 % sur n'importe quelle année, quelle que soit la date de départ. c) Sens de variation (1.12 > 1).
4. En ligne droite ? Tom préfère compter 120 € par an, donc 60 € pour six mois : g(x) = 1 000 + 120x. a) Tableau x = 0 ; 0.5 ; 1 ; 2 ; 3 ; 5 : f : 1 000 ; 1 058.30 ; 1 120 ; 1 254.40 ; 1 404.93 ; 1 762.34 ; g : 1 000 ; 1 060 ; 1 120 ; 1 240 ; 1 360 ; 1 600.
   b) Représenter f et g sur [0 ; 5]. (Courbes au corrigé.) c) Quand g dépasse-t-elle f ? Entre 0 et 1 an, d'après la courbe et le tableau (écart minuscule : 1.70 € à six mois) ; après un an, f est au-dessus et l'écart grandit.
5. Doubler. a) Premier nombre **entier** d'années pour que B dépasse 2 000 € : f(6) ≈ 1 973.82, f(7) ≈ 2 210.68 : 7 ans. b) Au mois près : 6 ans et 1 mois : 1 992.55 ; 6 ans et 2 mois : 2 011.46 : 6 ans et 2 mois.
6. Le piège de la moyenne. Un placement gagne 8 %, puis perd 5 %, puis gagne 12 %. a) Coefficient global 1.08 × 0.95 × 1.12 = 1.14912. b) Taux annuel moyen : 1.14912^(1/3) − 1 ≈ 4.74 %. c) Tom fait la moyenne (8 − 5 + 12)/3 = 5 % : cela donnerait 1.05³ ≈ 1.1576 > 1.1491 : faux.

Autonome : A contre B (taux annuel de A, taux mensuel équivalent à 12 %) ; une dette à 2 % par mois « soit 24 % par an » : 1.02¹² ≈ 1.2682, 26.82 % ; doublement de B au mois près ; taux moyen des trois ans ; f et g : pour six mois, puis pour cinq ans, qui donne le plus ?
Lettres déclarées : f, g.

## C02 « Manhattan acheté 24 dollars en 1626 »

Contexte (seuls faits à donner) : on raconte qu'en 1626 des colons néerlandais ont acheté l'île de Manhattan, où se trouve aujourd'hui le centre de New York, au peuple lenape contre des marchandises valant 24 dollars. L'histoire est en partie une légende :
rien ne dit que les Lenapes pensaient vendre leur terre pour toujours. Le marché du siècle ? Et si ces 24 dollars avaient été placés ?
On suppose un placement à intérêts composés, au taux annuel constant ; x : nombre d'années depuis 1626 ; f(x) = 24 × 1.06ˣ (6 % par an).

1. Les premières années. a) f(1) = 25.44 ; f(10) ≈ 42.98. b) f(100) ≈ 8 143 dollars. c) Avec des intérêts **simples** (6 % des 24 dollars de départ chaque année, soit 1.44 dollar), on aurait en 2026 : 24 + 400 × 1.44 = 600 dollars.
2. Quatre siècles. a) f(x + 100) = 1.06¹⁰⁰ × f(x), 1.06¹⁰⁰ ≈ 339.3 : chaque siècle multiplie par 339 environ, quel que soit le siècle. b) f(400) ≈ 3.18 × 10¹¹ : 318 milliards de dollars. c) Année du premier million : f(182) ≈ 968 007, f(183) ≈ 1 026 088 : 183 ans après, 1809. (Ce sont les nombres entiers d'années.)
3. Sans calculatrice. a) 1.06¹² ≈ 2.01 : le capital double à peu près tous les 12 ans. b) En 400 ans : environ 33 doublements (400/12 ≈ 33.3). c) 2¹⁰ ≈ 1 000, 2³³ = 2³⁰ × 2³ ≈ 8 × 10⁹ ; × 24 ≈ 1.9 × 10¹¹, environ 200 milliards : le bon ordre de grandeur (centaines de milliards).
4. Un petit point de plus. a) Même somme à 5 % : ≈ 7.18 × 10⁹ (7 milliards) ; à 7 % : ≈ 1.36 × 10¹³ (13 600 milliards). b) De 5 à 7 %, le résultat est multiplié par environ 1 900 (13 605.7/7.1768 ≈ 1 896 ; écrire « environ 1 900 »). Une petite différence de taux devient énorme sur une longue durée.
5. Qui a fait la bonne affaire ? Des économistes ont estimé que le terrain de Manhattan valait environ 1 700 milliards de dollars en 2014. On garde cette valeur pour 2026 (le dire : simplification). a) Coefficient a : 24 × a⁴⁰⁰ = 1.7 × 10¹², a = (1.7 × 10¹²/24)^(1/400) ≈ 1.0645 : environ 6.4 % par an
   (arrondi au dixième : 6.4451 → 6.4). b) Au-dessus de 6.4 % par an environ, le placement aurait gagné ; à 6 % le terrain l'emporte. c) Deux raisons de ne pas prendre ce calcul au sérieux : aucun placement n'a rapporté un taux fixe pendant 400 ans (guerres, faillites, crises) ; les prix ont beaucoup augmenté, impôts, et
   le terrain a rapporté des loyers. Accepter toute raison sensée.

Figure (corrigé 2 seulement) : courbe de f sur [0 ; 60], de 0 à 850 (f(60) ≈ 791.7), avec les points (12 ; f(12)), (24 ; f(24)), (36 ; ...), (48 ; ...) : chaque hauteur est à peu près le double de la précédente. La placer au corrigé 3 a).
Autonome : f(400) à 6 % et intérêts simples ; estimation de tête par les doublements ; 5 % contre 7 % ; taux moyen du terrain, conclusion critique.
Lettres déclarées : f, g.

## C03 « Le café du soir »

Contexte (faits) : la **demi-vie** de la caféine est le temps qu'il faut au corps pour en éliminer la moitié. Chez un adulte en bonne santé, elle est en moyenne de 4 heures environ, mais elle va de 2 à 8 heures selon les personnes. Modèle simplifié (le dire) : toute la caféine passe dans le corps dès qu'on boit.
Un grand café : 100 mg. Nina boit un grand café à 16 h ; sa demi-vie est de 4 heures. Q(t) : caféine restante (mg), t heures après 16 h. Pas de conseil de santé.

1. De demi-vie en demi-vie. a) À 20 h : 50 ; à minuit : 25 ; à 4 h : 12.5. b) « Au bout de deux demi-vies, il n'y a plus rien » : faux, 25 mg. c) u(n) après n demi-vies : u(n) = 100 × 0.5ⁿ, géométrique ; toujours > 0.
2. Entre deux. Q(t) = 100 × 0.5^(t/4). a) Q(2) = 100 × 0.5^(1/2) ≈ 70.7, et non 75 (milieu de 100 et 50) : la baisse n'est pas affine. b) Q(t) = 100 × (0.5^(1/4))ᵗ ; 0.5^(1/4) ≈ 0.841 : 15.9 % éliminés chaque heure. c) Pas 50/4 = 12.5 % : car chaque heure on élimine 15.9 % de **ce qui reste**.
3. L'heure du coucher. a) Représenter Q sur [0 ; 12] (points 0 : 100 ; 2 : 70.7 ; 4 : 50 ; 6 : 35.4 ; 8 : 25 ; 12 : 12.5). b) À 22 h (t = 6) : 35.4 mg. c) Nina a remarqué qu'elle dort mal au-dessus de 30 mg (valeur inventée). À partir de quelle heure est-elle au-dessous ? Q(6.9) ≈ 30.25, Q(7) ≈ 29.73 :
   entre 6.9 h et 7 h, un peu avant 23 h. Pour dormir à 22 h, dernier café 7 heures plus tôt : 15 h.
4. Trois cafés : 8 h, 12 h, 16 h (100 mg chacun ; les quantités s'ajoutent). a) Juste après chaque café : 100 ; 150 ; 175. b) À 22 h : 175 × 0.5^(6/4) ≈ 61.9 mg. c) Même résultat en ajoutant les trois cafés : 0.5^(14/4), 0.5^(10/4), 0.5^(6/4) : 8.8 + 17.7 + 35.4 = 61.9.
5. Chacun son café. À 22 h, un seul café à 16 h : demi-vie 2 h (Paul) : 12.5 mg ; 8 h (Rose) : ≈ 59.5 mg, presque autant que Nina avec trois cafés. a) Écrire les deux fonctions. b) Calculer. c) Représentation : trois courbes (énoncé ou corrigé : **corrigé**).

Prolongement (autonome seulement) : un café toutes les 4 heures, sans fin (modèle) : juste après : 100, 150, 175, 187.5, 193.75 : on reste au-dessous de 200 : si l'on a 200 − d avant, on a 200 − d/2 après : l'écart à 200 est divisé par 2 à chaque fois.
Autonome : Q et le taux horaire 15.9 % ; l'heure sous 30 mg ; Paul et Rose à 22 h ; le prolongement. Lettres déclarées : Q, u, P, R (P et R pour Paul et Rose ; dire que ce sont des fonctions).

## C04 « La courbe de l'oubli d'Ebbinghaus »

Contexte (faits) : en 1885, le psychologue allemand Hermann Ebbinghaus publie une expérience menée sur lui-même. Il apprend par cœur des listes de syllabes sans signification, puis les réapprend plus tard et mesure la part de travail **économisée** : 100 % s'il se souvient de tout, 0 % s'il doit tout recommencer.

| Temps écoulé | 20 min | 1 h | 1 jour | 2 jours | 6 jours | 31 jours |
| Travail économisé (%) | 58.2 | 44.2 | 33.7 | 27.8 | 25.4 | 21.1 |

1. Lire. a) Au bout d'une heure, plus de la moitié est perdue (55.8 points). b) Entre 6 et 31 jours : perte de 4.3 points seulement. c) Donc on oublie très vite, puis de plus en plus lentement.
2. Un modèle exponentiel ? On lit souvent que l'oubli est exponentiel. Essai : f(x) = 100 × aˣ, x en jours. a) f(1) = 33.7 donne a = 0.337. b) f(2) ≈ 11.4 ; f(6) ≈ 0.15. c) Mesures : 27.8 et 25.4 : le modèle ne convient pas.
3. Le taux d'oubli par jour. a) Du jour 1 au jour 2 : 27.8/33.7 ≈ 0.825 : − 17.5 %. b) Du jour 2 au jour 6 : taux moyen par jour : (25.4/27.8)^(1/4) ≈ 0.9777 : − 2.2 %. c) Du jour 6 au jour 31 : (21.1/25.4)^(1/25) ≈ 0.9926 : − 0.7 %.
   Un phénomène exponentiel aurait un taux constant : ici il diminue : l'oubli ralentit, il n'est pas exponentiel.
4. Réviser. Modèle simplifié, **inventé pour l'exercice** : après la leçon, Inès oublie 30 % par jour ; elle révise : elle remonte à 100 %, et son taux d'oubli est divisé par 2 (15 %, puis 7.5 %, puis 3.75 %). x : nombre de jours depuis la dernière révision. a) Sans révision, au bout de 7 jours : 0.7⁷ ≈ 8.2 %.
   b) Elle veut réviser dès qu'il reste 80 %. Après la leçon : 0.7ˣ = 0.8 : 0.7^0.6 ≈ 0.807, 0.7^0.7 ≈ 0.779 : au bout de 0.6 jour (dixième par défaut). Après la 1re révision : 0.85^1.3 ≈ 0.810, 0.85^1.4 ≈ 0.797 : 1.3 jour. Après la 2e : 0.925^2.8 ≈ 0.804, 0.925^2.9 ≈ 0.798 : 2.8 jours. Après la 3e : 0.9625^5.8 ≈ 0.801, 0.9625^5.9 ≈ 0.798 : 5.8 jours.
   c) Les durées : 0.6 ; 1.3 ; 2.8 ; 5.8 : elles doublent à peu près à chaque fois. D'où le conseil : espacer de plus en plus les révisions.
5. À quoi bon ? Trois révisions faites (question 4) ; une semaine après la dernière : 0.9625⁷ ≈ 76.5 %, contre 8.2 % une semaine après la leçon sans révision. Quelle limite a ce modèle ? (Il est inventé ; l'oubli réel ralentit tout seul, question 3 ; chacun oublie à son rythme.)

Figures : énoncé 1 : `courbe` avec `données:` (jours 1, 2, 6, 31) admise si elle est lisible et n'ôte rien à la question 1 ; corrigé 2 : f et les mesures sur [0 ; 7] ; corrigé 4 : la courbe en dents de scie (morceaux f, g, h, k) si le bloc le permet.
Autonome : le modèle f rejeté ; les trois taux moyens par jour et la conclusion ; les révisions (durées, régularité) ; critique. Lettres déclarées : f, g, h, k.
