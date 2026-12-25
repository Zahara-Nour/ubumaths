Une intégration par parties relie $W_{n+2}$ à $W_n$ ; un encadrement donne ensuite la limite du quotient de deux termes voisins.

1. On pose $u(x)=\sin^{n+1}x$ et $v(x)=-\cos x$. Ces fonctions sont dérivables, à dérivées continues : $u'(x)=(n+1)\cos x\sin^nx$ et $v'(x)=\sin x$. Donc :

   $$W_{n+2}=\left[-\cos x\sin^{n+1}x\right]_0^{\pi/2}+(n+1)J$$

   avec :

   $$J=\displaystyle\int_0^{\pi/2}\cos^2x\sin^nx\,\mathrm{d}x$$

   Le crochet est nul, car $\cos\dfrac{\pi}{2}=0$ et $\sin0=0$, avec $n+1\geqslant1$. Comme $\cos^2x=1-\sin^2x$, la linéarité donne $J=W_n-W_{n+2}$. Donc :

   $$W_{n+2}=(n+1)(W_n-W_{n+2})$$

   D'où $(n+2)W_{n+2}=(n+1)W_n$. **On divise par $n+2$ : $W_{n+2}=\dfrac{n+1}{n+2}W_n$.**

2. Pour tout ~x~ de $\left[0\,;\dfrac{\pi}{2}\right]$, $0\leqslant\sin x\leqslant1$, donc $\sin^{n+1}x\leqslant\sin^nx$. Ces fonctions sont continues et $0\leqslant\dfrac{\pi}{2}$ : on intègre, et $W_{n+1}\leqslant W_n$. **La suite $(W_n)$ est décroissante.**

   On a $W_0=\dfrac{\pi}{2}$ et $W_1=\left[-\cos x\right]_0^{\pi/2}=1$ : ces deux termes sont strictement positifs. D'après la question 1), si $W_n>0$, alors $W_{n+2}>0$. De proche en proche, à partir de $W_0$ pour les rangs pairs et de $W_1$ pour les rangs impairs, **tous les termes sont strictement positifs**.

   On divise $W_{n+2}\leqslant W_{n+1}\leqslant W_n$ par $W_n$, qui est strictement positif :

   $$\dfrac{n+1}{n+2}\leqslant\dfrac{W_{n+1}}{W_n}\leqslant1$$

   Or $\dfrac{n+1}{n+2}=1-\dfrac{1}{n+2}$ tend vers ~1~. D'après le théorème des gendarmes, **$\dfrac{W_{n+1}}{W_n}$ tend vers ~1~**.

3.
   a. On pose $q_n=\dfrac{W_{2n+1}}{W_{2n}}$. On a $q_0=\dfrac{W_1}{W_0}=\dfrac{2}{\pi}$. Pour tout $n\geqslant1$, la question 1), appliquée à $2n-1$ puis à $2n-2$, donne :

      $$\begin{align*} W_{2n+1} &= \dfrac{2n}{2n+1}W_{2n-1} \\ W_{2n} &= \dfrac{2n-1}{2n}W_{2n-2} \end{align*}$$

      On divise la première égalité par la seconde :

      $$q_n=\dfrac{2n\times2n}{(2n-1)(2n+1)}\times q_{n-1}$$

      Pour passer de $q_{n-1}$ à $q_n$, on multiplie donc par le dernier facteur de $P_n$. En partant de $q_0$, on obtient $q_n=P_n\times q_0=\dfrac{2}{\pi}P_n$. **Donc $P_n=\dfrac{\pi}{2}\times\dfrac{W_{2n+1}}{W_{2n}}$.**

      D'après la question 2), au rang $2n$, ce quotient tend vers ~1~. **La suite $(P_n)$ tend vers $\dfrac{\pi}{2}$** : c'est le produit de Wallis.
   b. L'encadrement de la question 2), au rang $2n$, donne :

      $$1-\dfrac{1}{2n+2}\leqslant\dfrac{2P_n}{\pi}\leqslant1$$

      On multiplie par $\pi$, qui est strictement positif, et on obtient $0\leqslant\pi-2P_n\leqslant\dfrac{\pi}{2n+2}$. Il suffit donc que $\dfrac{\pi}{2n+2}<0.001$, c'est-à-dire $2n+2>1\,000\pi$, soit $n>500\pi-1\approx1\,569.8$. **L'entier $n=1\,570$ convient.**

      **La méthode est lente** : cet encadrement demande plus de $1\,500$ facteurs pour une erreur inférieure à ~0.001~.
