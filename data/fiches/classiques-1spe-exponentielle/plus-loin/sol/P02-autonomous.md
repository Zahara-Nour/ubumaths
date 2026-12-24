L'idée est de partir d'une inégalité très simple, $\mathrm{e}^t>t$, et d'en tirer des inégalités de plus en plus fortes.

1. On obtient :

   | $x$ | $x^{10}$ | $\mathrm{e}^x$ |
   | --- | --- | --- |
   | $10$ | $10^{10}$ | $2.20\times10^4$ |
   | $35$ | $2.76\times10^{15}$ | $1.59\times10^{15}$ |
   | $36$ | $3.66\times10^{15}$ | $4.31\times10^{15}$ |

   La puissance est loin devant en ~10~, encore devant en ~35~, mais l'exponentielle est passée devant en ~36~. On conjecture qu'elle y reste, et qu'elle finit par l'emporter sur toutes les puissances.

2. On étudie trois différences sur $[0\,;+\infty[$.

   **Première inégalité.** Soit $f(x)=\mathrm{e}^x-x$. Pour ~x>=0~, $f'(x)=\mathrm{e}^x-1\geqslant0$, donc ~f~ est croissante et ~f(x)>=f(0)=1~. Ainsi ~f(x)>0~ : $\mathrm{e}^x>x$.

   **Deuxième inégalité.** Soit $g(x)=\mathrm{e}^x-\dfrac{x^2}{2}$. Alors $g'(x)=\mathrm{e}^x-x>0$ d'après la première inégalité, donc ~g~ est croissante et ~g(x)>=g(0)=1~. Ainsi $\mathrm{e}^x>\dfrac{x^2}{2}$.

   **Troisième inégalité.** Soit $k(x)=\mathrm{e}^x-\dfrac{x^3}{6}$. Alors $k'(x)=\mathrm{e}^x-\dfrac{x^2}{2}>0$ d'après la deuxième inégalité, donc $k$ est croissante et $k(x)\geqslant k(0)=1$. Ainsi $\mathrm{e}^x>\dfrac{x^3}{6}$.

   Pour ~x>0~, on divise la troisième inégalité par ~x^2~, qui est strictement positif :

   $$\dfrac{\mathrm{e}^x}{x^2}>\dfrac{x}{6}$$

   Soit ~A>0~. Si **~x>=6A~**, alors ~x/6>=A~, donc le quotient dépasse ~A~. Le nombre ~A~ est quelconque : **$\dfrac{\mathrm{e}^x}{x^2}$ tend vers $+\infty$**.

3. Soit ~x>0~. On a $\exp\left(\dfrac{x}{n+1}\right)>\dfrac{x}{n+1}$. Les deux membres sont positifs et $t\mapsto t^{n+1}$ est strictement croissante sur $[0\,;+\infty[$ : on peut élever à la puissance ~n+1~ sans changer l'ordre. Comme $\dfrac{x}{n+1}\times(n+1)=x$ :

   $$\mathrm{e}^x>\dfrac{x^{n+1}}{(n+1)^{n+1}}$$

   On divise par ~x^n~, qui est strictement positif :

   $$\dfrac{\mathrm{e}^x}{x^n}>\dfrac{x}{(n+1)^{n+1}}$$

   Soit ~A>0~. Dès que $x\geqslant(n+1)^{n+1}A$, le quotient de gauche dépasse ~A~. Donc, pour tout entier ~n>=1~, **$\dfrac{\mathrm{e}^x}{x^n}$ tend vers $+\infty$**.

   Le nombre $x^n\,\mathrm{e}^{-x}$ est l'inverse de $\dfrac{\mathrm{e}^x}{x^n}$. En passant aux inverses, l'ordre est renversé :

   $$0<x^n\,\mathrm{e}^{-x}<\dfrac{(n+1)^{n+1}}{x}$$

   L'entier ~n~ est fixé : quand ~x~ devient très grand, le membre de droite est aussi proche de ~0~ qu'on veut. Donc **$x^n\,\mathrm{e}^{-x}$ se rapproche de ~0~**.

4. Avec ~n=10~, on a $\dfrac{\mathrm{e}^x}{x^{10}}>\dfrac{x}{11^{11}}$. Le membre de droite est supérieur ou égal à ~1~ dès que $x\geqslant11^{11}$ : l'inégalité est garantie **à partir de $11^{11}\approx2.85\times10^{11}$**.

   Soit $h(x)=\dfrac{\mathrm{e}^x}{x^{10}}$ pour ~x>0~. On dérive le quotient :

   $$\begin{align*} h'(x) &= \dfrac{\mathrm{e}^x\times x^{10}-\mathrm{e}^x\times10x^9}{x^{20}} \\ &= \dfrac{(x-10)\,\mathrm{e}^x}{x^{11}} \end{align*}$$

   Pour ~x>10~, ~h'(x)>0~ : ~h~ est strictement croissante sur $[10\,;+\infty[$. Donc, si ~x>=36~ :

   $$h(x)\geqslant h(36)=\dfrac{\mathrm{e}^{36}}{36^{10}}\approx1.18$$

   Ainsi ~h(x)>1~ : **$\mathrm{e}^x>x^{10}$ dès que ~x>=36~**.

   La valeur $11^{11}$ **suffit**, mais elle n'est pas nécessaire. La démonstration de la question 3) marche pour toutes les puissances à la fois ; en échange, la valeur qu'elle garantit est loin d'être la meilleure.
