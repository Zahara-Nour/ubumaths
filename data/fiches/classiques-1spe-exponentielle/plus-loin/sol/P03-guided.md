On encadre l'exponentielle entre deux polynômes de plus en plus proches. À chaque étape, le signe d'une dérivée est donné par l'inégalité de l'étape précédente.

1.
   a. $5!=5\times4!=120$. On additionne :

      $$\begin{align*} S_4 &= 1+1+\dfrac{1}{2}+\dfrac{1}{6}+\dfrac{1}{24}=\dfrac{65}{24} \\ S_5 &= \dfrac{65}{24}+\dfrac{1}{120}=\dfrac{326}{120}=\dfrac{163}{60} \end{align*}$$

   b. On dérive terme à terme :

      $$\begin{align*} P_4(x) &= 1+x+\dfrac{x^2}{2}+\dfrac{x^3}{6}+\dfrac{x^4}{24} \\ P_4'(x) &= 0+1+\dfrac{2x}{2}+\dfrac{3x^2}{6}+\dfrac{4x^3}{24} \\ &= 1+x+\dfrac{x^2}{2}+\dfrac{x^3}{6} \end{align*}$$

      C'est bien $P_3(x)$.

   c. Comme $n!=n\times(n-1)!$, on simplifie par ~n~ :

      $$\dfrac{n}{n!}=\dfrac{n}{n\times(n-1)!}=\dfrac{1}{(n-1)!}$$

      Pour tout entier ~k~ de ~1~ à ~n~, le terme $\dfrac{x^k}{k!}$ a donc pour dérivée $\dfrac{k\,x^{k-1}}{k!}=\dfrac{x^{k-1}}{(k-1)!}$ : c'est le terme précédent. Le premier terme, ~1~, a pour dérivée ~0~. Il reste les termes de degré ~0~ à ~n-1~ :

      $$P_n'(x)=1+x+\ldots+\dfrac{x^{n-1}}{(n-1)!}=P_{n-1}(x)$$

2.
   a. Pour ~x>=0~, $\mathrm{e}^x\geqslant\mathrm{e}^0=1$ car l'exponentielle est croissante. Or $P_0(x)=1$ : l'inégalité est vraie pour ~n=0~.

   b. D'après la question 1) c), $D_n'(x)=\mathrm{e}^x-P_{n-1}(x)$. Par hypothèse, ce nombre est positif ou nul pour ~x>=0~, donc $D_n$ est croissante sur $[0\,;+\infty[$. De plus $P_n(0)=1$, donc $D_n(0)=1-1=0$. Pour ~x>=0~, on a donc $D_n(x)\geqslant D_n(0)=0$, c'est-à-dire $\mathrm{e}^x\geqslant P_n(x)$.

      L'inégalité est vraie pour ~n=0~ et elle passe d'un entier au suivant : de proche en proche, **$\mathrm{e}^x\geqslant P_n(x)$ pour tout ~x>=0~ et tout entier naturel ~n~**.

3.
   a. Pour ~n=0~, $P_0(x)=1$ et $1!=1$ : l'inégalité s'écrit $\mathrm{e}^x\leqslant1+3x$.

      On a $g'(x)=\mathrm{e}^x-3$. Sur $[0\,;1]$, $\mathrm{e}^x\leqslant\mathrm{e}^1=\mathrm{e}<3$, donc ~g'(x)<0~ : ~g~ est décroissante. Donc ~g(x)<=g(0)=0~, c'est-à-dire $\mathrm{e}^x\leqslant1+3x$.

   b. On a $Q_n(x)=P_n(x)+\dfrac{3x^{n+1}}{(n+1)!}$. Le dernier terme a pour dérivée :

      $$\dfrac{3(n+1)x^n}{(n+1)!}=\dfrac{3x^n}{n!}$$

      Donc $Q_n'(x)=P_{n-1}(x)+\dfrac{3x^n}{n!}=Q_{n-1}(x)$.

      Soit ~n>=1~. On suppose que $\mathrm{e}^x\leqslant Q_{n-1}(x)$ pour tout ~x~ de $[0\,;1]$. La fonction $x\mapsto\mathrm{e}^x-Q_n(x)$ a pour dérivée $\mathrm{e}^x-Q_{n-1}(x)$, qui est négative ou nulle : cette fonction est décroissante sur $[0\,;1]$. Elle vaut $\mathrm{e}^0-Q_n(0)=1-1=0$ en ~0~. Elle est donc négative ou nulle sur $[0\,;1]$ : $\mathrm{e}^x\leqslant Q_n(x)$.

      L'inégalité est vraie pour ~n=0~ d'après a), et elle passe d'un entier au suivant. De proche en proche, **la majoration est vraie pour tout entier naturel ~n~**.

      Le graphique montre l'exponentielle et deux des polynômes qui la minorent pour ~x>=0~ :

      ```courbe
      x: 0 ; 3
      y: 0 ; 12
      grille: 0.5 ; 2
      f(x) = exp(x)   bleu   nom=C
      p(x) = 1+x   gris pointillé   nom=P_1
      q(x) = 1+x+x^2/2   orange pointillé   nom=P_2
      taille: moyenne
      description: Courbe C de l'exponentielle et, en dessous, les courbes de P_1 et de P_2, la seconde plus proche d'elle.
      ```

4.
   a. Pour ~x=1~, la majoration donne $\mathrm{e}\leqslant S_n+\dfrac{3}{(n+1)!}$, donc $\mathrm{e}-S_n\leqslant\dfrac{3}{(n+1)!}$.

      La minoration, appliquée à l'entier ~n+1~, donne $\mathrm{e}\geqslant S_{n+1}$. Or $S_{n+1}=S_n+\dfrac{1}{(n+1)!}>S_n$. Donc $\mathrm{e}>S_n$. Finalement :

      $$0<\mathrm{e}-S_n\leqslant\dfrac{3}{(n+1)!}$$

   b. On cherche ~n~ tel que $\dfrac{3}{(n+1)!}\leqslant10^{-6}$. Ce quotient diminue quand ~n~ augmente, et :

      - pour ~n=8~ : $\dfrac{3}{9!}=\dfrac{3}{362880}\approx8.3\times10^{-6}$, trop grand ;
      - pour ~n=9~ : $\dfrac{3}{10!}=\dfrac{3}{3628800}\approx8.3\times10^{-7}$.

      Le plus petit entier qui convient est **~n=9~**.

   c. Pour passer de l'inverse de $(k-1)!$ à celui de ~k!~, on divise par ~k~ :

      ```python
      def somme(n):
          s = 1
          t = 1
          for k in range(1, n + 1):
              t = t / k
              s = s + t
          return s
      ```

      `somme(10)` renvoie environ **~2.718281801~**. Or $\mathrm{e}\approx2.718281828$ : l'écart est inférieur à ~3*10^{-8}~.

   d. Pour ~n=10^6~, $\left(1+\dfrac{1}{n}\right)^n\approx2.718280469$ : l'écart avec $\mathrm{e}$ est environ $1.36\times10^{-6}$. Avec un million, on n'a pas encore atteint la précision ~10^{-6}~, alors que la somme $S_n$ l'atteint dès ~n=9~, avec neuf divisions et neuf additions. **La somme des inverses de factorielles est bien plus rapide.**
