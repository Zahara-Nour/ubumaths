L'accroissement $\ln(n+1)-\ln(n)$ est presque égal à $\dfrac{1}{n}$ : la somme ~H(n)~ grandit donc au même rythme que $\ln(n)$, et l'écart entre les deux se stabilise.

1.
   a. La fonction $x\mapsto\ln(1+x)$ est de la forme $\ln(u)$, avec ~u(x)=1+x~ strictement positif sur $]-1\,;+\infty[$. Donc :

      $$\begin{align*} f'(x) &= \dfrac{1}{1+x}-1 \\ &= \dfrac{1-(1+x)}{1+x} \\ &= \dfrac{-x}{1+x} \end{align*}$$

   b. Comme ~1+x>0~, ~f'(x)~ est du signe de ~-x~ : positif sur $]-1\,;0]$, négatif sur $[0\,;+\infty[$. De plus, $f(0)=\ln(1)-0=0$.

      La fonction ~f~ est donc croissante sur $]-1\,;0]$, puis décroissante sur $[0\,;+\infty[$ : son maximum est ~f(0)=0~. Pour tout ~x>-1~, on a donc $f(x)\leqslant0$, c'est-à-dire **$\ln(1+x)\leqslant x$**.

2.
   a. Le nombre $x=\dfrac{1}{n}$ est supérieur à ~-1~, et $1+\dfrac{1}{n}=\dfrac{n+1}{n}$. L'inégalité donne $\ln\left(\dfrac{n+1}{n}\right)\leqslant\dfrac{1}{n}$, donc **$\ln(n+1)-\ln(n)\leqslant\dfrac{1}{n}$**.

   b. Comme $n+1\geqslant2$, on a $x\geqslant-\dfrac{1}{2}>-1$. De plus :

      $$1+x=\dfrac{n+1-1}{n+1}=\dfrac{n}{n+1}$$

      L'inégalité donne $\ln\left(\dfrac{n}{n+1}\right)\leqslant-\dfrac{1}{n+1}$, c'est-à-dire :

      $$\ln(n)-\ln(n+1)\leqslant-\dfrac{1}{n+1}$$

      On multiplie par ~-1~, ce qui change le sens : **$\dfrac{1}{n+1}\leqslant\ln(n+1)-\ln(n)$**.

3.
   a. Comme $\ln(1)=0$, on a **$u_1=1$** et **$v_1=1-\ln(2)\approx0.307$**.

   b. On sait que $H(n+1)-H(n)=\dfrac{1}{n+1}$. Donc :

      $$u_{n+1}-u_n=\dfrac{1}{n+1}-(\ln(n+1)-\ln(n))$$

      D'après la question 2) b), cette différence est négative ou nulle : **la suite ~(u_n)~ est décroissante**.

      De même :

      $$v_{n+1}-v_n=\dfrac{1}{n+1}-(\ln(n+2)-\ln(n+1))$$

      La question 2) a), écrite avec ~n+1~ à la place de ~n~, donne $\ln(n+2)-\ln(n+1)\leqslant\dfrac{1}{n+1}$. La différence est positive ou nulle : **la suite ~(v_n)~ est croissante**.

   c. Les deux termes ~H(n)~ s'éliminent :

      $$\begin{align*} u_n-v_n &= \ln(n+1)-\ln(n) \\ &= \ln\left(\dfrac{n+1}{n}\right) \\ &= \ln\left(1+\dfrac{1}{n}\right) \end{align*}$$

      Comme $1+\dfrac{1}{n}>1$, ce logarithme est positif, donc **$v_n\leqslant u_n$**. Quand ~n~ tend vers $+\infty$, $1+\dfrac{1}{n}$ tend vers ~1~, et $\ln$ est continue en ~1~, donc **$u_n-v_n$ tend vers $\ln(1)=0$**.

   d. La suite ~(v_n)~ est croissante, donc $v_n\geqslant v_1$. Ainsi $u_n\geqslant v_n\geqslant v_1$ : la suite ~(u_n)~ est décroissante et minorée par ~v_1~, donc elle converge.

      La suite ~(u_n)~ est décroissante, donc $v_n\leqslant u_n\leqslant u_1$ : la suite ~(v_n)~ est croissante et majorée par ~u_1~, donc elle converge.

      La différence $u_n-v_n$ tend vers la différence des deux limites. Or elle tend vers ~0~ : **les deux limites sont égales**.

   e. La suite ~(v_n)~ est croissante et converge vers $\gamma$, donc tous ses termes sont inférieurs ou égaux à $\gamma$. La suite ~(u_n)~ est décroissante et converge vers $\gamma$, donc tous ses termes sont supérieurs ou égaux à $\gamma$. Ainsi, **$v_n\leqslant\gamma\leqslant u_n$**.

