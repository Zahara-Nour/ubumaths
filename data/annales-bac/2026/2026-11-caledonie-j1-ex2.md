*Les trois parties peuvent être traitées de façon indépendante.*

Un village organise une fête.

**Partie A**

Les organisateurs de la fête recherchent 3 personnes pour tenir la buvette.

15 villageois se portent volontaires pour cette mission.

1. Combien existe-t-il de manières de choisir les 3 personnes qui tiendront la buvette parmi les 15 villageois volontaires ?
2. Parmi les 15 villageois volontaires, il y a 5 hommes et 10 femmes.

   Les organisateurs souhaitent à présent que parmi les 3 personnes qui tiendront la buvette, il y ait 1 homme et 2 femmes.

   En respectant le souhait des organisateurs, combien existe-t-il de manières de choisir les 3 personnes qui tiendront la buvette parmi les 15 villageois volontaires ?

**Partie B**

Les participants à la fête peuvent habiter le village ou non, consommer une boisson ou non.

On dispose des informations suivantes :

- $20\,\%$ des participants à la fête habitent le village. Parmi eux, les trois quarts ont consommé une boisson ;
- la moitié des participants ont consommé une boisson.

On choisit au hasard un participant à la fête et on note les évènements suivants :

- $V$ : « le participant habite le village » ;
- $B$ : « le participant consomme une boisson ».

1. L'arbre pondéré ci-dessous représente la situation.

   Recopier cet arbre et compléter les pointillés.

   ```probtree
   V:...
     B:...
     \overline{B}:...
   \overline{V}:...
     B:\;
     \overline{B}:\;
   ```
2. Déterminer la probabilité que le participant habite le village et consomme une boisson.
3. On note $P_{\overline{V}}(B)$ la probabilité que le participant consomme une boisson sachant qu'il n'habite pas le village.

   Montrer que $P_{\overline{V}}(B)=\dfrac{7}{16}$.

**Partie C**

