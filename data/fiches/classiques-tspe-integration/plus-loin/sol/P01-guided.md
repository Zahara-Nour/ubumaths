Une somme de Riemann est une aire de rectangles, proche de l'aire sous la courbe : sa limite est une intégrale, que l'on calcule avec une primitive.

1.
   a. Pour $n=4$ :

      $$\begin{align*} R(4) &= \dfrac{1}{4}\left(\dfrac{1}{16}+\dfrac{4}{16}+\dfrac{9}{16}+\dfrac{16}{16}\right) \\ &= \dfrac{1}{4}\times\dfrac{30}{16} \\ &= \dfrac{15}{32} \end{align*}$$

      Pour $n=10$, la somme $1^2+2^2+\ldots+10^2$ vaut $385$, donc :

      $$R(10)=\dfrac{1}{10}\times\dfrac{385}{100}=0.385$$

      **$R(4)=\dfrac{15}{32}\approx0.469$ et $R(10)=0.385$.**

   b. Une primitive de $x\mapsto x^2$ est $x\mapsto\dfrac{x^3}{3}$, donc :

      $$\int_0^1 x^2\,\mathrm{d}x=\left[\dfrac{x^3}{3}\right]_0^1=\dfrac{1}{3}$$

      Les deux sommes sont plus grandes que **l'intégrale, égale à $\dfrac{1}{3}$** : les rectangles dépassent au-dessus de la courbe. La seconde est plus proche.

2.
   a. La fonction $f$ est croissante. Donc, pour tout $x$ de $\left[\dfrac{k-1}{n}\,;\dfrac{k}{n}\right]$ :

      $$f\left(\dfrac{k-1}{n}\right)\leqslant f(x)\leqslant f\left(\dfrac{k}{n}\right)$$

      Les bornes sont dans l'ordre croissant et les fonctions sont continues : on intègre ces inégalités sur l'intervalle. À gauche et à droite, on intègre une constante sur un intervalle de longueur $\dfrac{1}{n}$ : on obtient cette constante multipliée par $\dfrac{1}{n}$. **C'est l'encadrement demandé.**

   b. On additionne les encadrements obtenus pour $k=1$, $k=2$, …, $k=n$.

      Au milieu, d'après la relation de Chasles, on obtient $\displaystyle\int_0^1 f(x)\,\mathrm{d}x$.

      À droite, on obtient $R(n)$.

      À gauche, les valeurs de $f$ vont de $f(0)$ à $f\left(\dfrac{n-1}{n}\right)$. Par rapport à $R(n)$, il y a $f(0)$ en plus et $f\left(\dfrac{n}{n}\right)=f(1)$ en moins : on obtient $R(n)-\dfrac{f(1)-f(0)}{n}$.

      Ainsi :

      $$R(n)-\dfrac{f(1)-f(0)}{n}\leqslant\int_0^1 f(x)\,\mathrm{d}x\leqslant R(n)$$

      L'inégalité de droite donne $R(n)-\displaystyle\int_0^1 f(x)\,\mathrm{d}x\geqslant0$. Celle de gauche donne $R(n)-\displaystyle\int_0^1 f(x)\,\mathrm{d}x\leqslant\dfrac{f(1)-f(0)}{n}$. **L'encadrement est démontré.**

      Le nombre $f(1)-f(0)$ ne dépend pas de $n$, donc $\dfrac{f(1)-f(0)}{n}$ tend vers $0$. D'après le théorème des gendarmes, la différence tend vers $0$ :

      $$\lim\limits_{n \to +\infty} R(n)=\int_0^1 f(x)\,\mathrm{d}x$$

   c. La fonction $-f$ est continue et croissante. Ses sommes de Riemann sont les nombres $-R(n)$. D'après la question b), $-R(n)$ tend vers $\displaystyle\int_0^1 (-f(x))\,\mathrm{d}x$, qui est égal à $-\displaystyle\int_0^1 f(x)\,\mathrm{d}x$ par linéarité. **Donc $R(n)$ tend encore vers $\displaystyle\int_0^1 f(x)\,\mathrm{d}x$.**

3.
   a. On met $\dfrac{1}{n}$ en facteur :

      $$\begin{align*} & \dfrac{1^2+2^2+\ldots+n^2}{n^3} \\ &= \dfrac{1}{n}\left(\left(\dfrac{1}{n}\right)^2+\left(\dfrac{2}{n}\right)^2+\ldots+\left(\dfrac{n}{n}\right)^2\right) \end{align*}$$

      C'est la somme de Riemann de la fonction $x\mapsto x^2$, continue et croissante sur $[0\,;1]$. D'après la question 2) b), **la limite est $\displaystyle\int_0^1 x^2\,\mathrm{d}x=\dfrac{1}{3}$**.

   b. De même, $n^{p+1}=n\times n^p$, donc :

      $$\begin{align*} & \dfrac{1^p+2^p+\ldots+n^p}{n^{p+1}} \\ &= \dfrac{1}{n}\left(\left(\dfrac{1}{n}\right)^p+\left(\dfrac{2}{n}\right)^p+\ldots+\left(\dfrac{n}{n}\right)^p\right) \end{align*}$$

      C'est la somme de Riemann de la fonction $x\mapsto x^p$, continue et croissante sur $[0\,;1]$. Sa limite est :

      $$\int_0^1 x^p\,\mathrm{d}x=\left[\dfrac{x^{p+1}}{p+1}\right]_0^1=\dfrac{1}{p+1}$$

      **La limite est $\dfrac{1}{p+1}$.** Pour $p=2$, on retrouve $\dfrac{1}{3}$.

