L'idée est de partir d'une inégalité très simple, $\mathrm{e}^t>t$, et d'en tirer de proche en proche des inégalités de plus en plus fortes.

1.
   a. On obtient :

      | $x$ | $x^{10}$ | $\mathrm{e}^x$ |
      | --- | --- | --- |
      | $2$ | $1.02\times10^3$ | $7.39$ |
      | $10$ | $10^{10}$ | $2.20\times10^4$ |
      | $35$ | $2.76\times10^{15}$ | $1.59\times10^{15}$ |
      | $36$ | $3.66\times10^{15}$ | $4.31\times10^{15}$ |
      | $50$ | $9.77\times10^{16}$ | $5.18\times10^{21}$ |

   b. En ~x=10~, $x^{10}$ est environ ~450000~ fois plus grand que $\mathrm{e}^x$ : on croirait que la puissance gagne. Mais l'exponentielle passe devant entre ~35~ et ~36~, et en ~50~ elle est déjà environ ~53000~ fois plus grande. Le tableau **suggère** que l'exponentielle l'emporte ; il ne le démontre pas.

2.
   a. $f'(x)=\mathrm{e}^x-1$. Pour ~x>=0~, $\mathrm{e}^x\geqslant\mathrm{e}^0=1$ car l'exponentielle est croissante. Donc ~f'(x)>=0~ : ~f~ est croissante sur $[0\,;+\infty[$. Son minimum est $f(0)=\mathrm{e}^0-0=1$. Ainsi $\mathrm{e}^x-x\geqslant1>0$, donc **$\mathrm{e}^x>x$**.

   b. $g'(x)=\mathrm{e}^x-x$, qui est strictement positif d'après la question a). Donc ~g~ est croissante sur $[0\,;+\infty[$ et, pour ~x>=0~, ~g(x)>=g(0)=1~. Ainsi ~g(x)>0~, c'est-à-dire **$\mathrm{e}^x>\dfrac{x^2}{2}$**.

   c. Soit $k(x)=\mathrm{e}^x-\dfrac{x^3}{6}$. Alors $k'(x)=\mathrm{e}^x-\dfrac{3x^2}{6}=\mathrm{e}^x-\dfrac{x^2}{2}$, qui est strictement positif d'après la question b). Donc $k$ est croissante sur $[0\,;+\infty[$ et $k(x)\geqslant k(0)=1>0$. Ainsi **$\mathrm{e}^x>\dfrac{x^3}{6}$**.

      Pour ~x>0~, on divise les deux membres par ~x^2~, qui est strictement positif :

      $$\dfrac{\mathrm{e}^x}{x^2}>\dfrac{x^3}{6x^2}=\dfrac{x}{6}$$

   d. Soit ~A>0~. Si ~x>=6A~, alors ~x/6>=A~. D'après la question c) :

      $$\dfrac{\mathrm{e}^x}{x^2}>\dfrac{x}{6}\geqslant A$$

      Le quotient dépasse donc ~A~ pour tous les réels ~x>=6A~, et ~A~ est quelconque : **$\dfrac{\mathrm{e}^x}{x^2}$ tend vers $+\infty$** quand ~x~ tend vers $+\infty$. Sur le graphique, la courbe de ce quotient est au-dessus de la droite d'équation ~y=x/6~, qui monte aussi haut qu'on veut.

      ```courbe
      x: 0 ; 6
      y: 0 ; 10
      grille: 1 ; 2
      q(x) = exp(x)/x^2 sur ]0 ; 6]   bleu   nom=C
      d(x) = x/6   orange   nom=d
      taille: moyenne
      description: Courbe C du quotient de exp(x) par le carré de x, entièrement au-dessus de la droite d d'équation y = x/6.
      ```

3.
   a. Pour ~x>0~, le nombre $\dfrac{x}{n+1}$ est positif, donc $\exp\left(\dfrac{x}{n+1}\right)>\dfrac{x}{n+1}$. Les deux membres sont positifs et la fonction $t\mapsto t^{n+1}$ est strictement croissante sur $[0\,;+\infty[$, donc l'ordre est conservé :

      $$\left(\exp\left(\dfrac{x}{n+1}\right)\right)^{n+1}>\left(\dfrac{x}{n+1}\right)^{n+1}$$

      À gauche, l'exposant devient $\dfrac{x}{n+1}\times(n+1)=x$. Donc :

      $$\mathrm{e}^x>\dfrac{x^{n+1}}{(n+1)^{n+1}}$$

   b. On divise par ~x^n~, qui est strictement positif. Comme $\dfrac{x^{n+1}}{x^n}=x$ :

      $$\dfrac{\mathrm{e}^x}{x^n}>\dfrac{x}{(n+1)^{n+1}}$$

      Si $x\geqslant(n+1)^{n+1}A$, le membre de droite est supérieur ou égal à ~A~, donc $\dfrac{\mathrm{e}^x}{x^n}>A$. Le nombre ~A~ est quelconque : pour tout entier ~n>=1~, **$\dfrac{\mathrm{e}^x}{x^n}$ tend vers $+\infty$**. L'exponentielle l'emporte sur toutes les puissances.

   c. On a $x^n\,\mathrm{e}^{-x}=\dfrac{x^n}{\mathrm{e}^x}$ : c'est l'inverse de $\dfrac{\mathrm{e}^x}{x^n}$, et il est strictement positif. La fonction inverse est strictement décroissante sur $]0\,;+\infty[$, donc l'ordre de l'inégalité b) est renversé :

      $$0<x^n\,\mathrm{e}^{-x}<\dfrac{(n+1)^{n+1}}{x}$$

      L'entier ~n~ est fixé, donc $(n+1)^{n+1}$ aussi. Quand ~x~ devient très grand, le quotient de droite est aussi proche de ~0~ qu'on veut : **$x^n\,\mathrm{e}^{-x}$ se rapproche de ~0~**.

4.
   a. Avec ~n=10~, la question 3) b) donne $\dfrac{\mathrm{e}^x}{x^{10}}>\dfrac{x}{11^{11}}$. Le membre de droite est supérieur ou égal à ~1~ dès que $x\geqslant11^{11}$. L'inégalité est donc garantie **à partir de $11^{11}=285311670611$**, soit environ $2.85\times10^{11}$.

   b. On dérive le quotient :

      $$\begin{align*} h'(x) &= \dfrac{\mathrm{e}^x\times x^{10}-\mathrm{e}^x\times10x^9}{(x^{10})^2} \\ &= \dfrac{x^9(x-10)\,\mathrm{e}^x}{x^{20}} \\ &= \dfrac{(x-10)\,\mathrm{e}^x}{x^{11}} \end{align*}$$

      Pour ~x>10~, ~h'(x)>0~ : ~h~ est strictement croissante sur $[10\,;+\infty[$. Donc, si ~x>=36~ :

      $$h(x)\geqslant h(36)=\dfrac{\mathrm{e}^{36}}{36^{10}}\approx1.18$$

      Ainsi ~h(x)>1~, c'est-à-dire **$\mathrm{e}^x>x^{10}$ dès que ~x>=36~**.

      La question a) garantissait l'inégalité seulement à partir de $2.85\times10^{11}$. Ce n'est pas une erreur : ~x>=11^{11}~ **suffit**, mais ce n'est pas nécessaire. Une valeur garantie n'est pas toujours la meilleure.
