1. Le plan $\mathcal{P}_1$ a pour vecteur normal $\vec{n}_1\,(5\,;\,2\,;\,4)$ et le plan $\mathcal{P}_2$ a pour vecteur normal $\vec{n}_2\,(10\,;\,14\,;\,3)$.

   Si ces vecteurs étaient colinéaires, on aurait $\vec{n}_2=\lambda\,\vec{n}_1$ avec $\lambda$ réel. La première coordonnée donne $\lambda=2$, mais $2\times2=4$, et non $14$. Les vecteurs normaux ne sont pas colinéaires : les plans $\mathcal{P}_1$ et $\mathcal{P}_2$ ne sont pas parallèles.
2. Les plans $\mathcal{P}_1$ et $\mathcal{P}_2$ ne sont pas parallèles, donc leur intersection est une droite. On montre que tous les points de $\mathcal{D}$ appartiennent aux deux plans.

   Soit $t$ un réel et $M(1+2t\,;\,-t\,;\,3-2t)$ un point de $\mathcal{D}$.

   Pour $\mathcal{P}_1$, on calcule $5x+2y+4z$ :

   $$\begin{array}{cl}&5(1+2t)+2(-t)+4(3-2t)\\
   =&5+10t-2t+12-8t\\
   =&17\end{array}$$

   Pour $\mathcal{P}_2$, on calcule $10x+14y+3z$ :

   $$\begin{array}{cl}&10(1+2t)+14(-t)+3(3-2t)\\
   =&10+20t-14t+9-6t\\
   =&19\end{array}$$

   Les deux équations sont vérifiées pour tout réel $t$. La droite $\mathcal{D}$ est donc contenue dans $\mathcal{P}_1$ et dans $\mathcal{P}_2$ : c'est leur droite d'intersection.
3.
   1. Avec les coordonnées de $A(1\,;\,-1\,;\,-1)$, on obtient $5\times1+2\times(-1)+4\times(-1)=-1$. Ce nombre n'est pas égal à $17$, donc $A$ n'appartient pas à $\mathcal{P}_1$.
   2. La droite $\mathcal{D}$ est contenue dans $\mathcal{P}_1$, d'après la question **2**. Comme $A$ n'appartient pas à $\mathcal{P}_1$, il n'appartient pas à $\mathcal{D}$.
4.
   1. Soit $t$ un réel. Le vecteur $\overrightarrow{AM}$ a pour coordonnées $(1+2t-1\,;\,-t+1\,;\,3-2t+1)$, c'est-à-dire $(2t\,;\,1-t\,;\,4-2t)$.

      Le repère est orthonormé, donc $AM^2$ est la somme des carrés de ces coordonnées :

      $$f(t)=(2t)^2+(1-t)^2+(4-2t)^2$$

      On développe : $(2t)^2=4t^2$, $(1-t)^2=1-2t+t^2$ et $(4-2t)^2=16-16t+4t^2$. En ajoutant :

      $$f(t)=9t^2-18t+17.$$
   2. La distance $AM$ est positive, donc elle est minimale lorsque $AM^2=f(t)$ est minimal.

      La fonction $f$ est une fonction polynôme du second degré et le coefficient de $t^2$ est positif. Elle admet donc un minimum, atteint en :

      $$t=-\dfrac{b}{2a}=\dfrac{18}{2\times9}=1$$

      Pour $t=1$, le point $M$ a pour coordonnées $(1+2\,;\,-1\,;\,3-2)$, c'est-à-dire $(3\,;\,-1\,;\,1)$.

      La distance $AM$ est donc minimale lorsque $M$ a pour coordonnées $(3\,;\,-1\,;\,1)$.
5. Le vecteur $\overrightarrow{AH}$ a pour coordonnées $(3-1\,;\,-1+1\,;\,1+1)$, c'est-à-dire $(2\,;\,0\,;\,2)$. La droite $\mathcal{D}$ a pour vecteur directeur $\vec{u}\,(2\,;\,-1\,;\,-2)$. Le repère est orthonormé, donc :

   $$\overrightarrow{AH}\,\cdot\,\vec{u}=2\times2+0\times(-1)+2\times(-2)=0$$

   Les droites $(AH)$ et $\mathcal{D}$ sont orthogonales. De plus, $H$ est le point de $\mathcal{D}$ de paramètre $t=1$ : les deux droites se coupent en $H$.

   La droite $(AH)$ est donc perpendiculaire à $\mathcal{D}$.
