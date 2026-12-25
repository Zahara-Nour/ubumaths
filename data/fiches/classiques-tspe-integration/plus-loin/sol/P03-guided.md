On calcule la même intégrale de deux façons : une primitive donne $\dfrac{22}{7}-\pi$, et le signe de la fonction montre que cette différence est positive.

1.
   a. Sur $\left[0\,;\dfrac{\pi}{4}\right]$, les fonctions sinus et cosinus sont dérivables et $\cos(t)>0$. Le quotient $q$ est donc dérivable, et :

      $$\begin{align*} q'(t) &= \dfrac{\cos(t)\cos(t)-\sin(t)(-\sin(t))}{\cos^2(t)} \\ &= \dfrac{\cos^2(t)+\sin^2(t)}{\cos^2(t)} \\ &= 1+\left(\dfrac{\sin(t)}{\cos(t)}\right)^2 \end{align*}$$

      **On a bien $q'(t)=1+q(t)^2$.**

   b. La fonction $A$ est dérivable sur $\mathbb{R}$ et $q$ est dérivable sur $\left[0\,;\dfrac{\pi}{4}\right]$, donc la fonction composée $g$ est dérivable sur cet intervalle, et :

      $$\begin{align*} g'(t) &= q'(t)\times A'(q(t)) \\ &= (1+q(t)^2)\times\dfrac{1}{1+q(t)^2} \\ &= 1 \end{align*}$$

      Les fonctions $g$ et $t\mapsto t$ ont la même dérivée sur cet intervalle : leur différence est constante. Comme $q(0)=0$, on a $g(0)=A(0)=0$, donc cette constante est nulle. **Pour tout $t$ de $\left[0\,;\dfrac{\pi}{4}\right]$, $A(q(t))=t$.**

   c. Comme $\sin\left(\dfrac{\pi}{4}\right)=\cos\left(\dfrac{\pi}{4}\right)$, on a $q\left(\dfrac{\pi}{4}\right)=1$. La question b), avec $t=\dfrac{\pi}{4}$, donne **$A(1)=\dfrac{\pi}{4}$**.

      La fonction $4A$ est une primitive de $x\mapsto\dfrac{4}{1+x^2}$, donc :

      $$\int_0^1 \dfrac{4}{1+x^2}\,\mathrm{d}x=4A(1)-4A(0)=\pi$$

2. On développe d'abord le membre de gauche. Comme $(1-x)^2=1-2x+x^2$ :

   $$\begin{align*} (1-x)^4 &= (1-2x+x^2)^2 \\ &= 1-4x+6x^2-4x^3+x^4 \end{align*}$$

   Donc $x^4(1-x)^4=x^8-4x^7+6x^6-4x^5+x^4$.

   On développe ensuite le produit du membre de droite, en multipliant la seconde parenthèse par $1$, puis par $x^2$ :

   $$\begin{align*} & x^6-4x^5+5x^4-4x^2+4 \\ & +x^8-4x^7+5x^6-4x^4+4x^2 \\ &= x^8-4x^7+6x^6-4x^5+x^4+4 \end{align*}$$

   En retirant $4$, on retrouve le membre de gauche : **l'identité est démontrée**.

3.
   a. On divise l'identité par $1+x^2$, qui n'est jamais nul :

      $$\begin{align*} & \dfrac{x^4(1-x)^4}{1+x^2} \\ &= x^6-4x^5+5x^4-4x^2+4-\dfrac{4}{1+x^2} \end{align*}$$

      On intègre de $0$ à $1$, par linéarité. L'intégrale du polynôme est :

      $$\begin{align*} & \left[\dfrac{x^7}{7}-\dfrac{2x^6}{3}+x^5-\dfrac{4x^3}{3}+4x\right]_0^1 \\ &= \dfrac{1}{7}-\dfrac{2}{3}+1-\dfrac{4}{3}+4 \\ &= \dfrac{1}{7}+3 \\ &= \dfrac{22}{7} \end{align*}$$

      L'intégrale de $x\mapsto\dfrac{4}{1+x^2}$ est $\pi$, d'après la question 1) c). **Donc $J=\dfrac{22}{7}-\pi$.**

   b. La fonction $x\mapsto\dfrac{x^4(1-x)^4}{1+x^2}$ est continue et positive sur $[0\,;1]$, car les exposants sont pairs et $1+x^2>0$. Elle n'est pas nulle partout : en $\dfrac{1}{2}$, elle est strictement positive. Donc $J>0$, c'est-à-dire **$\pi<\dfrac{22}{7}$ : la fraction $\dfrac{22}{7}$ est trop grande**.

