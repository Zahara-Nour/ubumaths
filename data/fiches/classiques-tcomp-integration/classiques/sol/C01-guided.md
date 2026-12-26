On remplace une surface au bord courbe par des rectangles. Quand on étire les largeurs et qu'on réduit les hauteurs dans le même rapport, les aires ne changent pas : tout vient de là.

1.
   a. La fonction $f$ est décroissante sur $[1\,;2]$. Sur chaque intervalle, le rectangle sous la courbe a donc pour hauteur la valeur de $f$ au bord droit, et le rectangle qui la dépasse, la valeur de $f$ au bord gauche. La largeur est $\dfrac{1}{4}$ et les abscisses sont $1$, $\dfrac{5}{4}$, $\dfrac{6}{4}$, $\dfrac{7}{4}$ et $\dfrac{8}{4}$. La somme basse est :

      $$\begin{align*} \dfrac{1}{4}\left(\dfrac{4}{5}+\dfrac{4}{6}+\dfrac{4}{7}+\dfrac{4}{8}\right) &= \dfrac{1}{5}+\dfrac{1}{6}+\dfrac{1}{7}+\dfrac{1}{8} \\ &= \dfrac{533}{840}\approx0.6345 \end{align*}$$

      La somme haute est :

      $$\begin{align*} \dfrac{1}{4}\left(1+\dfrac{4}{5}+\dfrac{4}{6}+\dfrac{4}{7}\right) &= \dfrac{1}{4}+\dfrac{1}{5}+\dfrac{1}{6}+\dfrac{1}{7} \\ &= \dfrac{319}{420}\approx0.7595 \end{align*}$$

      On arrondit la borne du bas par défaut et celle du haut par excès : **$0.634\leqslant A(1\,;2)\leqslant0.760$**.

   b. La largeur est $\dfrac{1}{n}$. Les abscisses sont $1+\dfrac{i}{n}=\dfrac{n+i}{n}$, pour $i$ allant de $0$ à $n$. En chacune, $f$ vaut $\dfrac{n}{n+i}$. Un rectangle de cette hauteur a pour aire $\dfrac{1}{n}\times\dfrac{n}{n+i}=\dfrac{1}{n+i}$.

      Pour la somme basse, on prend les bords droits : $i$ va de $1$ à $n$. Pour la somme haute, on prend les bords gauches : $i$ va de $0$ à $n-1$. **On obtient les deux formules.**

   c. Les deux sommes ont les mêmes termes, sauf le premier de $S_n$ et le dernier de $s_n$ :

      $$S_n-s_n=\dfrac{1}{n}-\dfrac{1}{2n}=\dfrac{1}{2n}$$

      On veut $\dfrac{1}{2n}\leqslant0.001$, c'est-à-dire $2n\geqslant1\,000$. **Il suffit de prendre $n=500$.**

2.
   a. Le premier rectangle a pour aire $\dfrac{q-p}{p}$. Le second a pour aire :

      $$(kq-kp)\times\dfrac{1}{kp}=\dfrac{k(q-p)}{kp}=\dfrac{q-p}{p}$$

      **Les deux aires sont égales** : la largeur est multipliée par $k$ et la hauteur est divisée par $k$. De même, avec les hauteurs $\dfrac{1}{q}$ et $\dfrac{1}{kq}$, les deux aires sont égales à $\dfrac{q-p}{q}$.

   b. Quand on multiplie par $k$ les abscisses qui découpent $[a\,;b]$, on obtient celles qui découpent $[ka\,;kb]$. Chaque rectangle de la première figure correspond donc à un rectangle de la seconde, de même aire d'après la question a). **En additionnant, on trouve la même somme basse et la même somme haute.**

   c. Comme à la question 1), les deux sommes ont les mêmes termes, sauf deux : le rectangle le plus haut, de hauteur $\dfrac{1}{a}$, et le plus bas, de hauteur $\dfrac{1}{b}$. La largeur est $\dfrac{b-a}{n}$, donc **l'écart est $\dfrac{b-a}{n}\left(\dfrac{1}{a}-\dfrac{1}{b}\right)$**.

      Les nombres $A(a\,;b)$ et $A(ka\,;kb)$ sont tous les deux compris entre la somme basse et la somme haute. Leur différence, en valeur absolue, est donc inférieure ou égale à cet écart, et cela pour tout $n$. Or l'écart tend vers $0$ quand $n$ tend vers $+\infty$. La différence ne dépend pas de $n$ : elle est nulle. **Donc $A(ka\,;kb)=A(a\,;b)$.**

   d. On a $3=3\times1$ et $6=3\times2$. De même, $10=10\times1$ et $20=10\times2$. **Les trois aires sont égales.** La troisième surface est dix fois plus large que la première, mais dix fois moins haute.

3.
   a. D'après la relation de Chasles, $A(1\,;xy)=A(1\,;x)+A(x\,;xy)$. On applique la question 2) avec $k=x$ : $A(x\,;xy)=A(1\,;y)$. **Donc $L(xy)=L(x)+L(y)$.** Si $x=1$ ou $y=1$, l'égalité est encore vraie, car $L(1)=0$.

      **Quand les abscisses se multiplient, les aires s'ajoutent.**

   b. Sur $[1\,;2]$, la courbe est au-dessus de la droite d'équation $y=\dfrac{1}{2}$. L'aire $L(2)$ est donc supérieure ou égale à celle d'un rectangle de largeur $1$ et de hauteur $\dfrac{1}{2}$ : **$L(2)\geqslant\dfrac{1}{2}$**.

      D'après la question a), $L(2^{n+1})=L(2^n\times2)=L(2^n)+L(2)$ : on ajoute $L(2)$ chaque fois que l'exposant augmente de $1$. En partant de $L(2^1)=L(2)$, on obtient de proche en proche **$L(2^n)=n\,L(2)$**.

   c. On a $1\,024=2^{10}$, donc $L(1\,024)=10L(2)\geqslant10\times\dfrac{1}{2}$. **Donc $L(1\,024)\geqslant5$.**

      Plus généralement, $L(2^n)\geqslant\dfrac{n}{2}$, et $\dfrac{n}{2}$ tend vers $+\infty$. **L'aire dépasse donc n'importe quel nombre fixé**, bien que la courbe se rapproche de l'axe. Mais elle grandit très lentement : pour être sûr de dépasser $5$, on est allé jusqu'à l'abscisse $1\,024$.

