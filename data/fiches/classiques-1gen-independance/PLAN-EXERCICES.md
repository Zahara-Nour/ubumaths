# Plan des exercices (mathématiques fixées)

Deux fiches : « Grands classiques » → `classiques/` (catégorie `application` ; S1 « Jouer et recommencer » : C01, C02 ; S2 « Compter sur l'indépendance » : C03, C04) et
« Pour aller plus loin » → `plus-loin/` (catégorie `recherche` ; une section « Au-delà du programme » : P01). Chaque exercice a une version guidée et une version autonome. Signaler toute erreur.

## C01 « Le lièvre et la tortue »

Contexte : un jeu inspiré de la fable de La Fontaine. La piste a n cases. On lance un dé équilibré : si le 6 sort, le lièvre bondit jusqu'à l'arrivée et gagne ; sinon, la tortue avance d'une case. La tortue gagne si elle parcourt les n cases
avant qu'un 6 sorte. On relance jusqu'à la victoire. Lancers indépendants. L : « le lièvre gagne », T : « la tortue gagne ».

1. Découvrir, piste de 4 cases. a) Qui gagne avec les lancers 3, 5, 1, 6 ? (le lièvre, au 4e lancer) et avec 2, 2, 4, 5 ? (la tortue.) b) En combien de lancers, au plus, la partie se termine-t-elle ? 4. c) Avant tout calcul, qui semble avantagé ? (réponse libre)
2. Une piste de 2 cases. a) Arbre (il s'arrête quand la partie est finie) : 6 (1/6) ; pas 6 (5/6) puis 6 (1/6) ou pas 6 (5/6). b) P(T) = 25/36, P(L) = 1/6 + 5/36 = 11/36.
3. La piste de 4 cases. a) P(T) = (5/6)⁴ = 625/1296 ≈ 0.482. b) P(L) = 671/1296 ≈ 0.518. Le lièvre est un peu avantagé. c) Piste de 3 cases : P(T) = 125/216 ≈ 0.579 : c'est la tortue.
4. Le dé a-t-il une mémoire ? Piste de 4 cases ; la tortue a déjà avancé de 3 cases (évènement A, « pas de 6 aux trois premiers lancers »). a) Un joueur dit : « Le 6 n'est pas sorti depuis trois lancers, il va sortir. » Qu'en penser ? Lancers indépendants : la probabilité d'un 6 au 4e lancer reste 1/6.
   b) Calculer P_A(T) = P(A ∩ T)/P(A) = (625/1296)/(125/216) = 5/6 (T est contenu dans A, donc P(A ∩ T) = P(T)). c) Comparer à P(T) ≈ 0.482 : A et T ne sont pas indépendants : la tortue est presque arrivée. Ne pas confondre : les lancers sont indépendants, A et T ne le sont pas.
5. Peut-on rendre le jeu équitable ? a) p(n) = (5/6)ⁿ : géométrique de raison 5/6, décroissante. Tableau n = 1 à 4 : 0.833, 0.694, 0.579, 0.482. Existe-t-il un n tel que le jeu soit équitable ? Non : on passe de 0.579 à 0.482 sans prendre 0.5. b) Piste de 4 cases avec un dé équilibré à dix faces, le lièvre gagne sur le 10 : 0.9⁴ = 0.6561 : la tortue est avantagée.
   (Si trop long, retirer 5 b) de la guidée.)

Autonome : 2 cases puis 4 cases ; « le 6 va sortir » avec P_A(T) ; équitable ? ; simulation à compléter : fonction `course(n)` qui renvoie "tortue" ou "lièvre" (`randint(1, 6)`), puis fréquence des victoires de la tortue sur 10 000 parties, à comparer à 0.482 ; dernière question :
le lièvre gagne sur 5 ou 6 : (2/3)ⁿ : 2/3, 4/9 : toujours pas de piste équitable ; avec une pièce et une seule case, oui (1/2).

## C02 « Pierre-feuille-ciseaux »

Contexte : pierre bat ciseaux, ciseaux battent feuille, feuille bat pierre ; même geste : égalité. Aucun fait historique. Léa et Max choisissent en même temps, sans se concerter : choix indépendants. G : « Léa gagne la manche », F : « Léa joue feuille », N : « égalité ».