4.
   a. La suite ~(v_n)~ est croissante, donc $v_n\geqslant v_1>0$, c'est-à-dire $H(n)-\ln(n+1)\geqslant0$. La suite ~(u_n)~ est décroissante, donc $u_n\leqslant u_1=1$, c'est-à-dire $H(n)-\ln(n)\leqslant1$. Ainsi :

      $$\ln(n+1)\leqslant H(n)\leqslant1+\ln(n)$$

   b. Quand ~n~ tend vers $+\infty$, $\ln(n+1)$ tend vers $+\infty$. Comme $H(n)\geqslant\ln(n+1)$, par comparaison :

      $$\lim\limits_{n \to +\infty} H(n)=+\infty$$

      **La somme ne se stabilise pas** : elle dépasse tout nombre fixé, alors que les termes ajoutés tendent vers ~0~.

   c. La fonction $\ln$ est croissante, donc $\ln(n)\leqslant\ln(n+1)\leqslant H(n)$. Ainsi $\ln(n)\leqslant H(n)\leqslant1+\ln(n)$. Pour $n\geqslant2$, $\ln(n)>0$ ; on divise par $\ln(n)$ sans changer le sens :

      $$1\leqslant\dfrac{H(n)}{\ln(n)}\leqslant1+\dfrac{1}{\ln(n)}$$

      Comme $\ln(n)$ tend vers $+\infty$, le membre de droite tend vers ~1~. D'après le théorème des gendarmes, **$\dfrac{H(n)}{\ln(n)}$ tend vers ~1~** : la somme grandit aussi lentement que le logarithme.

5.
   a. À chaque tour, on ajoute l'inverse de `k`.

      ```python
      from math import log

      def encadrer(n):
          H = 0
          for k in range(1, n + 1):
              H = H + 1 / k
          v = H - log(n + 1)
          u = H - log(n)
          return v, u
      ```

   b. On obtient $v_{1000}\approx0.57672$ et $u_{1000}\approx0.57772$. Le nombre $\gamma$ est entre les deux, d'après la question 3) e), et l'écart entre eux est inférieur à ~0.001~. Le nombre ~0.577~ est aussi entre les deux. Donc **$\gamma\approx0.577$ à $10^{-3}$ près**.

6.
   a. Si $H(n)\geqslant100$, alors $1+\ln(n)\geqslant H(n)\geqslant100$, donc $\ln(n)\geqslant99$. La fonction exponentielle est croissante, donc **$n\geqslant e^{99}$**, avec **$e^{99}\approx9.9\times10^{42}$**.

   b. L'ordinateur effectue $10^9$ additions par seconde. Il lui faudrait au moins :

      $$\dfrac{9.9\times10^{42}}{10^9}=9.9\times10^{33}\text{ secondes}$$

      C'est **plus de $10^{16}$ fois l'âge de l'Univers** : aucun ordinateur de ce type n'ira jusque-là.

   c. Si $n\geqslant e^{100}-1$, alors $n+1\geqslant e^{100}$. La fonction $\ln$ est croissante, donc $\ln(n+1)\geqslant100$. Comme $H(n)\geqslant\ln(n+1)$, **on a bien $H(n)\geqslant100$**. L'ordinateur ne peut pas le constater, la démonstration le garantit.
