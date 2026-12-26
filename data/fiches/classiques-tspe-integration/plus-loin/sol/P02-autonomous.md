L'intégration par parties fait passer de l'exposant $n$ à l'exposant $n+1$ en multipliant par $n+1$ : c'est exactement la règle qui définit la factorielle.

1. Pour tout entier $n\geqslant0$ et tout réel $a\geqslant0$, on pose :

   $$I_n(a)=\int_0^a t^n\mathrm{e}^{-t}\,\mathrm{d}t$$

   **Une relation.** On pose $u(t)=t^{n+1}$ et $v'(t)=\mathrm{e}^{-t}$. Alors $u'(t)=(n+1)t^n$ et $v(t)=-\mathrm{e}^{-t}$. Les fonctions $u$ et $v$ sont dérivables sur $[0\,;a]$, à dérivées continues. Donc :

   $$\begin{align*} & I_{n+1}(a) \\ &= \left[-t^{n+1}\mathrm{e}^{-t}\right]_0^a+\int_0^a (n+1)t^n\mathrm{e}^{-t}\,\mathrm{d}t \\ &= -a^{n+1}\mathrm{e}^{-a}+(n+1)I_n(a) \end{align*}$$

   **Récurrence.** On démontre que, pour tout entier $n\geqslant0$, $I_n(a)$ tend vers $n!$ quand $a$ tend vers $+\infty$.

   Pour $n=0$, $I_0(a)=\left[-\mathrm{e}^{-t}\right]_0^a=1-\mathrm{e}^{-a}$, qui tend vers $1=0!$.

   Soit $n\geqslant0$ un entier. On suppose que $I_n(a)$ tend vers $n!$. Par croissance comparée, $a^{n+1}\mathrm{e}^{-a}$ tend vers $0$. La relation montre que $I_{n+1}(a)$ tend vers $(n+1)\times n!=(n+1)!$.

   **Pour tout entier $n\geqslant0$, l'intégrale existe et $F(n)=n!$.**

