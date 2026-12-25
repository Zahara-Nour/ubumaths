L'intégration par parties fait passer de l'exposant $n$ à l'exposant $n+1$ en multipliant par $n+1$ : c'est exactement la règle qui définit la factorielle.

1.
   a. Une primitive de $t\mapsto\mathrm{e}^{-t}$ est $t\mapsto-\mathrm{e}^{-t}$, donc :

      $$I_0(a)=\left[-\mathrm{e}^{-t}\right]_0^a=1-\mathrm{e}^{-a}$$

      Quand $a$ tend vers $+\infty$, $\mathrm{e}^{-a}$ tend vers $0$ : **$I_0(a)=1-\mathrm{e}^{-a}$ tend vers $1$**.

   b. On pose $u(t)=t^{n+1}$ et $v'(t)=\mathrm{e}^{-t}$. Alors $u'(t)=(n+1)t^n$ et $v(t)=-\mathrm{e}^{-t}$. Les fonctions $u$ et $v$ sont dérivables sur $[0\,;a]$, à dérivées continues. Donc :

      $$\begin{align*} & I_{n+1}(a) \\ &= \left[-t^{n+1}\mathrm{e}^{-t}\right]_0^a+\int_0^a (n+1)t^n\mathrm{e}^{-t}\,\mathrm{d}t \\ &= -a^{n+1}\mathrm{e}^{-a}+(n+1)I_n(a) \end{align*}$$

      En effet, $0^{n+1}=0$, car $n+1\geqslant1$.

2. On démontre par récurrence que, pour tout entier $n\geqslant0$, $I_n(a)$ tend vers $n!$ quand $a$ tend vers $+\infty$.

   **Initialisation.** D'après la question 1) a), $I_0(a)$ tend vers $1=0!$.

   **Hérédité.** Soit $n\geqslant0$ un entier. On suppose que $I_n(a)$ tend vers $n!$. Par croissance comparée, $a^{n+1}\mathrm{e}^{-a}$ tend vers $0$ quand $a$ tend vers $+\infty$. La relation de la question 1) b) montre que $I_{n+1}(a)$ a une limite finie :

   $$0+(n+1)\times n!=(n+1)!$$

   **Conclusion.** Pour tout entier $n\geqslant0$, **l'intégrale existe et $F(n)=n!$**.

3.
   a. Une exponentielle est positive et $0^x=0$, donc $t^x\geqslant0$.

      Si $t=0$, alors $t^x=0\leqslant1+t^n$. Si $0<t\leqslant1$, alors $\ln(t)\leqslant0$, donc $x\ln(t)\leqslant0$ et $t^x\leqslant\mathrm{e}^0=1\leqslant1+t^n$.

      Si $t>1$, alors $\ln(t)>0$. Comme $x\leqslant n$, on a $x\ln(t)\leqslant n\ln(t)$. La fonction exponentielle est croissante, donc $t^x\leqslant t^n\leqslant1+t^n$.

      **Dans tous les cas, $0\leqslant t^x\leqslant1+t^n$.**

   b. On a $I_0(a)=1-\mathrm{e}^{-a}\leqslant1$. La fonction $I_n$ est la primitive de $t\mapsto t^n\mathrm{e}^{-t}$ qui s'annule en $0$. Cette fonction est positive sur $[0\,;+\infty[$, donc $I_n$ est croissante. Elle tend vers $n!$, donc **$I_n(a)\leqslant n!$** pour tout $a\geqslant0$.

      On multiplie l'inégalité de la question a) par $\mathrm{e}^{-t}$, qui est positif : pour tout $t$ de $[0\,;a]$, $t^x\mathrm{e}^{-t}\leqslant\mathrm{e}^{-t}+t^n\mathrm{e}^{-t}$. Ces fonctions sont continues et $0\leqslant a$ : on intègre.

      $$\begin{align*} \int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t &\leqslant I_0(a)+I_n(a) \\ &\leqslant 1+n! \end{align*}$$

   c. La fonction $a\mapsto\displaystyle\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t$ est la primitive de la fonction $t\mapsto t^x\mathrm{e}^{-t}$ qui s'annule en $0$. Sa dérivée est positive : **elle est croissante** sur $[0\,;+\infty[$. D'après la question b), elle est majorée par $1+n!$, qui ne dépend pas de $a$. Elle a donc une limite finie en $+\infty$ : **l'intégrale $F(x)$ existe pour tout réel $x>0$**.

