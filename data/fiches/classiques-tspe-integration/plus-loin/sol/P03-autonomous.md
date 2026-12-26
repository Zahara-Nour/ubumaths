On calcule la même intégrale de deux façons : une primitive donne $\dfrac{22}{7}-\pi$, et le signe de la fonction montre que cette différence est positive.

1. **La dérivée de $q$.** Sur $\left[0\,;\dfrac{\pi}{4}\right]$, les fonctions sinus et cosinus sont dérivables et $\cos(t)>0$. Le quotient $q$ est donc dérivable, et :

   $$\begin{align*} q'(t) &= \dfrac{\cos^2(t)+\sin^2(t)}{\cos^2(t)} \\ &= 1+\left(\dfrac{\sin(t)}{\cos(t)}\right)^2 \\ &= 1+q(t)^2 \end{align*}$$

   **La fonction composée.** La fonction $A$ est dérivable sur $\mathbb{R}$, donc $t\mapsto A(q(t))$ est dérivable sur $\left[0\,;\dfrac{\pi}{4}\right]$. Sa dérivée est :

   $$q'(t)\times A'(q(t))=\dfrac{1+q(t)^2}{1+q(t)^2}=1$$

   C'est aussi la dérivée de $t\mapsto t$ : la différence de ces deux fonctions est constante. Elle est nulle en $0$, car $A(q(0))=A(0)=0$. Donc $A(q(t))=t$ pour tout $t$ de $\left[0\,;\dfrac{\pi}{4}\right]$.

   Comme $\sin\left(\dfrac{\pi}{4}\right)=\cos\left(\dfrac{\pi}{4}\right)$, on a $q\left(\dfrac{\pi}{4}\right)=1$, donc **$A(1)=\dfrac{\pi}{4}$**.

   **L'intégrale.** La fonction $4A$ est une primitive de $x\mapsto\dfrac{4}{1+x^2}$, donc :

   $$\int_0^1 \dfrac{4}{1+x^2}\,\mathrm{d}x=4A(1)-4A(0)=\pi$$

2. **L'identité.** Comme $(1-x)^4=(1-2x+x^2)^2=1-4x+6x^2-4x^3+x^4$ :

   $$x^4(1-x)^4=x^8-4x^7+6x^6-4x^5+x^4$$

   On développe le produit du membre de droite, en multipliant la seconde parenthèse par $1$, puis par $x^2$ :

   $$\begin{align*} & x^6-4x^5+5x^4-4x^2+4 \\ & +x^8-4x^7+5x^6-4x^4+4x^2 \\ &= x^8-4x^7+6x^6-4x^5+x^4+4 \end{align*}$$

   En retirant $4$, on retrouve $x^4(1-x)^4$ : **l'identité est démontrée**.

   **Le calcul de $J$.** On divise par $1+x^2$, qui n'est jamais nul :

   $$\begin{align*} & \dfrac{x^4(1-x)^4}{1+x^2} \\ &= x^6-4x^5+5x^4-4x^2+4-\dfrac{4}{1+x^2} \end{align*}$$

   On intègre de $0$ à $1$, par linéarité. L'intégrale du polynôme est :

   $$\begin{align*} & \left[\dfrac{x^7}{7}-\dfrac{2x^6}{3}+x^5-\dfrac{4x^3}{3}+4x\right]_0^1 \\ &= \dfrac{1}{7}-\dfrac{2}{3}+1-\dfrac{4}{3}+4 \\ &= \dfrac{22}{7} \end{align*}$$

   D'après la question 1), l'intégrale du dernier terme est $\pi$. **Donc $J=\dfrac{22}{7}-\pi$.**

   **Le signe.** La fonction $x\mapsto\dfrac{x^4(1-x)^4}{1+x^2}$ est continue et positive sur $[0\,;1]$. Elle n'est pas nulle partout : en $\dfrac{1}{2}$, elle est strictement positive. Donc $J>0$, c'est-à-dire **$\pi<\dfrac{22}{7}$**.

3. **L'intégrale.** Avec le développement de la question 2) :

   $$\begin{align*} & \int_0^1 x^4(1-x)^4\,\mathrm{d}x \\ &= \left[\dfrac{x^9}{9}-\dfrac{x^8}{2}+\dfrac{6x^7}{7}-\dfrac{2x^6}{3}+\dfrac{x^5}{5}\right]_0^1 \\ &= \dfrac{70-315+540-420+126}{630} \\ &= \dfrac{1}{630} \end{align*}$$

   **L'encadrement de $J$.** Pour tout $x$ de $[0\,;1]$, on a $1\leqslant1+x^2\leqslant2$, donc $\dfrac{1}{2}\leqslant\dfrac{1}{1+x^2}\leqslant1$. On multiplie par $x^4(1-x)^4$, qui est positif ou nul :

   $$\dfrac{x^4(1-x)^4}{2}\leqslant\dfrac{x^4(1-x)^4}{1+x^2}\leqslant x^4(1-x)^4$$

   Ces fonctions sont continues et $0\leqslant1$ : en intégrant de $0$ à $1$, on obtient $\dfrac{1}{1260}\leqslant J\leqslant\dfrac{1}{630}$.

   **L'encadrement de $\pi$.** Comme $\pi=\dfrac{22}{7}-J$ :

   $$\dfrac{22}{7}-\dfrac{1}{630}\leqslant\pi\leqslant\dfrac{22}{7}-\dfrac{1}{1260}$$

   C'est-à-dire $\dfrac{1979}{630}\leqslant\pi\leqslant\dfrac{3959}{1260}$. Or $\dfrac{1979}{630}\approx3.14127$ et $\dfrac{3959}{1260}\approx3.14206$. **Donc $3.1412<\pi<3.1421$.**