4.
   a. La fonction $f$ est continue et positive sur $[a\,;b]$, et $\ln$ est une primitive de $f$ sur $]0\,;+\infty[$. Donc :

      $$\begin{align*} A(a\,;b) &= \displaystyle\int_a^b\dfrac{1}{x}\,\mathrm{d}x=\left[\ln(x)\right]_a^b \\ &= \ln(b)-\ln(a)=\ln\left(\dfrac{b}{a}\right) \end{align*}$$

      **Donc $A(a\,;b)=\ln\left(\dfrac{b}{a}\right)$.** En particulier, $L(x)=\ln(x)-\ln(1)$, donc **$L(x)=\ln(x)$**. L'égalité de la question 3) a) est la propriété du logarithme : $\ln(xy)=\ln(x)+\ln(y)$.

   b. **$A(ka\,;kb)=\ln\left(\dfrac{kb}{ka}\right)=\ln\left(\dfrac{b}{a}\right)=A(a\,;b)$.**

   c. On résout $\ln(b)=1$. La seule solution est **$b=\mathrm{e}\approx2.718$**. Le nombre $\mathrm{e}$ est l'abscisse où l'aire, comptée à partir de $1$, atteint exactement $1$.

5.
   a. On a $16=2^4$. D'après la question 2), les aires $A(1\,;2)$, $A(2\,;4)$, $A(4\,;8)$ et $A(8\,;16)$ sont égales, car on multiplie chaque fois les deux abscisses par $2$. **Il faut couper aux abscisses $2$, $4$ et $8$.** Chaque part a pour aire $\ln(2)$.

   b. On compare les deux parts :

      $$\begin{align*} A(a\,;\sqrt{ab}) &= \ln(\sqrt{ab})-\ln(a) \\ &= \dfrac{\ln(a)+\ln(b)}{2}-\ln(a) \\ &= \dfrac{\ln(b)-\ln(a)}{2} \end{align*}$$

      C'est la moitié de $A(a\,;b)$. L'autre part est donc aussi égale à la moitié. **La droite d'abscisse $\sqrt{ab}$ coupe bien la surface en deux parts de même aire.**

      Entre $1$ et $100$, on coupe à l'abscisse $\sqrt{100}$, c'est-à-dire **à l'abscisse $10$**, très loin du milieu de l'intervalle, qui est $50.5$. La surface est beaucoup plus haute à gauche.

6.
   a. On multiplie chaque fois la largeur par la hauteur du rectangle.

      - Rectangle 1 : $1\times\dfrac{1}{2}=\dfrac{1}{2}=\dfrac{1}{1\times2}$.
      - Rectangle 2 : $\dfrac{1}{2}\times\left(\dfrac{2}{3}-\dfrac{1}{2}\right)=\dfrac{1}{2}\times\dfrac{1}{6}=\dfrac{1}{12}=\dfrac{1}{3\times4}$.
      - Rectangle 3 : $\dfrac{1}{4}\times\left(\dfrac{4}{5}-\dfrac{2}{3}\right)=\dfrac{1}{4}\times\dfrac{2}{15}=\dfrac{1}{30}=\dfrac{1}{5\times6}$.
      - Rectangle 4 : $\dfrac{1}{4}\times\left(\dfrac{4}{7}-\dfrac{1}{2}\right)=\dfrac{1}{4}\times\dfrac{1}{14}=\dfrac{1}{56}=\dfrac{1}{7\times8}$.

      La somme est :

      $$\dfrac{420+70+28+15}{840}=\dfrac{533}{840}$$

      D'après la question 1) a), $s_4=\dfrac{533}{840}$. **La somme des quatre aires est bien égale à $s_4$.**

   b. D'après la question 4), $A(1\,;2)=\ln(2)$. D'après la question 1), $s_n\leqslant\ln(2)\leqslant S_n$ et $S_n=s_n+\dfrac{1}{2n}$. On soustrait $s_n$ : **$0\leqslant\ln(2)-s_n\leqslant\dfrac{1}{2n}$**.

      Quand $n$ tend vers $+\infty$, $\dfrac{1}{2n}$ tend vers $0$. D'après le théorème des gendarmes, $\ln(2)-s_n$ tend vers $0$. **Donc $s_n$ tend vers $\ln(2)$** : les rectangles de Brouncker finissent par remplir toute la surface.

   c. Le terme numéro $i$ est $\dfrac{1}{(2i-1)\times2i}$ :

      ```python
      def brouncker(n):
          s = 0
          for i in range(1, n + 1):
              s = s + 1 / ((2*i - 1) * 2*i)
          return s
      ```

      Pour $n=1\,000$, on obtient environ **$0.692897$**. D'après la question b), l'erreur est positive et inférieure ou égale à $\dfrac{1}{2\,000}=0.0005$. **On est donc sûr que $0.6928<\ln(2)<0.6934$.** La calculatrice donne $\ln(2)\approx0.693147$.
