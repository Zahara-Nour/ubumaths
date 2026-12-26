1.
   1. Comme $ABCDEFGH$ est un parallélépipède rectangle, on a :

      $$\overrightarrow{AH}\,=\,\overrightarrow{AD}\,+\,\overrightarrow{AE}$$

      et

      $$\overrightarrow{AG}\,=\,\overrightarrow{AB}\,+\,\overrightarrow{AD}\,+\,\overrightarrow{AE}$$

      Donc $H(0\,;\,3\,;\,2)$ et $G(5\,;\,3\,;\,2)$.
   2. La droite $(GH)$ passe par $H(0\,;\,3\,;\,2)$ et a pour vecteur directeur $\overrightarrow{HG}\,(5\,;\,0\,;\,0)$. Une représentation paramétrique est donc :

      $$\begin{cases}x=5t\\
      y=3\\
      z=2\end{cases}\quad\text{où }t\in\mathbb{R}$$
2.
   1. On note $(x\,;\,y\,;\,z)$ les coordonnées du point $M.$ Alors $\overrightarrow{HM}$ a pour coordonnées $(x\,;\,y-3\,;\,z-2)$ et $k\overrightarrow{HG}$ a pour coordonnées $(5k\,;\,0\,;\,0)$. Ces vecteurs sont égaux, donc $x=5k$, $y=3$ et $z=2$. On a bien $M(5k\,;\,3\,;\,2)$.
   2. On a $C(5\,;\,3\,;\,0)$, donc $\overrightarrow{AM}\,(5k\,;\,3\,;\,2)$ et $\overrightarrow{CM}\,(5k-5\,;\,0\,;\,2)$. Le repère est orthonormé :

      $$\begin{array}{l}\overrightarrow{AM}\,\cdot\,\overrightarrow{CM}\\
      =5k(5k-5)+3\times0+2\times2\\
      =25k^2-25k+4.\end{array}$$
   3. Le point $M$ est distinct de $A$ et de $C$, car sa cote est $2$. Le triangle $AMC$ est donc rectangle en $M$ si et seulement si $\overrightarrow{AM}\,\cdot\,\overrightarrow{CM}\,=0$, c'est-à-dire :

      $$25k^2-25k+4=0$$

      Le discriminant est $\Delta=(-25)^2-4\times25\times4=225=15^2$. Les solutions sont :

      $$k_1=\dfrac{25-15}{50}=\dfrac{1}{5}$$

      et

      $$k_2=\dfrac{25+15}{50}=\dfrac{4}{5}$$

      Ces deux nombres sont compris entre $0$ et $1$. Le triangle $AMC$ est rectangle en $M$ pour $k=\dfrac{1}{5}$ et pour $k=\dfrac{4}{5}$.
3.
   1. Les points $A(0\,;\,0\,;\,0)$, $C(5\,;\,3\,;\,0)$ et $D(0\,;\,3\,;\,0)$ ne sont pas alignés et ont tous les trois une cote nulle. Une équation cartésienne du plan $(ACD)$ est donc $z=0$.
   2. Le point $K(1\,;\,3\,;\,0)$ appartient au plan $(ACD)$, car sa cote est nulle.

      Le vecteur $\overrightarrow{KM}$ a pour coordonnées $(0\,;\,0\,;\,2)$. Or $\vec{n}\,(0\,;\,0\,;\,1)$ est un vecteur normal au plan $(ACD)$, d'équation $z=0$, et $\overrightarrow{KM}\,=\,2\vec{n}$. La droite $(KM)$ est donc orthogonale au plan $(ACD)$.

      Le point $K$ est bien le projeté orthogonal de $M$ sur le plan $(ACD)$.
   3. On prend pour base le triangle $ACD$. D'après la question précédente, la hauteur relative à cette base est $KM=2$.

      La face $ABCD$ est un rectangle, donc le triangle $ACD$ est rectangle en $D$, avec $AD=3$ et $DC=5$. Son aire est :

      $$\dfrac{AD\times DC}{2}=\dfrac{3\times5}{2}=\dfrac{15}{2}$$

      On en déduit le volume $V$ du tétraèdre $MACD$, avec la formule rappelée :

      $$V=\dfrac{1}{3}\times\dfrac{15}{2}\times2=5.$$
4. On calcule le volume du même tétraèdre en prenant pour base le triangle $AMC$. La hauteur relative à cette base est alors $DP$.

   Avec $M(1\,;\,3\,;\,2)$, on a $\overrightarrow{AM}\,(1\,;\,3\,;\,2)$ et $\overrightarrow{CM}\,(-4\,;\,0\,;\,2)$, donc :

   $$AM=\sqrt{1^2+3^2+2^2}=\sqrt{14}$$

   et

   $$CM=\sqrt{(-4)^2+0^2+2^2}=\sqrt{20}.$$

   Le triangle $AMC$ est rectangle en $M$, donc son aire est :

   $$\dfrac{AM\times CM}{2}=\dfrac{\sqrt{14}\times\sqrt{20}}{2}=\dfrac{\sqrt{280}}{2}=\sqrt{70}$$

   Le volume du tétraèdre vaut $5$, donc $\dfrac{1}{3}\times\sqrt{70}\times DP=5$. On en déduit :

   $$DP=\dfrac{15}{\sqrt{70}}\approx1{,}8.$$