1. Deux joueurs au hasard (chaque geste a la probabilité 1/3 pour chacun). a) Tableau 3 sur 3 des 9 issues, équiprobables (1/3 × 1/3 = 1/9). b) P(G) = P(N) = 1/3 (et Max gagne : 1/3).
   c) P(F) = 1/3, P(F ∩ G) = 1/9 = P(F) × P(G) : F et G sont indépendants : le geste de Léa ne change pas ses chances.
2. Max a une habitude : pierre avec la probabilité 1/2, feuille 1/4, ciseaux 1/4. Léa joue encore au hasard. a) Compléter un arbre (geste de Léa, puis geste de Max). b) P(G) = 1/3 × 1/4 (pierre bat ciseaux) + 1/3 × 1/2 (feuille bat pierre) + 1/3 × 1/4 (ciseaux battent feuille) = 1/3.
   c) P_F(G) = 1/2 ≠ 1/3 : F et G ne sont plus indépendants. Si Léa connaît l'habitude, elle joue toujours feuille et gagne une manche sur deux.
3. Trois manches indépendantes, tous deux au hasard ; succès : « Léa gagne la manche », p = 1/3. a) Arbre à 3 niveaux (G, et contraire). b) P(Léa gagne les trois) = 1/27 ; P(au moins une) = 1 − 8/27 = 19/27 ≈ 0.704. c) Exactement deux : 3 × 1/3 × 1/3 × 2/3 = 6/27 = 2/9.
4. On rejoue les égalités. a) Sachant qu'il n'y a pas égalité, Léa gagne avec la probabilité (1/3)/(2/3) = 1/2. b) On rejoue tant qu'il y a égalité ; quatre manches rejouées de suite et toutes à égalité : (1/3)⁴ = 1/81 : rare.

Autonome : 1 (F et G indépendants ?) ; 2 ; 3 (au moins une, exactement deux) ; variante à cinq gestes : chaque geste en bat deux et perd contre deux : 25 issues, égalité 5/25 = 1/5, Léa gagne 10/25 = 2/5 ; quatre égalités de suite : 1/625 au lieu de 1/81. À quoi sert d'ajouter deux gestes ? (moins d'égalités, jeu toujours équitable.)
Lettres déclarées : P si nécessaire selon l'usage des autres fiches de probabilités.

## C03 « Le singe dactylographe »

Contexte (seul fait) : en 1913, le mathématicien français Émile Borel imagine des singes tapant au hasard sur des machines à écrire : finiraient-ils par écrire un livre ? Modèle : clavier de 26 lettres, sans espace ni accent ; chaque frappe donne une lettre au hasard, les 26 équiprobables ; frappes indépendantes.

1. Un petit clavier : deux touches, A et B, trois frappes. a) Arbre. b) P(ABA) = 1/8 ; et AAA ? 1/8 aussi. c) Au moins un A : 7/8.
2. Les 26 lettres. a) Deux frappes : « LE » : 1/26² = 1/676. b) Quatre frappes : « MATH » : 1/26⁴ = 1/456 976 ≈ 2.2 × 10⁻⁶. c) « XQZK » est-il plus probable que « MATH » ? Non : même probabilité. On remarque « MATH » parce qu'il a un sens pour nous.
3. Recommencer. Le singe tape des essais de 4 lettres, indépendants. p = 1/456 976. Rappel : on multiplie le long du chemin. a) Expliquer pourquoi la probabilité de ne jamais écrire MATH en n essais est (1 − p)ⁿ. b) n = 1 000 000 : (1 − p)ⁿ ≈ 0.112, donc MATH au moins une fois : ≈ 0.888. c) À un essai par seconde, combien de jours ? 1 000 000/86 400 ≈ 11.6 jours.
4. Presque sûr. a) À la calculatrice : n = 316 752 : probabilité d'avoir écrit MATH ≈ 0.500 (premier n à dépasser 0.5) ; n = 3 000 000 : 1 − ≈ 0.0014 → 0.9986. Compléter un tableau n = 100 000 (0.197), 1 000 000 (0.888), 3 000 000 (0.999), 5 000 000 (≈ 0.99998). b) La suite (1 − p)ⁿ est géométrique, de raison entre 0 et 1 : elle décroît et se rapproche de 0 : en insistant assez, on est presque sûr de réussir, sans jamais en être certain.
5. Et une phrase entière ? « RIENNESERTDECOURIRILFAUTPARTIRAPOINT » (La Fontaine) : 36 lettres. a) Probabilité en un essai : 1/26³⁶ ; 26³⁶ ≈ 8.7 × 10⁵⁰. b) Un milliard de singes, chacun un milliard d'essais par seconde, depuis le début de l'Univers (environ 4.4 × 10¹⁷ s) : 4.4 × 10³⁵ essais.
   c) On admet : la probabilité d'au moins un succès en n essais ne dépasse pas n × p. Ici environ 5 × 10⁻¹⁶. Conclusion de Borel : possible en théorie, cela n'arrive jamais en pratique.
   (Remarque au corrigé : la calculatrice affiche 1 pour 1 − 1/26³⁶ ; c'est pour cela que l'on passe par n × p.)

