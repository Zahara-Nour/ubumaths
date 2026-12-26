L'accroissement $\ln(n+1)-\ln(n)$ est presque égal à $\dfrac{1}{n}$ : la somme ~H(n)~ grandit donc au même rythme que $\ln(n)$, et l'écart entre les deux se stabilise.

1. **L'inégalité.** Soit $f(x)=\ln(1+x)-x$ sur $]-1\,;+\infty[$. On a :

   $$f'(x)=\dfrac{1}{1+x}-1=\dfrac{-x}{1+x}$$

   Comme ~1+x>0~, ~f'(x)~ est du signe de ~-x~ : ~f~ est croissante sur $]-1\,;0]$, puis décroissante sur $[0\,;+\infty[$. Son maximum est ~f(0)=0~. Donc $f(x)\leqslant0$, c'est-à-dire **$\ln(1+x)\leqslant x$ pour tout ~x>-1~**.

   **L'encadrement.** Avec $x=\dfrac{1}{n}$, on a $1+x=\dfrac{n+1}{n}$, donc $\ln(n+1)-\ln(n)\leqslant\dfrac{1}{n}$.

   Avec $x=-\dfrac{1}{n+1}$, on a $x\geqslant-\dfrac{1}{2}>-1$ et $1+x=\dfrac{n}{n+1}$, donc :

   $$\ln(n)-\ln(n+1)\leqslant-\dfrac{1}{n+1}$$

   En multipliant par ~-1~, le sens change : $\dfrac{1}{n+1}\leqslant\ln(n+1)-\ln(n)$. **L'encadrement est démontré.**

2. **Sens de variation.** On sait que $H(n+1)-H(n)=\dfrac{1}{n+1}$. Donc :

   $$u_{n+1}-u_n=\dfrac{1}{n+1}-(\ln(n+1)-\ln(n))$$

   D'après la question 1), cette différence est négative ou nulle : **la suite ~(u_n)~ est décroissante**. De même :

   $$v_{n+1}-v_n=\dfrac{1}{n+1}-(\ln(n+2)-\ln(n+1))$$

   La question 1), écrite avec ~n+1~ à la place de ~n~, montre que cette différence est positive ou nulle : **la suite ~(v_n)~ est croissante**.

   **Convergence.** On calcule l'écart :

   $$\begin{align*} u_n-v_n &= \ln(n+1)-\ln(n) \\ &= \ln\left(1+\dfrac{1}{n}\right) \end{align*}$$

   Il est positif, donc $v_n\leqslant u_n$. Avec le sens de variation des deux suites :

   $$v_1\leqslant v_n\leqslant u_n\leqslant u_1$$

   La suite ~(u_n)~ est décroissante et minorée par ~v_1~ : elle converge. La suite ~(v_n)~ est croissante et majorée par ~u_1~ : elle converge.

   Quand ~n~ tend vers $+\infty$, $1+\dfrac{1}{n}$ tend vers ~1~, et $\ln$ est continue en ~1~, donc $u_n-v_n$ tend vers $\ln(1)=0$. **Les deux limites sont égales.**

   **Valeur approchée.** Une suite croissante est inférieure ou égale à sa limite, une suite décroissante est supérieure ou égale à la sienne : $v_n\leqslant\gamma\leqslant u_n$.

   ```python
   from math import log

   def encadrer(n):
       H = 0
       for k in range(1, n + 1):
           H = H + 1 / k
       return H - log(n + 1), H - log(n)
   ```

   Avec `encadrer(1000)`, on obtient $v_{1000}\approx0.57672$ et $u_{1000}\approx0.57772$. Les nombres $\gamma$ et ~0.577~ sont tous les deux entre ces valeurs, dont l'écart est inférieur à ~0.001~. Donc **$\gamma\approx0.577$ à $10^{-3}$ près**.

3. **L'encadrement de ~H(n)~.** Comme $v_n\geqslant v_1=1-\ln(2)>0$, on a $H(n)\geqslant\ln(n+1)$. Comme $u_n\leqslant u_1=1$, on a $H(n)\leqslant1+\ln(n)$.

   **La somme ne se stabilise pas.** Quand ~n~ tend vers $+\infty$, $\ln(n+1)$ tend vers $+\infty$. Par comparaison, **~H(n)~ tend vers $+\infty$**.

   **Elle atteint ~100~.** Dès que $n\geqslant e^{100}-1$, on a $\ln(n+1)\geqslant100$, donc $H(n)\geqslant100$.

   **Aucun ordinateur n'ira jusque-là.** Si $H(n)\geqslant100$, alors $1+\ln(n)\geqslant100$, donc $\ln(n)\geqslant99$ et $n\geqslant e^{99}\approx9.9\times10^{42}$. À $10^9$ additions par seconde, il faut au moins :

   $$\dfrac{9.9\times10^{42}}{10^9}=9.9\times10^{33}\text{ secondes}$$

   C'est **plus de $10^{16}$ fois l'âge de l'Univers**.
