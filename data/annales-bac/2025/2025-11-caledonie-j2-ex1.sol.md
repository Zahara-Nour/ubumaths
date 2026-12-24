On se place dans le repère orthonormé $\left(A\,;\,\overrightarrow{AB},\,\overrightarrow{AD},\,\overrightarrow{AE}\right)$. Les points utiles ont pour coordonnées :

- $A(0\,;\,0\,;\,0)$, $B(1\,;\,0\,;\,0)$, $C(1\,;\,1\,;\,0)$ et $D(0\,;\,1\,;\,0)$ ;
- $F(1\,;\,0\,;\,1)$ et $H(0\,;\,1\,;\,1)$.

1. **Affirmation 1 : fausse.**

   Les segments $[HA]$, $[AC]$ et $[HC]$ sont des diagonales de faces du cube. Chaque face est un carré de côté $1$, donc, d'après le théorème de Pythagore :

   $$HA=AC=HC=\sqrt{1^2+1^2}=\sqrt{2}$$

   Le triangle $HAC$ est équilatéral. Ses trois angles mesurent $60\,°$ : il n'est pas rectangle.
2. **Affirmation 2 : vraie.**

   On montre que les deux droites sont dans un même plan, sans être parallèles.

   **Elles sont coplanaires.** Dans le cube, $\overrightarrow{DH}\,=\,\overrightarrow{BF}$, donc $BFHD$ est un parallélogramme : les points $B$, $F$, $H$ et $D$ sont dans un même plan. Le point $I$ est sur la droite $(FB)$, donc dans ce plan aussi. Les droites $(HF)$ et $(DI)$ sont donc toutes les deux contenues dans le plan $(BFH)$.

   **Elles ne sont pas parallèles.** On a $\overrightarrow{FB}\,(0\,;\,0\,;\,-1)$, donc $\overrightarrow{FI}\,\left(0\,;\,0\,;\,-\dfrac{1}{3}\right)$ et $I\left(1\,;\,0\,;\,\dfrac{2}{3}\right)$. On en déduit :

   $$\overrightarrow{DI}\,\left(1\,;\,-1\,;\,\dfrac{2}{3}\right)\quad\text{et}\quad\overrightarrow{HF}\,(1\,;\,-1\,;\,0)$$

   Ces vecteurs ont la même première coordonnée, non nulle. S'ils étaient colinéaires, ils seraient donc égaux. Or leurs troisièmes coordonnées sont différentes : ils ne sont pas colinéaires.

   Deux droites coplanaires et non parallèles sont sécantes.
3. **Affirmation 3 : fausse.**

   Pour tout réel $\alpha$, $\sin(\pi-\alpha)=\sin(\alpha)$ et $\sin(-\alpha)=-\sin(\alpha)$. Le vecteur $\vec{u}$ a donc pour coordonnées $\left(\sin(\alpha)\,;\,\sin(\alpha)\,;\,-\sin(\alpha)\right)$.

   Le vecteur $\overrightarrow{AC}\,(1\,;\,1\,;\,0)$ dirige une droite du plan $(FAC)$. On calcule :

   $$\begin{array}{rcl}\vec{u}\;\,\cdot\,\overrightarrow{AC}&=&\sin(\alpha)+\sin(\alpha)+0\\
   &=&2\sin(\alpha)\end{array}$$

   Comme $\alpha\in\,]0\,;\,\pi[$, on a $\sin(\alpha)>0$, donc ce produit scalaire n'est pas nul. Le vecteur $\vec{u}$ n'est pas orthogonal à $\overrightarrow{AC}$ : il n'est pas normal au plan $(FAC)$.
4. **Affirmation 4 : fausse.**

   Un segment est déterminé par ses deux extrémités, sans ordre : $[AB]$ et $[BA]$ sont le même segment. Le nombre $N$ est donc le nombre de parties à 2 éléments de l'ensemble des 8 sommets :

   $$N=\dbinom{8}{2}=\dfrac{8\times7}{2}=28$$

   Or $\dfrac{8^2}{2}=32$, donc $N$ n'est pas égal à $\dfrac{8^2}{2}$.