Autonome : « MATH » en un essai, et « XQZK » ; un million d'essais, durée ; combien d'essais pour une chance sur deux (316 752, par essais à la calculatrice), pour 99 % (2 104 450) ; la phrase entière et l'âge de l'Univers. Lettres déclarées : aucune sauf besoin.

## C04 « Deux moteurs valent-ils mieux qu'un ? »

Contexte : un drone de livraison (imaginaire). Pendant une mission, chaque moteur tombe en panne avec la probabilité p. On suppose d'abord les pannes indépendantes. Données inventées, le dire. Pas d'avion avec des passagers.

1. Deux moteurs, p = 0.1 (un prototype). M₁, M₂ : « le moteur 1, 2 tombe en panne ». a) Arbre. b) Modèle X : un seul moteur suffit pour voler ; il tombe si les deux sont en panne : 0.01. c) Modèle Y : les deux moteurs sont nécessaires ; il tombe si l'un au moins est en panne : 1 − 0.9² = 0.19. Pire qu'un seul moteur (0.1) !
2. Quatre moteurs, p = 0.1 ; il en faut au moins deux en marche (modèle Z). Il tombe si trois ou quatre sont en panne. a) Les quatre : 0.1⁴ = 0.0001. b) Exactement trois : 4 chemins (celui qui marche est le 1er, 2e, 3e ou 4e) × 0.1³ × 0.9 = 0.0036. c) Total 0.0037 : plus sûr que X (0.01).
3. Toujours mieux ? p quelconque, 0 < p < 1. X tombe avec la probabilité f(p) = p² ; Z avec g(p) = 4p³(1 − p) + p⁴. a) p = 0.4 : f = 0.16, g = 0.1792 : Z est moins sûr ! b) Vérifier que f(p) − g(p) = p²(1 − p)(1 − 3p). c) En déduire pour quels p le modèle Z est plus sûr : p < 1/3 ; égalité à 1/3 ; X plus sûr si p > 1/3. (Signe de 1 − 3p seul : p² et 1 − p positifs.)
4. L'hypothèse d'indépendance. De bons moteurs : p = 0.001. a) Modèle X, pannes indépendantes : 0.000001, une mission sur un million. b) Mais avec la probabilité 0.0001 la batterie, commune aux deux moteurs, lâche (évènement B) : les deux s'arrêtent. Sinon, pannes indépendantes comme avant. Arbre : P(chute) = 0.0001 + 0.9999 × 0.000001 = 0.0001009999 ≈ 0.000101 : environ cent fois plus que promis.
   c) M₁ et M₂ sont-ils encore indépendants (une panne : le moteur s'arrête, quelle que soit la cause) ? P(M₁) = 0.0001 + 0.9999 × 0.001 = 0.0010999 ; P(M₁) × P(M₂) ≈ 0.0000012 ; P(M₁ ∩ M₂) ≈ 0.000101 : non. Conclusion : deux moteurs valent mieux qu'un si un seul suffit et si leurs pannes n'ont pas de cause commune ; avec la batterie commune, le risque est divisé par 11 environ (0.0010999 → 0.000101) au lieu de 1000 ; ajouter encore des moteurs ne servirait presque à rien, il faut doubler aussi la batterie.

Autonome : X, Y et un seul moteur avec p = 0.1 ; Z ; comparaison pour p quelconque (la forme factorisée de f − g est donnée à vérifier) ; la batterie commune. Lettres déclarées : f, g (et P comme ci-dessus).

## P01 « Jouer au hasard, la meilleure stratégie ? » (Au-delà du programme)

Contexte (seul fait) : la théorie des jeux étudie les choix de joueurs dont le résultat dépend aussi des choix des autres ; en 1928, John von Neumann démontre qu'il existe une meilleure façon de jouer au hasard dans tout jeu fini à deux joueurs où l'un gagne ce que l'autre perd.
Situation : un penalty. En même temps, la tireuse choisit gauche ou droite, la gardienne aussi (côtés vus de la tireuse). Probabilité de but (données inventées) :

| | gardienne à gauche | gardienne à droite |
| tir à gauche | 0.6 | 0.9 |
| tir à droite | 0.9 | 0.7 |

Mots expliqués dans l'énoncé : **stratégie pure** (toujours le même choix), **stratégie mixte** (choisir au hasard, avec des probabilités fixées), **garantie** d'une stratégie (la probabilité de but contre la gardienne qui s'y adapte le mieux, donc la plus petite des deux) ; stratégie **prudente** : celle dont la garantie est la plus grande.

1. Toujours pareil. a) Toujours à droite : la gardienne l'apprend et plonge à droite : garantie 0.7. b) Toujours à gauche : 0.6. c) Et l'inverse : si la gardienne plonge toujours à droite, la tireuse tire à gauche : 0.9. Se laisser deviner coûte cher.
2. À pile ou face. Tir à gauche avec la probabilité 1/2, choix indépendant de celui de la gardienne. a) Arbre si la gardienne plonge à gauche : 0.5 × 0.6 + 0.5 × 0.9 = 0.75 ; à droite : 0.5 × 0.9 + 0.5 × 0.7 = 0.8. b) Garantie 0.75 : mieux que 0.7, en jouant sans aucune information.
3. Bien doser. Tir à gauche avec la probabilité x. a) Gardienne à gauche : f(x) = 0.6x + 0.9(1 − x) = 0.9 − 0.3x ; à droite : g(x) = 0.9x + 0.7(1 − x) = 0.7 + 0.2x. b) Tracer f et g sur [0 ; 1] ; repasser en couleur la garantie (la plus basse des deux). c) Elle est la plus grande au croisement : 0.9 − 0.3x = 0.7 + 0.2x, x = 0.4, garantie 0.78. (g croissante avant, f décroissante après.)
   Conclusion : tirer à gauche 40 % du temps, au hasard ; la gardienne ne peut plus rien faire : 0.78 où qu'elle plonge.
