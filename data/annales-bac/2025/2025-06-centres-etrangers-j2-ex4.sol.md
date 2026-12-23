1.
   1. On calcule $\overrightarrow{AB}\,(-3\,;\,1\,;\,-1)$ et $\overrightarrow{AC}\,(-1\,;\,3\,;\,-1)$.

      Les troisièmes coordonnées sont égales et non nulles : si ces vecteurs étaient colinéaires, ils seraient égaux. Or leurs premières coordonnées sont différentes. Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont donc pas colinéaires : les points $A$, $B$ et $C$ ne sont pas alignés.
   2. On calcule deux produits scalaires :

      $$\begin{array}{rcl}\vec{n}\cdot\overrightarrow{AB}&=&-1\times(-3)+1\times1+4\times(-1)\\
      &=&3+1-4=0\end{array}$$

      $$\begin{array}{rcl}\vec{n}\cdot\overrightarrow{AC}&=&-1\times(-1)+1\times3+4\times(-1)\\
      &=&1+3-4=0\end{array}$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$ : il est orthogonal à ce plan.
   3. Le vecteur $\vec{n}\,(-1\,;\,1\,;\,4)$ est normal au plan $(ABC)$, qui a donc une équation de la forme :

      $$-x+y+4z+d=0$$

      Le point $A(1\,;\,0\,;\,3)$ appartient au plan, donc $-1+0+12+d=0$, d'où $d=-11$. Une équation cartésienne du plan $(ABC)$ est bien $-x+y+4z-11=0$.
2.
   1. Le plan $\mathcal{P}$ a pour vecteur normal $\vec{n}_1\,(3\,;\,-3\,;\,2)$ et le plan $\mathcal{P}'$ a pour vecteur normal $\vec{n}_2\,(1\,;\,-1\,;\,-1)$.

      Pour passer de $1$ à $3$, on multiplie par $3$, mais $3\times(-1)=-3$ n'est pas égal à $2$. Les vecteurs normaux ne sont donc pas colinéaires : les plans ne sont pas parallèles, ils sont sécants.
   2. On calcule le produit scalaire des vecteurs normaux :

      $$\begin{array}{rcl}\vec{n}_1\cdot\vec{n}_2&=&3\times1-3\times(-1)+2\times(-1)\\
      &=&3+3-2=4\end{array}$$

      Il n'est pas nul : les plans $\mathcal{P}$ et $\mathcal{P}'$ ne sont pas perpendiculaires.
3. On montre que $\vec{u}\,(1\,;\,1\,;\,0)$ est orthogonal aux deux vecteurs normaux :

   $$\vec{u}\cdot\vec{n}_1=1\times3+1\times(-3)+0\times2=0$$

   $$\vec{u}\cdot\vec{n}_2=1\times1+1\times(-1)+0\times(-1)=0$$

   Le vecteur $\vec{u}$ appartient donc à la direction de $\mathcal{P}$ et à celle de $\mathcal{P}'$. Comme il n'est pas nul, il dirige leur droite d'intersection $(d)$.
4. On remplace $x$, $y$ et $z$ par les coordonnées de $M(2\,;\,1\,;\,3)$ dans les deux équations :

   - pour $\mathcal{P}$ : $3\times2-3\times1+2\times3-9=0$ ;
   - pour $\mathcal{P}'$ : $2-1-3+2=0$.

   Le point $M$ appartient aux deux plans, donc à leur intersection $(d)$.

   La droite $(d)$ passe par $M(2\,;\,1\,;\,3)$ et est dirigée par $\vec{u}\,(1\,;\,1\,;\,0)$. Une représentation paramétrique de $(d)$ est :

   $$\begin{cases}x=2+t\\
   y=1+t\\
   z=3\end{cases}\quad\text{où }t\in\mathbb{R}$$
5. Soit $t$ un réel. On remplace $x$, $y$ et $z$ par les coordonnées du point de $(d)$ de paramètre $t$ dans l'expression $-x+y+4z-11$ :

   $$\begin{array}{rl}&-(2+t)+(1+t)+4\times3-11\\
   =&-2-t+1+t+12-11\\
   =&0\end{array}$$

   Tous les points de $(d)$ appartiennent au plan $(ABC)$ : la droite $(d)$ est incluse dans $(ABC)$.

   Les trois plans contiennent donc la droite $(d)$. Comme $\mathcal{P}$ et $\mathcal{P}'$ se coupent exactement selon $(d)$, **l'intersection des trois plans $(ABC)$, $\mathcal{P}$ et $\mathcal{P}'$ est la droite $(d)$**.
