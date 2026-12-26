On remplace une surface au bord courbe par des rectangles. Quand on étire les largeurs et qu'on réduit les hauteurs dans le même rapport, les aires ne changent pas : tout vient de là.

1. La largeur de chaque rectangle est $\dfrac{1}{n}$. Les abscisses sont $1+\dfrac{i}{n}=\dfrac{n+i}{n}$, pour $i$ allant de $0$ à $n$. En chacune, $f$ vaut $\dfrac{n}{n+i}$ : un rectangle de cette hauteur a pour aire $\dfrac{1}{n+i}$.

   La fonction $f$ est décroissante. Les rectangles sous la courbe ont donc pour hauteur la valeur de $f$ au bord droit, et les autres, la valeur au bord gauche. On note $s_n$ la somme basse et $S_n$ la somme haute :

   $$\begin{align*} s_n &= \dfrac{1}{n+1}+\dfrac{1}{n+2}+\ldots+\dfrac{1}{2n} \\ S_n &= \dfrac{1}{n}+\dfrac{1}{n+1}+\ldots+\dfrac{1}{2n-1} \end{align*}$$

   Les termes sont les mêmes, sauf le premier de $S_n$ et le dernier de $s_n$. **L'écart est donc $\dfrac{1}{n}-\dfrac{1}{2n}=\dfrac{1}{2n}$.**

   Pour $n=4$, $s_4=\dfrac{533}{840}\approx0.6345$ et $S_4=\dfrac{319}{420}\approx0.7595$. **Donc $0.634\leqslant A(1\,;2)\leqslant0.760$.**

   On veut $\dfrac{1}{2n}\leqslant0.001$. **Il suffit de prendre $n=500$.**

2. On multiplie par $k$ les abscisses qui découpent $[a\,;b]$ : on obtient celles qui découpent $[ka\,;kb]$. Un rectangle de base $[p\,;q]$ et de hauteur $\dfrac{1}{p}$ correspond à un rectangle de base $[kp\,;kq]$ et de hauteur $\dfrac{1}{kp}$, d'aire :

   $$(kq-kp)\times\dfrac{1}{kp}=\dfrac{q-p}{p}$$

   C'est aussi l'aire du premier rectangle. Le calcul est le même avec les hauteurs $\dfrac{1}{q}$ et $\dfrac{1}{kq}$. **Les rectangles des deux figures ont donc les mêmes aires, deux à deux.**

   Ainsi $A(a\,;b)$ et $A(ka\,;kb)$ sont compris entre la même somme basse et la même somme haute. Comme à la question 1), l'écart entre ces sommes est la différence entre le rectangle le plus haut et le plus bas :

   $$\dfrac{b-a}{n}\left(\dfrac{1}{a}-\dfrac{1}{b}\right)$$

   Il tend vers $0$ quand $n$ tend vers $+\infty$. La différence entre $A(a\,;b)$ et $A(ka\,;kb)$ ne dépend pas de $n$ et reste, en valeur absolue, inférieure ou égale à cet écart : elle est nulle. **Donc $A(ka\,;kb)=A(a\,;b)$.**

3. D'après la relation de Chasles, $A(1\,;xy)=A(1\,;x)+A(x\,;xy)$. La question 2), avec $k=x$, donne $A(x\,;xy)=A(1\,;y)$. **Donc $L(xy)=L(x)+L(y)$.** C'est encore vrai si $x=1$ ou $y=1$, car $L(1)=0$. Quand les abscisses se multiplient, les aires s'ajoutent.

   En particulier, $L(2^{n+1})=L(2^n)+L(2)$. De proche en proche, $L(2^n)=n\,L(2)$. Or, sur $[1\,;2]$, la courbe est au-dessus de la droite d'équation $y=\dfrac{1}{2}$ : $L(2)$ est supérieur ou égal à l'aire d'un rectangle de largeur $1$ et de hauteur $\dfrac{1}{2}$. **Donc $L(2^n)\geqslant\dfrac{n}{2}$.**

   On veut $L(x)>1\,000$. Il suffit de prendre $x=2^n$ avec $\dfrac{n}{2}>1\,000$, par exemple $x=2^{2001}$. **Oui, l'aire dépasse $1\,000$, et même n'importe quel nombre fixé**, bien que la courbe se rapproche de l'axe des abscisses.

4.
   a. La fonction $f$ est continue et positive sur $[a\,;b]$, et $\ln$ est une primitive de $f$ sur $]0\,;+\infty[$. Donc :

      $$\begin{align*} A(a\,;b) &= \displaystyle\int_a^b\dfrac{1}{x}\,\mathrm{d}x=\left[\ln(x)\right]_a^b \\ &= \ln(b)-\ln(a)=\ln\left(\dfrac{b}{a}\right) \end{align*}$$

      **Donc $A(a\,;b)=\ln\left(\dfrac{b}{a}\right)$ et $L(x)=\ln(x)$.** On retrouve la propriété : $\ln\left(\dfrac{kb}{ka}\right)=\ln\left(\dfrac{b}{a}\right)$.

      L'égalité $A(1\,;b)=1$ s'écrit $\ln(b)=1$. **La seule solution est $b=\mathrm{e}$.**

   b. On a $16=2^4$. D'après la question 2), $A(1\,;2)=A(2\,;4)=A(4\,;8)=A(8\,;16)$. **Il faut couper aux abscisses $2$, $4$ et $8$.** Chaque part a pour aire $\ln(2)$.

   c. On cherche $c$ entre $a$ et $b$ tel que $A(a\,;c)=A(c\,;b)$ :

      $$\begin{align*} \ln\left(\dfrac{c}{a}\right)=\ln\left(\dfrac{b}{c}\right) &\iff \dfrac{c}{a}=\dfrac{b}{c} \\ &\iff c^2=ab \end{align*}$$

      Comme $c>0$, **il faut couper à l'abscisse $\sqrt{ab}$**. Entre $1$ et $100$, on coupe à l'abscisse **$10$**. Le milieu de l'intervalle est $50.5$ : on coupe beaucoup plus à gauche, là où la courbe est haute.
