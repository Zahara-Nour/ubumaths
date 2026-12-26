Une intégration par parties relie $W_{n+2}$ à $W_n$ : à partir de $W_0$ et de $W_1$, on connaît toute la suite.

1.
   a. On a $W_0=\displaystyle\int_0^{\pi/2}1\,\mathrm{d}x$, donc **$W_0=\dfrac{\pi}{2}$**. De plus, $W_1=\left[-\cos x\right]_0^{\pi/2}=0-(-1)$, donc **$W_1=1$**.
   b. Pour tout ~x~ de $\left[0\,;\dfrac{\pi}{2}\right]$, $0\leqslant\sin x\leqslant1$. On multiplie $\sin x\leqslant1$ par $\sin^nx$, qui est positif : $\sin^{n+1}x\leqslant\sin^nx$. Ces fonctions sont continues et $0\leqslant\dfrac{\pi}{2}$ : on intègre cette inégalité, et $W_{n+1}\leqslant W_n$. **La suite $(W_n)$ est décroissante.**
   c. La fonction sinus est croissante sur $\left[0\,;\dfrac{\pi}{2}\right]$ et $\sin\dfrac{\pi}{6}=\dfrac{1}{2}$ : **pour $x\geqslant\dfrac{\pi}{6}$, on a $\sin x\geqslant\dfrac{1}{2}$**, donc $\sin^nx\geqslant\dfrac{1}{2^n}$.

      D'après la relation de Chasles, $W_n$ est la somme de l'intégrale de ~0~ à $\dfrac{\pi}{6}$, qui est positive, et de l'intégrale de $\dfrac{\pi}{6}$ à $\dfrac{\pi}{2}$. On intègre l'inégalité précédente sur cet intervalle, de longueur $\dfrac{\pi}{3}$ :

      $$W_n\geqslant\displaystyle\int_{\pi/6}^{\pi/2}\sin^nx\,\mathrm{d}x\geqslant\dfrac{\pi}{3}\times\dfrac{1}{2^n}$$

      Le dernier nombre est strictement positif : **$W_n>0$**.

2.
   a. On pose $u(x)=\sin^{n+1}x$ et $v(x)=-\cos x$. Ces fonctions sont dérivables, à dérivées continues : $u'(x)=(n+1)\cos x\sin^nx$ et $v'(x)=\sin x$. Donc :

      $$W_{n+2}=\left[-\cos x\sin^{n+1}x\right]_0^{\pi/2}+(n+1)J$$

      avec :

      $$J=\displaystyle\int_0^{\pi/2}\cos^2x\sin^nx\,\mathrm{d}x$$

      Le crochet est nul, car $\cos\dfrac{\pi}{2}=0$ et $\sin0=0$, avec $n+1\geqslant1$. Comme $\cos^2x=1-\sin^2x$, la linéarité donne $J=W_n-W_{n+2}$. Donc :

      $$W_{n+2}=(n+1)(W_n-W_{n+2})$$

      D'où $(n+2)W_{n+2}=(n+1)W_n$. On divise par $n+2$, qui n'est pas nul : **$W_{n+2}=\dfrac{n+1}{n+2}W_n$**.
   b. On prend ~n=0~, ~n=1~, ~n=2~, puis ~n=3~ :

      $$\begin{align*} W_2 &= \dfrac{1}{2}W_0=\dfrac{\pi}{4} \\ W_3 &= \dfrac{2}{3}W_1=\dfrac{2}{3} \\ W_4 &= \dfrac{3}{4}W_2=\dfrac{3\pi}{16} \\ W_5 &= \dfrac{4}{5}W_3=\dfrac{8}{15} \end{align*}$$

      La valeur moyenne de $\sin^2$ est $\dfrac{W_2}{\pi/2}=\dfrac{\pi}{4}\times\dfrac{2}{\pi}$. **Elle est égale à $\dfrac{1}{2}$.**