1. Le *jeu de l'anneau* consiste à lancer 5 fois un anneau en direction d'un piquet. À chaque fois que l'anneau tombe sur le piquet, on dit que le lancer est *réussi*.

   ```figure
   fenetre: -2.6 ; 2.6 ; -0.6 ; 3.3
   taille: petite
   description: Un piquet vertical planté dans un socle rond. Un anneau est posé au pied du piquet, deux autres sont en train de tomber autour de lui.
   ---
   socle = polygone(point(1.400, 0.000, visible=faux), point(1.369, 0.073, visible=faux), point(1.279, 0.142, visible=faux), point(1.133, 0.206, visible=faux), point(0.937, 0.260, visible=faux), point(0.700, 0.303, visible=faux), point(0.433, 0.333, visible=faux), point(0.146, 0.348, visible=faux), point(-0.146, 0.348, visible=faux), point(-0.433, 0.333, visible=faux), point(-0.700, 0.303, visible=faux), point(-0.937, 0.260, visible=faux), point(-1.133, 0.206, visible=faux), point(-1.279, 0.142, visible=faux), point(-1.369, 0.073, visible=faux), point(-1.400, 0.000, visible=faux), point(-1.369, -0.073, visible=faux), point(-1.279, -0.142, visible=faux), point(-1.133, -0.206, visible=faux), point(-0.937, -0.260, visible=faux), point(-0.700, -0.303, visible=faux), point(-0.433, -0.333, visible=faux), point(-0.146, -0.348, visible=faux), point(0.146, -0.348, visible=faux), point(0.433, -0.333, visible=faux), point(0.700, -0.303, visible=faux), point(0.937, -0.260, visible=faux), point(1.133, -0.206, visible=faux), point(1.279, -0.142, visible=faux), point(1.369, -0.073, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.6, epaisseur=1)
   piquet = polygone(point(-0.12, 0, visible=faux), point(0.12, 0, visible=faux), point(0.12, 3, visible=faux), point(-0.12, 3, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.9, epaisseur=0)
   a1 = polygone(point(1.000, 0.350, visible=faux), point(0.978, 0.402, visible=faux), point(0.914, 0.452, visible=faux), point(0.809, 0.497, visible=faux), point(0.669, 0.536, visible=faux), point(0.500, 0.567, visible=faux), point(0.309, 0.588, visible=faux), point(0.105, 0.599, visible=faux), point(-0.105, 0.599, visible=faux), point(-0.309, 0.588, visible=faux), point(-0.500, 0.567, visible=faux), point(-0.669, 0.536, visible=faux), point(-0.809, 0.497, visible=faux), point(-0.914, 0.452, visible=faux), point(-0.978, 0.402, visible=faux), point(-1.000, 0.350, visible=faux), point(-0.978, 0.298, visible=faux), point(-0.914, 0.248, visible=faux), point(-0.809, 0.203, visible=faux), point(-0.669, 0.164, visible=faux), point(-0.500, 0.133, visible=faux), point(-0.309, 0.112, visible=faux), point(-0.105, 0.101, visible=faux), point(0.105, 0.101, visible=faux), point(0.309, 0.112, visible=faux), point(0.500, 0.133, visible=faux), point(0.669, 0.164, visible=faux), point(0.809, 0.203, visible=faux), point(0.914, 0.248, visible=faux), point(0.978, 0.298, visible=faux), couleur="orange", epaisseur=2)
   a2 = polygone(point(1.100, 1.600, visible=faux), point(1.076, 1.652, visible=faux), point(1.005, 1.702, visible=faux), point(0.890, 1.747, visible=faux), point(0.736, 1.786, visible=faux), point(0.550, 1.817, visible=faux), point(0.340, 1.838, visible=faux), point(0.115, 1.849, visible=faux), point(-0.115, 1.849, visible=faux), point(-0.340, 1.838, visible=faux), point(-0.550, 1.817, visible=faux), point(-0.736, 1.786, visible=faux), point(-0.890, 1.747, visible=faux), point(-1.005, 1.702, visible=faux), point(-1.076, 1.652, visible=faux), point(-1.100, 1.600, visible=faux), point(-1.076, 1.548, visible=faux), point(-1.005, 1.498, visible=faux), point(-0.890, 1.453, visible=faux), point(-0.736, 1.414, visible=faux), point(-0.550, 1.383, visible=faux), point(-0.340, 1.362, visible=faux), point(-0.115, 1.351, visible=faux), point(0.115, 1.351, visible=faux), point(0.340, 1.362, visible=faux), point(0.550, 1.383, visible=faux), point(0.736, 1.414, visible=faux), point(0.890, 1.453, visible=faux), point(1.005, 1.498, visible=faux), point(1.076, 1.548, visible=faux), couleur="orange", epaisseur=2)
   a3 = polygone(point(1.063, 2.685, visible=faux), point(1.027, 2.723, visible=faux), point(0.947, 2.747, visible=faux), point(0.826, 2.755, visible=faux), point(0.669, 2.748, visible=faux), point(0.482, 2.726, visible=faux), point(0.274, 2.690, visible=faux), point(0.054, 2.641, visible=faux), point(-0.168, 2.582, visible=faux), point(-0.382, 2.514, visible=faux), point(-0.581, 2.442, visible=faux), point(-0.753, 2.367, visible=faux), point(-0.893, 2.295, visible=faux), point(-0.994, 2.226, visible=faux), point(-1.051, 2.166, visible=faux), point(-1.063, 2.115, visible=faux), point(-1.027, 2.077, visible=faux), point(-0.947, 2.053, visible=faux), point(-0.826, 2.045, visible=faux), point(-0.669, 2.052, visible=faux), point(-0.482, 2.074, visible=faux), point(-0.274, 2.110, visible=faux), point(-0.054, 2.159, visible=faux), point(0.168, 2.218, visible=faux), point(0.382, 2.286, visible=faux), point(0.581, 2.358, visible=faux), point(0.753, 2.433, visible=faux), point(0.893, 2.505, visible=faux), point(0.994, 2.574, visible=faux), point(1.051, 2.634, visible=faux), couleur="orange", epaisseur=2)
   ```

   On suppose que la probabilité qu'un lancer donné soit réussi est égale à $0{,}2$ et que les lancers sont indépendants les uns des autres.

   On note $N$ la variable aléatoire qui compte le nombre de lancers réussis.

   1. Donner la loi suivie par la variable aléatoire $N$ et donner ses paramètres.
   2. Déterminer la probabilité $P(N=3)$ en écrivant la formule qui permet d'obtenir le résultat.
   3. Lorsque le lancer est réussi, le joueur marque 10 points, lorsqu'il est manqué, le joueur ne marque aucun point.

      On note $X$ la variable aléatoire qui compte le nombre de points marqués par le joueur sur l'ensemble des 5 lancers.

      Montrer que l'espérance et la variance de la variable aléatoire $X$ sont $E(X)=10$ et $V(X)=80$.