4.
   a. Sur $]0\,;1]$, la fonction racine carrée est dérivable. On dérive un produit :

      $$\begin{align*} F'(x) &= \dfrac{2}{3}\left(\sqrt{x}+x\times\dfrac{1}{2\sqrt{x}}\right) \\ &= \dfrac{2}{3}\left(\sqrt{x}+\dfrac{\sqrt{x}}{2}\right) \\ &= \dfrac{2}{3}\times\dfrac{3}{2}\sqrt{x} \\ &= \sqrt{x} \end{align*}$$

      En admettant l'égalité en $0$, $F$ est une primitive de la fonction racine carrée sur $[0\,;1]$, donc :

      $$\int_0^1 \sqrt{x}\,\mathrm{d}x=F(1)-F(0)=\dfrac{2}{3}$$

   b. On a $\dfrac{\sqrt{k}}{\sqrt{n}}=\sqrt{\dfrac{k}{n}}$ pour chaque entier $k$ de $1$ à $n$. Donc :

      $$\begin{align*} \dfrac{S(n)}{n\sqrt{n}} &= \dfrac{1}{n}\left(\dfrac{\sqrt{1}}{\sqrt{n}}+\ldots+\dfrac{\sqrt{n}}{\sqrt{n}}\right) \\ &= \dfrac{1}{n}\left(\sqrt{\dfrac{1}{n}}+\ldots+\sqrt{\dfrac{n}{n}}\right) \end{align*}$$

      C'est la somme de Riemann de la fonction racine carrée, continue et croissante sur $[0\,;1]$. **Elle tend vers $\dfrac{2}{3}$.**

   c. Pour la fonction racine carrée, $f(1)-f(0)=1$. La question 2) b) donne :

      $$0\leqslant\dfrac{S(n)}{n\sqrt{n}}-\dfrac{2}{3}\leqslant\dfrac{1}{n}$$

      On multiplie par $n\sqrt{n}$, qui est positif :

      $$0\leqslant S(n)-\dfrac{2}{3}n\sqrt{n}\leqslant\sqrt{n}$$

      **C'est l'encadrement demandé.** Pour $n=100$, $n\sqrt{n}=1000$ et $\sqrt{n}=10$, donc $\dfrac{2000}{3}\leqslant S(100)\leqslant\dfrac{2030}{3}$. Ainsi, **$666.6\leqslant S(100)\leqslant676.7$**. La calculatrice donne $S(100)\approx671.46$.

5.
   a. Le logarithme de $P(n)$ est $\dfrac{\ln(a)}{n}$, où $a$ est le produit des $n$ facteurs, tous strictement positifs. Le logarithme d'un produit est la somme des logarithmes :

      $$\begin{align*} & \ln(P(n)) \\ &= \dfrac{1}{n}\left(\ln\left(1+\dfrac{1}{n}\right)+\ldots+\ln\left(1+\dfrac{n}{n}\right)\right) \end{align*}$$

      **C'est la somme de Riemann de la fonction $x\mapsto\ln(1+x)$**, continue sur $[0\,;1]$ car $1+x>0$.

   b. La fonction $G$ est dérivable sur $[0\,;1]$, car $1+x>0$. On dérive un produit :

      $$\begin{align*} G'(x) &= \ln(1+x)+(1+x)\times\dfrac{1}{1+x}-1 \\ &= \ln(1+x) \end{align*}$$

      Donc $G$ est une primitive de $x\mapsto\ln(1+x)$ :

      $$\begin{align*} \int_0^1 \ln(1+x)\,\mathrm{d}x &= G(1)-G(0) \\ &= 2\ln(2)-1 \end{align*}$$

   c. La fonction $x\mapsto\ln(1+x)$ est croissante sur $[0\,;1]$. D'après la question 2) b), $\ln(P(n))$ tend vers $2\ln(2)-1$. La fonction exponentielle est continue, donc $P(n)=\mathrm{e}^{\ln(P(n))}$ tend vers :

      $$\mathrm{e}^{2\ln(2)-1}=\dfrac{\left(\mathrm{e}^{\ln(2)}\right)^2}{\mathrm{e}}=\dfrac{4}{\mathrm{e}}$$

      **$P(n)$ tend vers $\dfrac{4}{\mathrm{e}}\approx1.4715$.**

6.
   a. Quand `c` vaut $1$, on calcule $f\left(\dfrac{k}{n}\right)$ : c'est la valeur **au bord droit**, et le programme renvoie $R(n)$. Quand `c` vaut $0.5$, on calcule $f\left(\dfrac{k-0.5}{n}\right)$ : c'est la valeur **au milieu** de l'intervalle.

   b. Le programme donne les écarts suivants, en valeur absolue.

      | $n$ | Bord droit | Milieu |
      | --- | --- | --- |
      | $10$ | $5.2\times10^{-2}$ | $8.3\times10^{-4}$ |
      | $100$ | $5.0\times10^{-3}$ | $8.3\times10^{-6}$ |
      | $1000$ | $5.0\times10^{-4}$ | $8.3\times10^{-8}$ |

      Par exemple, `somme(100, 1)` vaut environ $0.33835$ et `somme(100, 0.5)` environ $0.333325$. Quand $n$ est multiplié par $10$, l'écart est divisé **par environ $10$ au bord droit, et par environ $100$ au milieu**. Avec le même nombre de calculs, **les milieux donnent un résultat bien plus précis**.