3.
   a. On pose $a_n=(n+1)\times W_n\times W_{n+1}$. D'après la question 2) a), $(n+2)W_{n+2}=(n+1)W_n$. Donc :

      $$\begin{align*} a_{n+1} &= (n+2)\times W_{n+1}\times W_{n+2} \\ &= (n+1)\times W_n\times W_{n+1}=a_n \end{align*}$$

      La suite $(a_n)$ est constante, et $a_0=W_0\times W_1=\dfrac{\pi}{2}$. **Donc $(n+1)\times W_n\times W_{n+1}=\dfrac{\pi}{2}$ pour tout ~n~.**
   b. La suite $(W_n)$ est décroissante : $W_{n+2}\leqslant W_{n+1}\leqslant W_n$. On divise par $W_n$, qui est strictement positif. Comme $\dfrac{W_{n+2}}{W_n}=\dfrac{n+1}{n+2}$, **$\dfrac{n+1}{n+2}\leqslant\dfrac{W_{n+1}}{W_n}\leqslant1$**.

      Or $\dfrac{n+1}{n+2}=1-\dfrac{1}{n+2}$ tend vers ~1~. D'après le théorème des gendarmes, **$\dfrac{W_{n+1}}{W_n}$ tend vers ~1~**.
   c. D'après la question 3) a), $W_n=\dfrac{\pi}{2}\times\dfrac{1}{(n+1)W_{n+1}}$. On multiplie par $n\times W_n$ :

      $$n\times W_n^2=\dfrac{\pi}{2}\times\dfrac{n}{n+1}\times\dfrac{W_n}{W_{n+1}}$$

      Les deux derniers facteurs tendent vers ~1~ : $\dfrac{n}{n+1}=1-\dfrac{1}{n+1}$, et $\dfrac{W_n}{W_{n+1}}$ est l'inverse d'une suite de limite ~1~. **Donc $n\times W_n^2$ tend vers $\dfrac{\pi}{2}$.**

      Comme $W_n>0$, $\sqrt{n}\times W_n$ est la racine carrée de $n\times W_n^2$. La fonction racine carrée est continue en $\dfrac{\pi}{2}$ : **$\sqrt{n}\times W_n$ tend vers $\sqrt{\dfrac{\pi}{2}}\approx1.2533$**.

      Enfin, $W_n=\dfrac{1}{\sqrt{n}}\times(\sqrt{n}\times W_n)$ et $\dfrac{1}{\sqrt{n}}$ tend vers ~0~. **Donc $W_n$ tend vers ~0~.**

4.
   a. **Initialisation.** Pour ~n=1~, les formules donnent $\dfrac{\pi}{2}\times\dfrac{1}{2}=\dfrac{\pi}{4}=W_2$ et $\dfrac{2}{3}=W_3$ : elles sont vraies.

      **Hérédité.** On suppose les deux formules vraies pour un entier $n\geqslant1$. La question 2) a), appliquée à $2n$ puis à $2n+1$, donne :

      $$\begin{align*} W_{2n+2} &= \dfrac{2n+1}{2n+2}W_{2n} \\ W_{2n+3} &= \dfrac{2n+2}{2n+3}W_{2n+1} \end{align*}$$

      Dans la première formule, on ajoute le facteur $2n+1$ au numérateur et $2n+2$ au dénominateur. Dans la seconde, on ajoute $2n+2$ au numérateur et $2n+3$ au dénominateur. Ce sont les formules au rang $n+1$.

      **Conclusion.** Les deux formules sont vraies pour tout $n\geqslant1$.
   b. On divise la seconde formule par la première :

      $$\begin{align*} \dfrac{W_{2n+1}}{W_{2n}} &= \dfrac{2}{\pi}\times\dfrac{2\times4\times\ldots\times2n}{1\times3\times\ldots\times(2n-1)} \\ &\times\dfrac{2\times4\times\ldots\times2n}{3\times5\times\ldots\times(2n+1)} \end{align*}$$

      On regroupe les facteurs de même rang : $\dfrac{2\times2}{1\times3}$, puis $\dfrac{4\times4}{3\times5}$, et ainsi de suite. On obtient $\dfrac{2}{\pi}P_n$. **Donc $P_n=\dfrac{\pi}{2}\times\dfrac{W_{2n+1}}{W_{2n}}$.**

      D'après la question 3) b), appliquée au rang $2n$, ce quotient tend vers ~1~. **La suite $(P_n)$ tend vers $\dfrac{\pi}{2}$** : c'est le produit de Wallis.

5.
   a. Le facteur de rang ~k~ est $\dfrac{2k\times2k}{(2k-1)(2k+1)}=\dfrac{4k^2}{4k^2-1}$ :

      ```python
      def wallis(n):
          P = 1
          for k in range(1, n + 1):
              P = P * 4*k**2 / (4*k**2 - 1)
          return 2 * P
      ```

      **On obtient environ ~3.0677~, puis ~3.1338~, puis ~3.1408~.**
   b. D'après la question 4) b), $\dfrac{2P_n}{\pi}=\dfrac{W_{2n+1}}{W_{2n}}$. La question 3) b), au rang $2n$, donne :

      $$1-\dfrac{1}{2n+2}\leqslant\dfrac{2P_n}{\pi}\leqslant1$$

      On multiplie par $\pi$, qui est strictement positif : $\pi-\dfrac{\pi}{2n+2}\leqslant2P_n\leqslant\pi$. **Donc $0\leqslant\pi-2P_n\leqslant\dfrac{\pi}{2n+2}$.**

      **La méthode est belle, mais lente.** Avec $1\,000$ facteurs, on n'a que deux décimales exactes. L'erreur est à peu près divisée par ~10~ quand ~n~ est multiplié par ~10~ : il faut dix fois plus de calculs pour gagner une décimale.