2. Le *jeu des quatre dés* consiste à lancer quatre dés équilibrés à six faces numérotées de 1 à 6. Le nombre de points marqués par le joueur est égal à la somme des chiffres affichés par les dés. Ainsi, si tous les dés affichent la face « 4 », le joueur marque 16 points.

   ```figure
   fenetre: -0.9 ; 3.4 ; -0.2 ; 2.7
   taille: petite
   description: Quatre dés vus de face, qui montrent les faces 3, 5, 6 et 4.
   ---
   d1 = polygone(point(0.880, 1.400, visible=faux), point(0.990, 1.429, visible=faux), point(1.071, 1.510, visible=faux), point(1.100, 1.620, visible=faux), point(1.100, 2.280, visible=faux), point(1.071, 2.390, visible=faux), point(0.990, 2.471, visible=faux), point(0.880, 2.500, visible=faux), point(0.220, 2.500, visible=faux), point(0.110, 2.471, visible=faux), point(0.029, 2.390, visible=faux), point(0.000, 2.280, visible=faux), point(0.000, 1.620, visible=faux), point(0.029, 1.510, visible=faux), point(0.110, 1.429, visible=faux), point(0.220, 1.400, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.15, epaisseur=1.5)
   p10 = cercle(point(0.27, 2.23, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p11 = cercle(point(0.55, 1.95, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p12 = cercle(point(0.83, 1.67, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   d2 = polygone(point(2.280, 1.400, visible=faux), point(2.390, 1.429, visible=faux), point(2.471, 1.510, visible=faux), point(2.500, 1.620, visible=faux), point(2.500, 2.280, visible=faux), point(2.471, 2.390, visible=faux), point(2.390, 2.471, visible=faux), point(2.280, 2.500, visible=faux), point(1.620, 2.500, visible=faux), point(1.510, 2.471, visible=faux), point(1.429, 2.390, visible=faux), point(1.400, 2.280, visible=faux), point(1.400, 1.620, visible=faux), point(1.429, 1.510, visible=faux), point(1.510, 1.429, visible=faux), point(1.620, 1.400, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.15, epaisseur=1.5)
   p20 = cercle(point(1.67, 2.23, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p21 = cercle(point(2.23, 2.23, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p22 = cercle(point(1.95, 1.95, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p23 = cercle(point(1.67, 1.67, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p24 = cercle(point(2.23, 1.67, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   d3 = polygone(point(0.880, 0.000, visible=faux), point(0.990, 0.029, visible=faux), point(1.071, 0.110, visible=faux), point(1.100, 0.220, visible=faux), point(1.100, 0.880, visible=faux), point(1.071, 0.990, visible=faux), point(0.990, 1.071, visible=faux), point(0.880, 1.100, visible=faux), point(0.220, 1.100, visible=faux), point(0.110, 1.071, visible=faux), point(0.029, 0.990, visible=faux), point(0.000, 0.880, visible=faux), point(0.000, 0.220, visible=faux), point(0.029, 0.110, visible=faux), point(0.110, 0.029, visible=faux), point(0.220, 0.000, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.15, epaisseur=1.5)
   p30 = cercle(point(0.27, 0.27, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p31 = cercle(point(0.27, 0.55, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p32 = cercle(point(0.27, 0.83, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p33 = cercle(point(0.83, 0.27, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p34 = cercle(point(0.83, 0.55, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p35 = cercle(point(0.83, 0.83, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   d4 = polygone(point(2.280, 0.000, visible=faux), point(2.390, 0.029, visible=faux), point(2.471, 0.110, visible=faux), point(2.500, 0.220, visible=faux), point(2.500, 0.880, visible=faux), point(2.471, 0.990, visible=faux), point(2.390, 1.071, visible=faux), point(2.280, 1.100, visible=faux), point(1.620, 1.100, visible=faux), point(1.510, 1.071, visible=faux), point(1.429, 0.990, visible=faux), point(1.400, 0.880, visible=faux), point(1.400, 0.220, visible=faux), point(1.429, 0.110, visible=faux), point(1.510, 0.029, visible=faux), point(1.620, 0.000, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.15, epaisseur=1.5)
   p40 = cercle(point(1.67, 0.27, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p41 = cercle(point(2.23, 0.27, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p42 = cercle(point(1.67, 0.83, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   p43 = cercle(point(2.23, 0.83, visible=faux), rayon=0.09, couleur="noir", remplissage="noir", opacite_fond=1)
   ```

   On note $Y$ la variable aléatoire qui compte le nombre de points marqués par le joueur pour ce jeu.

   Déterminer la probabilité $P(Y=24)$.
3. On admet que l'espérance et la variance de la variable aléatoire $Y$ sont

   $$E(Y)=14\quad\text{et}\quad V(Y)=\dfrac{35}{3}.$$

   Un joueur joue successivement au *jeu de l'anneau* puis au *jeu des quatre dés*. Si, sur l'ensemble des deux jeux, le joueur marque au moins 44 points, il gagne une peluche.

   En appliquant l'inégalité de Bienaymé-Tchebychev, démontrer que la probabilité que le joueur gagne une peluche est inférieure ou égale à $0{,}25$.