4.
   a. Soit $m$ un entier tel que $m\geqslant x+1$. D'après la question 3) a), $0\leqslant a^{x+1}\leqslant1+a^m$. On multiplie par $\mathrm{e}^{-a}$, qui est positif :

      $$0\leqslant a^{x+1}\mathrm{e}^{-a}\leqslant\mathrm{e}^{-a}+a^m\mathrm{e}^{-a}$$

      Quand $a$ tend vers $+\infty$, $\mathrm{e}^{-a}$ tend vers $0$, et $a^m\mathrm{e}^{-a}$ aussi, par croissance comparée. D'après le théorème des gendarmes, **$a^{x+1}\mathrm{e}^{-a}$ tend vers $0$**.

   b. On pose $u(t)=t^{x+1}$ et $v'(t)=\mathrm{e}^{-t}$. Alors $u'(t)=(x+1)t^x$ et $v(t)=-\mathrm{e}^{-t}$. Les fonctions $u$ et $v$ sont dérivables sur $[0\,;a]$, à dérivées continues (résultats admis pour $u$). Comme $0^{x+1}=0$ :

      $$\begin{align*} & \int_0^a t^{x+1}\mathrm{e}^{-t}\,\mathrm{d}t \\ &= -a^{x+1}\mathrm{e}^{-a}+(x+1)\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t \end{align*}$$

      On fait tendre $a$ vers $+\infty$. L'intégrale de gauche tend vers $F(x+1)$, celle de droite vers $F(x)$, et $a^{x+1}\mathrm{e}^{-a}$ vers $0$ : **$F(x+1)=(x+1)F(x)$**.

   c. Avec $x=\dfrac{1}{2}$, puis $x=\dfrac{3}{2}$ :

      $$\begin{align*} F\left(\dfrac{3}{2}\right) &= \dfrac{3}{2}\times\dfrac{\sqrt{\pi}}{2}=\dfrac{3\sqrt{\pi}}{4} \\ F\left(\dfrac{5}{2}\right) &= \dfrac{5}{2}\times\dfrac{3\sqrt{\pi}}{4}=\dfrac{15\sqrt{\pi}}{8} \end{align*}$$

      **$F\left(\dfrac{3}{2}\right)\approx1.329$ et $F\left(\dfrac{5}{2}\right)\approx3.323$.** Comme $2!=2$ et $3!=6$, on a bien $2!<F\left(\dfrac{5}{2}\right)<3!$.

5.
   a. Comme $F(1)=1!=1$ et $F\left(\dfrac{3}{2}\right)=\dfrac{3\sqrt{\pi}}{4}$ :

      $$\begin{align*} V(2) &= \dfrac{\pi}{1}=\pi \\ V(3) &= \pi\sqrt{\pi}\times\dfrac{4}{3\sqrt{\pi}}=\dfrac{4\pi}{3} \end{align*}$$

      **Ce sont l'aire du disque et le volume de la boule de rayon $1$.** De même, avec $F(2)=2$, $F\left(\dfrac{5}{2}\right)=\dfrac{15\sqrt{\pi}}{8}$ et $F(3)=6$ :

      $$\begin{align*} V(4) &= \dfrac{\pi^2}{2}\approx4.93 \\ V(5) &= \dfrac{8\pi^2\sqrt{\pi}}{15\sqrt{\pi}}=\dfrac{8\pi^2}{15}\approx5.26 \\ V(6) &= \dfrac{\pi^3}{6}\approx5.17 \end{align*}$$

   b. On a $\dfrac{n+2}{2}=\dfrac{n}{2}+1$. D'après la question 4) b), avec $x=\dfrac{n}{2}$ :

      $$F\left(\dfrac{n+2}{2}\right)=\left(\dfrac{n}{2}+1\right)F\left(\dfrac{n}{2}\right)=\dfrac{n+2}{2}F\left(\dfrac{n}{2}\right)$$

      De plus, $\pi^{\frac{n+2}{2}}=\pi\times\pi^{\frac{n}{2}}$. Donc :

      $$\dfrac{V(n+2)}{V(n)}=\pi\times\dfrac{2}{n+2}=\dfrac{2\pi}{n+2}$$

      Ce quotient est inférieur à $1$ quand $n+2>2\pi$. Comme $2\pi\approx6.28$, **c'est vrai à partir de $n=5$**.

   c. $V(20)=\dfrac{\pi^{10}}{F(10)}=\dfrac{\pi^{10}}{10!}$, donc **$V(20)\approx0.026$**.

      Pour $n\geqslant5$, on a $n+2\geqslant7$, donc $\dfrac{V(n+2)}{V(n)}\leqslant\dfrac{2\pi}{7}<0.9$. Dans la liste $V(5)$, $V(7)$, $V(9)$, …, on passe donc d'un nombre au suivant en multipliant par moins de $0.9$. Pour tout entier $k\geqslant0$ :

      $$0<V(5+2k)\leqslant V(5)\times0.9^k$$

      De même, $0<V(6+2k)\leqslant V(6)\times0.9^k$. Comme $0.9^k$ tend vers $0$, ces deux suites tendent vers $0$, d'après le théorème des gendarmes. Elles contiennent tous les nombres $V(n)$ avec $n\geqslant5$ : **$V(n)$ tend vers $0$**.

      C'est surprenant : le volume augmente jusqu'à la dimension $5$, puis diminue. En dimension $20$, la boule de rayon $1$ n'occupe presque rien, alors qu'un cube de côté $1$ a toujours pour volume $1$.
