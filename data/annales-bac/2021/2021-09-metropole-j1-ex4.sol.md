1. $I\left(0\,;\,\dfrac{1}{4}\,;\,1\right)$, $J\left(\dfrac{1}{4}\,;\,0\,;\,1\right)$ et $K\left(1\,;\,0\,;\,\dfrac{1}{4}\right)$.
2. Le point $G$ a pour coordonnées $(1\,;\,1\,;\,1)$, donc $\overrightarrow{AG}\,(1\,;\,1\,;\,1)$. On calcule aussi :

   $$\overrightarrow{IJ}\left(\dfrac{1}{4}\,;\,-\dfrac{1}{4}\,;\,0\right)\quad\text{et}\quad\overrightarrow{JK}\left(\dfrac{3}{4}\,;\,0\,;\,-\dfrac{3}{4}\right)$$

   La troisième coordonnée de $\overrightarrow{IJ}$ est nulle, pas celle de $\overrightarrow{JK}$, et $\overrightarrow{IJ}$ n'est pas le vecteur nul. Ces deux vecteurs ne sont donc pas colinéaires : ils dirigent le plan $(IJK)$.

   Le repère est orthonormé, donc :

   $$\begin{array}{rcl}\overrightarrow{AG}\,\cdot\,\overrightarrow{IJ}&=&\tfrac{1}{4}-\tfrac{1}{4}+0=0\\
   \;\\
   \overrightarrow{AG}\,\cdot\,\overrightarrow{JK}&=&\tfrac{3}{4}+0-\tfrac{3}{4}=0\end{array}$$

   Le vecteur $\overrightarrow{AG}$ est orthogonal à deux vecteurs non colinéaires du plan $(IJK)$ : il est normal à ce plan.
3. Le vecteur $\overrightarrow{AG}\,(1\,;\,1\,;\,1)$ est normal au plan $(IJK)$. Ce plan a donc une équation de la forme :

   $$x+y+z+d=0$$

   Le point $I$ appartient au plan, donc $0+\dfrac{1}{4}+1+d=0$, d'où $d=-\dfrac{5}{4}$.

   Une équation du plan est $x+y+z-\dfrac{5}{4}=0$. On multiplie les deux membres par $4$ :

   $$4x+4y+4z-5=0.$$
4. La droite $(BC)$ passe par $B(1\,;\,0\,;\,0)$. Elle est dirigée par $\overrightarrow{BC}$, égal à $\overrightarrow{AD}$, de coordonnées $(0\,;\,1\,;\,0)$. Une représentation paramétrique de $(BC)$ est donc :

   $$\begin{cases}x=1\\
   y=t\\
   z=0\end{cases},\ t\in\mathbb{R}$$
5. Le point $L$ est sur $(BC)$ : ses coordonnées sont $(1\,;\,t\,;\,0)$, pour un certain réel $t$. Il est aussi dans le plan $(IJK)$, donc :

   $$\begin{array}{rcl}4\times1+4t+4\times0-5=0&\iff&4t=1\\
   &\iff&t=\dfrac{1}{4}\end{array}$$

   Donc $L\left(1\,;\,\dfrac{1}{4}\,;\,0\right)$.
6. D'après ses coordonnées, le point $L$ est sur l'arête $[BC]$, au quart à partir de $B$.

   Les points $K$ et $L$ appartiennent tous les deux au plan $(IJK)$ et au plan $(BCG)$. Ces deux plans sont distincts, car $I$ n'est pas dans le plan $(BCG)$. Leur intersection est donc la droite $(KL)$.

   L'intersection du plan $(IJK)$ avec la face $BCGF$ est le segment $[KL]$, tracé en rouge.

   ```figure
   fenetre: -0.2 ; 9.5 ; -0.3 ; 9.5
   taille: grande
   description: Cube ABCDEFGH en perspective cavalière, la face BCGF devant. Les arêtes cachées [AB], [AD] et [AE] sont en tirets. I est sur [EH] au quart à partir de E, J sur [EF] au quart à partir de E, K sur [BF] au quart à partir de B. Le point L est sur [BC], au quart à partir de B, et le segment [KL] est tracé en rouge.
   ---
   A = point(3.2, 3.2, etiquette="bas-droite")
   B = point(0.5, 0.5, etiquette="bas")
   C = point(6, 0.5, etiquette="bas")
   D = point(8.7, 3.2, etiquette="bas-droite")
   E = point(3.2, 8.7, etiquette="haut")
   F = point(0.5, 6, etiquette="haut-gauche")
   G = point(6, 6, etiquette="haut-gauche")
   H = point(8.7, 8.7, etiquette="haut-droite")
   s1 = segment(B, C)
   s2 = segment(C, G)
   s3 = segment(G, F)
   s4 = segment(F, B)
   s5 = segment(C, D)
   s6 = segment(D, H)
   s7 = segment(H, G)
   s8 = segment(H, E)
   s9 = segment(E, F)
   s10 = segment(B, A, trait="tirets")
   s11 = segment(A, D, trait="tirets")
   s12 = segment(A, E, trait="tirets")
   I = point(4.575, 8.7, etiquette="haut")
   J = point(2.525, 8.025, etiquette="haut-gauche")
   K = point(0.5, 1.875, etiquette="gauche")
   L = point(1.875, 0.5, etiquette="bas", couleur="rouge")
   t1 = segment(K, L, couleur="rouge")
   ```
7. Les points $I$ et $J$ sont dans le plan $(IJK)$, et $L$ aussi d'après la question 5. On regarde si $M$ vérifie l'équation de ce plan :

   $$4\times\dfrac{1}{4}+4\times1+4\times0-5=1+4-5=0$$

   Le point $M$ appartient donc au plan $(IJK)$. Les quatre points $I$, $J$, $L$ et $M$ sont dans un même plan : ils sont coplanaires.