4.
   a. D'après le développement de la question 2) :

      $$\begin{align*} & \int_0^1 (x^8-4x^7+6x^6-4x^5+x^4)\,\mathrm{d}x \\ &= \left[\dfrac{x^9}{9}-\dfrac{x^8}{2}+\dfrac{6x^7}{7}-\dfrac{2x^6}{3}+\dfrac{x^5}{5}\right]_0^1 \\ &= \dfrac{1}{9}-\dfrac{1}{2}+\dfrac{6}{7}-\dfrac{2}{3}+\dfrac{1}{5} \\ &= \dfrac{70-315+540-420+126}{630} \end{align*}$$

      **L'intégrale est égale à $\dfrac{1}{630}$.**

   b. Pour tout $x$ de $[0\,;1]$, on a $1\leqslant1+x^2\leqslant2$. La fonction inverse est décroissante sur $]0\,;+\infty[$, donc $\dfrac{1}{2}\leqslant\dfrac{1}{1+x^2}\leqslant1$. On multiplie par $x^4(1-x)^4$, qui est positif ou nul :

      $$\dfrac{x^4(1-x)^4}{2}\leqslant\dfrac{x^4(1-x)^4}{1+x^2}\leqslant x^4(1-x)^4$$

      Ces fonctions sont continues et $0\leqslant1$ : on intègre de $0$ à $1$, avec le résultat de la question a). **On obtient $\dfrac{1}{1260}\leqslant J\leqslant\dfrac{1}{630}$.**

   c. Comme $J=\dfrac{22}{7}-\pi$, on a $\pi=\dfrac{22}{7}-J$, donc :

      $$\dfrac{22}{7}-\dfrac{1}{630}\leqslant\pi\leqslant\dfrac{22}{7}-\dfrac{1}{1260}$$

      C'est-à-dire $\dfrac{1979}{630}\leqslant\pi\leqslant\dfrac{3959}{1260}$. Or $\dfrac{1979}{630}\approx3.14127$ et $\dfrac{3959}{1260}\approx3.14206$. **Donc $3.1412<\pi<3.1421$.**

5.
   a. Le nombre $-x^2$ est négatif ou nul, donc il est différent de $1$. La somme des $n+1$ premiers termes de la suite géométrique de premier terme $1$ et de raison $-x^2$ est :

      $$\begin{align*} & 1-x^2+x^4-\ldots+(-1)^nx^{2n} \\ &= \dfrac{1-(-x^2)^{n+1}}{1-(-x^2)} \\ &= \dfrac{1}{1+x^2}-\dfrac{(-1)^{n+1}x^{2n+2}}{1+x^2} \end{align*}$$

      En ajoutant $\dfrac{(-1)^{n+1}x^{2n+2}}{1+x^2}$ aux deux membres, **on obtient l'égalité demandée**.

   b. On intègre cette égalité de $0$ à $1$. À gauche, on obtient $A(1)=\dfrac{\pi}{4}$. Les intégrales de $1$, $x^2$, $x^4$, …, $x^{2n}$ sont $1$, $\dfrac{1}{3}$, $\dfrac{1}{5}$, …, $\dfrac{1}{2n+1}$. Donc :

      $$\dfrac{\pi}{4}=L_n+(-1)^{n+1}\int_0^1 \dfrac{x^{2n+2}}{1+x^2}\,\mathrm{d}x$$

      Pour tout $x$ de $[0\,;1]$, $1+x^2\geqslant1$, donc $0\leqslant\dfrac{x^{2n+2}}{1+x^2}\leqslant x^{2n+2}$. On intègre ces fonctions continues de $0$ à $1$ :

      $$\begin{align*} \left|\dfrac{\pi}{4}-L_n\right| &= \int_0^1 \dfrac{x^{2n+2}}{1+x^2}\,\mathrm{d}x \\ &\leqslant \int_0^1 x^{2n+2}\,\mathrm{d}x \\ &= \dfrac{1}{2n+3} \end{align*}$$

      Quand $n$ tend vers $+\infty$, $\dfrac{1}{2n+3}$ tend vers $0$. D'après le théorème des gendarmes, **$L_n$ tend vers $\dfrac{\pi}{4}$**.

   c. En multipliant par $4$, on obtient $|\pi-4L_n|\leqslant\dfrac{4}{2n+3}$. On a $\dfrac{4}{2n+3}\leqslant0.001$ lorsque $2n+3\geqslant4000$, c'est-à-dire $n\geqslant1998.5$. **La majoration le garantit à partir de $n=1999$**, soit une somme de $2000$ termes. La formule est belle, mais lente : à la question 4), une seule intégrale donne un encadrement de largeur $\dfrac{1}{1260}$, inférieure à $0.001$.

6. On note $K$ la première intégrale. Pour tout $x$ de $[0\,;1]$, $x^8(1-x)^8$ est positif ou nul et $\dfrac{1}{2}\leqslant\dfrac{1}{1+x^2}\leqslant1$. Comme à la question 4) b), on multiplie puis on intègre de $0$ à $1$ :

   $$\dfrac{1}{437580}\leqslant K\leqslant\dfrac{1}{218790}$$

   Or $K=4\pi-\dfrac{188684}{15015}$, donc $\pi=\dfrac{47171}{15015}+\dfrac{K}{4}$. Ainsi :

   $$\begin{align*} \pi &\geqslant \dfrac{47171}{15015}+\dfrac{1}{1750320} \\ \pi &\leqslant \dfrac{47171}{15015}+\dfrac{1}{875160} \end{align*}$$

   Le premier nombre est environ $3.14159231$, le second environ $3.14159288$. **Donc $3.141592<\pi<3.141593$** : on a démontré les six premières décimales de $\pi$.
