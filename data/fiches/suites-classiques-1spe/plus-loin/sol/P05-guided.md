Une suite qui vérifie $(R)$ est entièrement fixée par ses deux premiers termes. Il suffit donc de fabriquer, avec des suites géométriques, une suite qui vérifie $(R)$ et qui commence par ~0~ et ~1~.

1.
   a. L'équation s'écrit ~x^2-x-1=0~. Son discriminant vaut $\Delta=(-1)^2-4\times1\times(-1)=5$. Il est strictement positif : il y a deux solutions.

      $$\begin{align*} \phi &= \dfrac{1+\sqrt{5}}{2}\approx1.618 \\ \psi &= \dfrac{1-\sqrt{5}}{2}\approx-0.618 \end{align*}$$

   b. On multiplie les deux membres de $\phi^2=\phi+1$ par $\phi^n$ :

      $$\phi^{n+2}=\phi^{n+1}+\phi^n$$

      C'est la relation $(R)$ pour la suite $(\phi^n)$. Le nombre $\psi$ est solution de la même équation, donc $\psi^2=\psi+1$. En multipliant par $\psi^n$, on obtient $\psi^{n+2}=\psi^{n+1}+\psi^n$ : la suite $(\psi^n)$ vérifie aussi $(R)$.

2.
   a. On utilise la question 1) b), puis on regroupe les termes :

      $$\begin{align*} w_{n+2} &= A\phi^{n+2}+B\psi^{n+2} \\ &= A(\phi^{n+1}+\phi^n)+B(\psi^{n+1}+\psi^n) \\ &= (A\phi^{n+1}+B\psi^{n+1})+(A\phi^n+B\psi^n) \\ &= w_{n+1}+w_n \end{align*}$$

   b. ~w_0=A+B~ et $w_1=A\phi+B\psi$. La condition ~w_0=0~ donne ~B=-A~. La condition ~w_1=1~ s'écrit alors $A(\phi-\psi)=1$. Or :

      $$\phi-\psi=\dfrac{1+\sqrt{5}}{2}-\dfrac{1-\sqrt{5}}{2}=\sqrt{5}$$

      Donc $A=\dfrac{1}{\sqrt{5}}$ et $B=-\dfrac{1}{\sqrt{5}}$.

   c. Avec ces valeurs, $w_n=\dfrac{\phi^n-\psi^n}{\sqrt{5}}$. Les suites ~(w_n)~ et $(F_n)$ ont les mêmes deux premiers termes, ~0~ et ~1~.

      Si $w_n=F_n$ et $w_{n+1}=F_{n+1}$ à un certain rang, alors $w_{n+2}=w_{n+1}+w_n=F_{n+1}+F_n=F_{n+2}$ : l'égalité passe au terme suivant. De proche en proche, tous les termes sont égaux :

      $$F_n=\dfrac{\phi^n-\psi^n}{\sqrt{5}}$$

3.
   a. On a $|\psi|\approx0.618$, donc $|\psi|<1$ et $|\psi^n|\leqslant1$ pour tout entier naturel ~n~. De plus $\sqrt{5}>2$, donc $\dfrac{1}{\sqrt{5}}<\dfrac{1}{2}$. Ainsi :

      $$\left|\dfrac{\psi^n}{\sqrt{5}}\right|\leqslant\dfrac{1}{\sqrt{5}}<\dfrac{1}{2}$$

      D'après la formule de Binet, $\dfrac{\phi^n}{\sqrt{5}}-F_n=\dfrac{\psi^n}{\sqrt{5}}$. L'entier $F_n$ est donc à une distance strictement inférieure à $\dfrac{1}{2}$ de $\dfrac{\phi^n}{\sqrt{5}}$ : c'est **l'entier le plus proche**.

   b. À la calculatrice :

      $$\dfrac{\phi^{20}}{\sqrt{5}}\approx6765.00003$$

      $$\dfrac{\phi^{30}}{\sqrt{5}}\approx832040.0000002$$

      Donc **$F_{20}=6765$** et **$F_{30}=832040$**.

4. On remplace $F_{n+1}$ et $F_n$ par la formule de Binet :

   $$\begin{align*} F_{n+1}-\phi F_n &= \dfrac{\phi^{n+1}-\psi^{n+1}-\phi^{n+1}+\phi\psi^n}{\sqrt{5}} \\ &= \dfrac{\psi^n(\phi-\psi)}{\sqrt{5}} \\ &= \psi^n \end{align*}$$

   car $\phi-\psi=\sqrt{5}$. Pour ~n>=1~, $F_n$ n'est pas nul. On divise par $F_n$ :

   $$\dfrac{F_{n+1}}{F_n}-\phi=\dfrac{\psi^n}{F_n}$$

   Comme $|\psi|<1$, le nombre $\psi^n$ se rapproche de ~0~, tandis que $F_n\geqslant1$. L'écart se rapproche donc de ~0~ : **le quotient de deux termes consécutifs se rapproche du nombre d'or $\phi\approx1.618034$**. Par exemple :

   $$\begin{align*} \dfrac{F_6}{F_5} &= \dfrac{8}{5}=1.6 \\ \dfrac{F_{11}}{F_{10}} &= \dfrac{89}{55}\approx1.61818 \\ \dfrac{F_{16}}{F_{15}} &= \dfrac{987}{610}\approx1.618033 \end{align*}$$
