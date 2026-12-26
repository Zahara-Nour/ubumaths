Après le segment, le carré et le cube vient l'**hypercube**, un « cube » de l'espace de dimension 4. On ne peut pas le voir, mais on peut compter ses sommets, mesurer ses diagonales et même le dessiner.

**Outil 1 : des points à quatre coordonnées.** Un point du plan est repéré par deux nombres, un point de l'espace par trois. Par définition, un point de l'espace de dimension 4 est une liste de quatre réels $(x\,;y\,;z\,;t)$. On ne le place nulle part : on calcule avec ses coordonnées.

**Outil 2 : du segment à l'hypercube.** On prend tous les points dont chaque coordonnée est comprise entre ~0~ et ~1~. Avec une coordonnée, on obtient un segment ; avec deux, un carré ; avec trois, un cube. Avec quatre, l'ensemble obtenu est, par définition, l'hypercube. Pour décrire ses morceaux, on dit qu'une coordonnée est **fixée** si elle vaut ~0~ ou ~1~, et **libre** si elle prend toutes les valeurs de $[0\,;1]$.

- Un **sommet** a toutes ses coordonnées fixées.
- Une **arête** a une coordonnée libre ; les autres sont fixées.
- Une **face carrée** a deux coordonnées libres ; les autres sont fixées.
- Un **cube** a trois coordonnées libres ; les autres sont fixées.

Exemples dans l'hypercube : les points $(1\,;y\,;0\,;1)$, où $y$ est libre, forment l'arête qui joint les sommets $(1\,;0\,;0\,;1)$ et $(1\,;1\,;0\,;1)$. Les points $(x\,;0\,;z\,;1)$, où $x$ et $z$ sont libres, forment une face carrée ; ses quatre sommets sont $(0\,;0\,;0\,;1)$, $(1\,;0\,;0\,;1)$, $(0\,;0\,;1\,;1)$ et $(1\,;0\,;1\,;1)$.

**Outil 3 : la distance.** Dans le plan, la distance entre deux points est la racine carrée de la somme des carrés des différences de leurs coordonnées. On garde la même définition avec trois ou quatre coordonnées. Par exemple, la distance entre $(1\,;0\,;2\,;-1)$ et $(3\,;1\,;0\,;-1)$ est :

$$\sqrt{2^2+1^2+(-2)^2+0^2}=\sqrt{9}=3$$

1. En choisissant d'abord les coordonnées libres, retrouver le nombre de sommets, d'arêtes et de faces carrées d'un cube. Compter ensuite les sommets, les arêtes, les faces carrées et les cubes de l'hypercube.
2. Soit $n$ un entier supérieur ou égal à ~1~. On considère les points à $n$ coordonnées, toutes comprises entre ~0~ et ~1~. Pour $k$ entier entre ~0~ et $n$, on appelle « morceau de dimension $k$ » un ensemble de points qui ont $k$ coordonnées libres et les autres fixées. Pour $k=n$, c'est l'ensemble tout entier. Combien y a-t-il de morceaux de dimension $k$ ? Combien y a-t-il de morceaux en tout ? Trouver une expression simple de ce total, puis la vérifier pour $n=4$.
3. On note $O$ le sommet de l'hypercube dont toutes les coordonnées sont nulles. Quelles sont les distances possibles entre $O$ et un autre sommet, et combien de sommets sont à chacune de ces distances ? La **grande diagonale** joint $O$ au sommet dont toutes les coordonnées valent ~1~. Pour quelles valeurs de $n$ est-elle un entier, en dimension $n$ ?
4. Pour dessiner l'hypercube, on choisit dans le plan un point $O$ et quatre vecteurs $\overrightarrow{OA}$, $\overrightarrow{OB}$, $\overrightarrow{OC}$ et $\overrightarrow{OD}$. Le sommet $(x\,;y\,;z\,;t)$ est représenté par le point $S$ tel que :

   $$\overrightarrow{OS}=x\overrightarrow{OA}+y\overrightarrow{OB}+z\overrightarrow{OC}+t\overrightarrow{OD}$$

   Sur la figure, on a relié les sommets joints par une arête. Deux traits peuvent se croiser ailleurs qu'en un sommet : ce croisement n'existe que sur le dessin.

   ```figure
   fenetre: -5 ; 5 ; -0.9 ; 8.7
   taille: grande
   description: Dessin de l'hypercube : 16 sommets et 32 arêtes de quatre couleurs, une par direction. Quatre arêtes plus épaisses partent de O, en bas, et arrivent en A, B, C et D.
   ---
   O = point(0, 0, etiquette="bas")
   A = point(2.9, 1.2, etiquette="bas-droite")
   B = point(1.2, 2.9, etiquette="bas-droite")
   C = point(-1.2, 2.9, etiquette="bas-gauche")
   D = point(-2.9, 1.2, etiquette="bas-gauche")
   S0011 = point(-4.1, 4.1, etiquette="aucune")
   S0101 = point(-1.7, 4.1, etiquette="aucune")
   S0110 = point(0, 5.8, etiquette="aucune")
   S0111 = point(-2.9, 7, etiquette="aucune")
   S1001 = point(0, 2.4, etiquette="aucune")
   S1010 = point(1.7, 4.1, etiquette="aucune")
   S1011 = point(-1.2, 5.3, etiquette="aucune")
   S1100 = point(4.1, 4.1, etiquette="aucune")
   S1101 = point(1.2, 5.3, etiquette="aucune")
   S1110 = point(2.9, 7, etiquette="aucune")
   S1111 = point(0, 8.2, etiquette="aucune")
   segment(O, A, couleur="bleu", epaisseur=4)
   segment(D, S1001, couleur="bleu")
   segment(C, S1010, couleur="bleu")
   segment(S0011, S1011, couleur="bleu")
   segment(B, S1100, couleur="bleu")
   segment(S0101, S1101, couleur="bleu")
   segment(S0110, S1110, couleur="bleu")
   segment(S0111, S1111, couleur="bleu")
   segment(O, B, couleur="orange", epaisseur=4)
   segment(D, S0101, couleur="orange")
   segment(C, S0110, couleur="orange")
   segment(S0011, S0111, couleur="orange")
   segment(A, S1100, couleur="orange")
   segment(S1001, S1101, couleur="orange")
   segment(S1010, S1110, couleur="orange")
   segment(S1011, S1111, couleur="orange")
   segment(O, C, couleur="vert", epaisseur=4)
   segment(D, S0011, couleur="vert")
   segment(B, S0110, couleur="vert")
   segment(S0101, S0111, couleur="vert")
   segment(A, S1010, couleur="vert")
   segment(S1001, S1011, couleur="vert")
   segment(S1100, S1110, couleur="vert")
   segment(S1101, S1111, couleur="vert")
   segment(O, D, couleur="noir", epaisseur=4)
   segment(C, S0011, couleur="noir")
   segment(B, S0101, couleur="noir")
   segment(S0110, S0111, couleur="noir")
   segment(A, S1001, couleur="noir")
   segment(S1010, S1011, couleur="noir")
   segment(S1100, S1101, couleur="noir")
   segment(S1110, S1111, couleur="noir")
   ```

   Placer les points $M$ et $N$ qui représentent $(1\,;0\,;1\,;0)$ et $(1\,;1\,;0\,;1)$. Démontrer que deux arêtes de même couleur sont parallèles et de même longueur sur le dessin. Combien y en a-t-il de chaque couleur ?