2. **Une inégalité.** Soit $n$ un entier, $n\geqslant x$. On montre que $0\leqslant t^x\leqslant1+t^n$ pour tout $t\geqslant0$. Une exponentielle est positive et $0^x=0$, donc $t^x\geqslant0$. Si $t=0$, alors $t^x=0$. Si $0<t\leqslant1$, alors $x\ln(t)\leqslant0$, donc $t^x\leqslant1$. Si $t>1$, alors $\ln(t)>0$, donc $x\ln(t)\leqslant n\ln(t)$ et $t^x\leqslant t^n$. Dans tous les cas, $t^x\leqslant1+t^n$.

   **Existence.** On multiplie par $\mathrm{e}^{-t}$, qui est positif, puis on intègre ces fonctions continues entre $0$ et $a$, avec $0\leqslant a$ :

   $$\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t\leqslant I_0(a)+I_n(a)$$

   Les fonctions $I_0$ et $I_n$ sont des primitives de fonctions positives sur $[0\,;+\infty[$, donc elles sont croissantes. Elles sont inférieures ou égales à leurs limites, $1$ et $n!$. Ainsi :

   $$\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t\leqslant1+n!$$

   La fonction $a\mapsto\displaystyle\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t$ est aussi une primitive d'une fonction positive, donc elle est croissante. Elle est majorée par $1+n!$, qui ne dépend pas de $a$, donc elle a une limite finie en $+\infty$ : **l'intégrale $F(x)$ existe**.

   **La relation.** On pose $u(t)=t^{x+1}$ et $v'(t)=\mathrm{e}^{-t}$. Alors $u'(t)=(x+1)t^x$ et $v(t)=-\mathrm{e}^{-t}$. Les fonctions $u$ et $v$ sont dérivables sur $[0\,;a]$, à dérivées continues (résultats admis pour $u$). Comme $0^{x+1}=0$ :

   $$\begin{align*} & \int_0^a t^{x+1}\mathrm{e}^{-t}\,\mathrm{d}t \\ &= -a^{x+1}\mathrm{e}^{-a}+(x+1)\int_0^a t^x\mathrm{e}^{-t}\,\mathrm{d}t \end{align*}$$

   Soit $m$ un entier, $m\geqslant x+1$. L'inégalité ci-dessus donne $0\leqslant a^{x+1}\mathrm{e}^{-a}\leqslant\mathrm{e}^{-a}+a^m\mathrm{e}^{-a}$. Le membre de droite tend vers $0$, par croissance comparée. D'après le théorème des gendarmes, $a^{x+1}\mathrm{e}^{-a}$ tend vers $0$. En faisant tendre $a$ vers $+\infty$, on obtient **$F(x+1)=(x+1)F(x)$**.

   **Deux valeurs.** Avec $x=\dfrac{1}{2}$, puis $x=\dfrac{3}{2}$ :

   $$\begin{align*} F\left(\dfrac{3}{2}\right) &= \dfrac{3}{2}\times\dfrac{\sqrt{\pi}}{2}=\dfrac{3\sqrt{\pi}}{4} \\ F\left(\dfrac{5}{2}\right) &= \dfrac{5}{2}\times\dfrac{3\sqrt{\pi}}{4}=\dfrac{15\sqrt{\pi}}{8} \end{align*}$$

   **$F\left(\dfrac{3}{2}\right)\approx1.329$ et $F\left(\dfrac{5}{2}\right)\approx3.323$.**

3. **Premiers volumes.** On utilise $F(1)=1$, $F(2)=2$, $F(3)=6$ et les deux valeurs précédentes :

   $$\begin{align*} V(2) &= \dfrac{\pi}{1}=\pi \\ V(3) &= \pi\sqrt{\pi}\times\dfrac{4}{3\sqrt{\pi}}=\dfrac{4\pi}{3} \\ V(4) &= \dfrac{\pi^2}{2}\approx4.93 \\ V(5) &= \dfrac{8\pi^2\sqrt{\pi}}{15\sqrt{\pi}}=\dfrac{8\pi^2}{15}\approx5.26 \\ V(6) &= \dfrac{\pi^3}{6}\approx5.17 \end{align*}$$

   On retrouve **l'aire du disque et le volume de la boule de rayon $1$**.

   **Le quotient.** On a $\dfrac{n+2}{2}=\dfrac{n}{2}+1$, donc, d'après la question 2) :

   $$F\left(\dfrac{n+2}{2}\right)=\left(\dfrac{n}{2}+1\right)F\left(\dfrac{n}{2}\right)=\dfrac{n+2}{2}F\left(\dfrac{n}{2}\right)$$

   De plus, $\pi^{\frac{n+2}{2}}=\pi\times\pi^{\frac{n}{2}}$. Donc :

   $$\dfrac{V(n+2)}{V(n)}=\pi\times\dfrac{2}{n+2}=\dfrac{2\pi}{n+2}$$

   **La limite.** Pour $n\geqslant5$, on a $n+2\geqslant7$, donc $\dfrac{V(n+2)}{V(n)}\leqslant\dfrac{2\pi}{7}<0.9$. Pour tout entier $k\geqslant0$, on a donc :

   $$\begin{align*} 0 &< V(5+2k)\leqslant V(5)\times0.9^k \\ 0 &< V(6+2k)\leqslant V(6)\times0.9^k \end{align*}$$

   Comme $0.9^k$ tend vers $0$, ces deux suites tendent vers $0$, d'après le théorème des gendarmes. Elles contiennent tous les nombres $V(n)$ avec $n\geqslant5$ : **$V(n)$ tend vers $0$**. Par exemple, $V(20)=\dfrac{\pi^{10}}{10!}\approx0.026$ : en grande dimension, la boule de rayon $1$ n'occupe presque rien.
