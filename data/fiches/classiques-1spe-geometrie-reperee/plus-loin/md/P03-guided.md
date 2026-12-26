La médiatrice d'un segment est formée des points à égale distance de deux points. Peut-on, de même, comparer un point à deux cercles de rayons différents ? On utilise pour cela un nombre qui mesure la position d'un point par rapport à un cercle, sa puissance. Le repère est orthonormé.

**Un outil nouveau : la puissance d'un point**

Soit $\mathcal{C}$ un cercle de centre $\Omega$ et de rayon ~R~, et $M$ un point du plan. La **puissance** de $M$ par rapport à $\mathcal{C}$ est le nombre :

$$p(M)=\Omega M^2-R^2$$

**Exemple.** Soit $\mathcal{C}$ le cercle de centre $\Omega(1\,;2)$ et de rayon ~3~. Pour $M(5\,;5)$, $\Omega M^2=4^2+3^2=25$, donc $p(M)=25-9=16$. Pour $N(1\,;3)$, $\Omega N^2=1$, donc $p(N)=1-9=-8$. Une puissance peut donc être négative.

Pour deux cercles $\mathcal{C}_1$ et $\mathcal{C}_2$, on note $p_1(M)$ et $p_2(M)$ les puissances de $M$ par rapport à chacun d'eux. Quand l'ensemble des points $M$ tels que $p_1(M)=p_2(M)$ est une droite, on l'appelle l'**axe radical** des deux cercles.

1. Comprendre la puissance. Soit $\mathcal{C}$ un cercle de centre $\Omega(a\,;b)$ et de rayon ~R~.
   a. Quel est le signe de $p(M)$ si $M$ est à l'extérieur de $\mathcal{C}$ ? sur $\mathcal{C}$ ? à l'intérieur de $\mathcal{C}$ ?
   b. Démontrer que $p(M)=x^2+y^2-2ax-2by+a^2+b^2-R^2$ pour tout point $M(x\,;y)$. Quel lien y a-t-il entre cette expression et l'équation développée du cercle ? Pour le cercle d'équation ~x^2+y^2-6x+5=0~, calculer sans chercher le centre la puissance du point $(1\,;4)$.
   c. Soit $M$ un point extérieur à $\mathcal{C}$ et $T$ un point de $\mathcal{C}$ tel que la droite $(MT)$ soit tangente au cercle. Démontrer que $MT^2=p(M)$.
2. Deux cercles sécants. Soit $\mathcal{C}_1$ le cercle d'équation ~x^2+y^2-25=0~ et $\mathcal{C}_2$ le cercle de centre $(5\,;5)$ et de rayon $\sqrt{5}$.
   a. Vérifier que $\mathcal{C}_2$ a pour équation ~x^2+y^2-10x-10y+45=0~.
   b. Démontrer que $p_1(M)=p_2(M)$ équivaut à ~x+y=7~, où $M(x\,;y)$.
   c. Pourquoi un point commun aux deux cercles est-il forcément sur la droite d'équation ~x+y=7~ ? Calculer les coordonnées des points communs. Que représente l'axe radical ici ?
   d. Démontrer que l'axe radical est perpendiculaire à la droite des centres.
3. Deux cercles sans point commun. Soit $\mathcal{C}_3$ le cercle de centre $O$ et de rayon ~2~, et $\mathcal{C}_4$ le cercle de centre $(8\,;0)$ et de rayon ~4~.
   a. Écrire une équation développée de chaque cercle, puis déterminer leur axe radical.
   b. Soit $M$ un point de cet axe, d'ordonnée ~y~. Exprimer $p_3(M)$ en fonction de ~y~ et en déduire que $M$ est à l'extérieur des deux cercles.
   c. On trace depuis $M$ une tangente à $\mathcal{C}_3$, en $T$, et une tangente à $\mathcal{C}_4$, en $U$. Comparer $MT$ et $MU$.
4. Le cas général. Soit $\mathcal{C}$ et $\mathcal{C}'$ deux cercles de centres $\Omega(a\,;b)$ et $\Omega'(c\,;d)$, de rayons ~R~ et $R'$. On note $p(M)$ et $p'(M)$ les puissances de $M(x\,;y)$.
   a. Démontrer que $p(M)-p'(M)=2(c-a)x+2(d-b)y+k$, où ~k~ est un réel qui ne dépend pas de $M$.
   b. On suppose les centres distincts. Démontrer que l'ensemble des points $M$ tels que $p(M)=p'(M)$ est une droite, perpendiculaire à $(\Omega\Omega')$.
   c. Que se passe-t-il si les deux cercles ont le même centre et des rayons différents ?
5. Trois cercles. On ajoute aux cercles $\mathcal{C}_3$ et $\mathcal{C}_4$ de la question 3) le cercle $\mathcal{C}_5$ de centre $(2\,;6)$ et de rayon ~1~.

   ```figure
   fenetre: -3 ; 13 ; -5 ; 8
   taille: grande
   axes: oui
   graduations: non
   description: Trois cercles sans point commun : C₃ de centre O et de rayon 2, C₄ de centre (8 ; 0) et de rayon 4, C₅ de centre (2 ; 6) et de rayon 1.
   ---
   O3 = point(0, 0, couleur="bleu", etiquette="aucune")
   O4 = point(8, 0, couleur="orange", etiquette="aucune")
   O5 = point(2, 6, couleur="vert", etiquette="aucune")
   c3 = cercle(O3, rayon=2, couleur="bleu")
   c4 = cercle(O4, rayon=4, couleur="orange")
   c5 = cercle(O5, rayon=1, couleur="vert")
   texte(-1.9, 1.9, "C₃", couleur="bleu")
   texte(11.6, 3.5, "C₄", couleur="orange")
   texte(3.5, 6.9, "C₅", couleur="vert")
   ```

   a. Écrire une équation développée de $\mathcal{C}_5$, puis démontrer que l'axe radical de $\mathcal{C}_3$ et $\mathcal{C}_5$ a pour équation ~4x+12y-43=0~.
   b. Calculer les coordonnées du point $I$ commun à cette droite et à l'axe radical de $\mathcal{C}_3$ et $\mathcal{C}_4$.
   c. Sans calculer d'équation, démontrer que $I$ est aussi sur l'axe radical de $\mathcal{C}_4$ et $\mathcal{C}_5$.
   d. Calculer $p_3(I)$. En déduire que les points de contact des six tangentes issues de $I$ aux trois cercles sont sur un même cercle. Donner son centre et son rayon.