4. La gardienne. Elle plonge à gauche avec la probabilité y. Tir à gauche : 0.6y + 0.9(1 − y) = 0.9 − 0.3y ; à droite : 0.9y + 0.7(1 − y) = 0.7 + 0.2y. Elle veut rendre la plus **grande** des deux aussi petite que possible : y = 0.4, 0.78. Les deux trouvent la même valeur : aucune n'a intérêt à changer seule : c'est un **équilibre**.
5. Au hasard ne veut pas dire « en alternant ». Quatre tirs indépendants avec x = 0.4. a) P(GDGD) = 0.4² × 0.6² = 0.0576, de même DGDG ; les quatre tirs alternent : 0.1152. b) Une tireuse qui alterne toujours est devinée après le premier tir : qu'arrive-t-il ? La gardienne plonge du bon côté : but avec 0.6 ou 0.7. Pour tirer vraiment au hasard : par exemple regarder le chiffre des unités d'un chronomètre (0 à 3 : gauche).

Autonome : pure, pile ou face, meilleur dosage x et garantie ; la gardienne et l'équilibre ; quatre tirs alternés ; prolongement : la tireuse s'entraîne et le 0.7 devient 0.8 : g(x) = 0.8 + 0.1x, x = 0.25, garantie 0.825. Elle tire moins souvent à gauche mais **pas** jamais.
Figure du 3 : bloc `courbe` au corrigé (fenêtre 0 ≤ x ≤ 1, 0.5 ≤ y ≤ 1), deux droites de couleurs et de traits différents, garantie en trait épais si possible, point (0.4 ; 0.78). La lettre G désigne « gauche » dans les suites de tirs et g la fonction : si la confusion gêne, appeler les suites « gauche, droite, gauche, droite ».
