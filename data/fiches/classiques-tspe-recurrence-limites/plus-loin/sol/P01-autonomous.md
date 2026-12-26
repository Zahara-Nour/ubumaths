L'écart entre deux suites adjacentes ne peut pas devenir négatif : les suites se bloquent l'une l'autre, ce qui les oblige à converger. Une somme alternée cache deux suites de ce type.

1. Pour tout entier ~n>=1~ :

   $$\begin{align*} a_{n+1}-a_n &= \dfrac{1}{n}-\dfrac{1}{n+1} \\ &= \dfrac{1}{n(n+1)} \end{align*}$$

   Ce nombre est strictement positif : la suite ~(a_n)~ est croissante. Comme $0<n^2<(n+1)^2$, on a $\dfrac{1}{(n+1)^2}<\dfrac{1}{n^2}$, donc ~b_{n+1}<b_n~ : la suite ~(b_n)~ est décroissante. Enfin :

   $$b_n-a_n=\dfrac{1}{n^2}+\dfrac{1}{n}$$

   Les deux termes de cette somme ont pour limite ~0~, donc l'écart a pour limite ~0~. Les suites ~(a_n)~ et ~(b_n)~ sont **adjacentes**.

2. On pose ~d_n=v_n-u_n~.

   **La suite ~(d_n)~ est décroissante.** En effet :

   $$d_{n+1}-d_n=(v_{n+1}-v_n)-(u_{n+1}-u_n)$$

   La suite ~(v_n)~ est décroissante, donc $v_{n+1}-v_n\leqslant0$. La suite ~(u_n)~ est croissante, donc $u_{n+1}-u_n\geqslant0$. Ainsi $d_{n+1}-d_n\leqslant0$.

   **Pour tout ~n~, $u_n\leqslant v_n$.** Supposons qu'il existe un entier ~p~ tel que ~d_p<0~. Comme ~(d_n)~ est décroissante, $d_n\leqslant d_p$ pour tout entier ~n>=p~. Or ~(d_n)~ a pour limite ~0~ : en passant à la limite dans cette inégalité large, on obtient $0\leqslant d_p$, ce qui contredit ~d_p<0~. Donc $d_n\geqslant0$ pour tout entier naturel ~n~, c'est-à-dire $u_n\leqslant v_n$.

   **Les deux suites convergent.** Par monotonie de ~(u_n)~ et de ~(v_n)~, pour tout entier naturel ~n~ :

   $$u_0\leqslant u_n\leqslant v_n\leqslant v_0$$

   La suite ~(u_n)~ est croissante et majorée par ~v_0~ : elle converge vers un réel $\ell$. La suite ~(v_n)~ est décroissante et minorée par ~u_0~ : elle converge vers un réel $\ell'$.

   **Les limites sont égales.** Par différence, ~(v_n-u_n)~ a pour limite $\ell'-\ell$. Or cette limite est ~0~, donc $\ell'=\ell$.

   **Encadrement.** On fixe ~n~. Pour tout entier ~p>=n~, on a $u_n\leqslant u_p$ et $v_p\leqslant v_n$. On fait tendre ~p~ vers $+\infty$ dans ces inégalités larges, où ~u_n~ et ~v_n~ ne changent pas : $u_n\leqslant\ell$ et $\ell\leqslant v_n$. Finalement :

   $$u_n\leqslant\ell\leqslant v_n$$

3. On étudie séparément les termes de rang pair et les termes de rang impair.

   **Sens de variation.** Pour tout entier naturel ~n~ :

   $$\begin{align*} T_{2n+2}-T_{2n} &= -w_{2n+1}+w_{2n+2} \\ T_{2n+3}-T_{2n+1} &= w_{2n+2}-w_{2n+3} \end{align*}$$

   Comme ~(w_n)~ est décroissante, la première différence est négative ou nulle et la seconde est positive ou nulle : ~(T_{2n})~ est décroissante et ~(T_{2n+1})~ est croissante.

   **Écart.** On a :

   $$T_{2n}-T_{2n+1}=w_{2n+1}$$

   La suite ~(w_n)~ a pour limite ~0~ : tout intervalle ouvert contenant ~0~ contient tous les ~w_n~ à partir d'un certain rang ~N~. Si ~n>=N~, alors ~2n+1>=N~, donc il contient aussi ~w_{2n+1}~. Ainsi $\lim\limits_{n \to +\infty} w_{2n+1}=0$.

   Les suites ~(T_{2n+1})~ et ~(T_{2n})~ sont donc adjacentes. D'après la question 2), elles convergent vers une même limite ~t~. D'après le résultat admis, **la suite ~(T_n)~ converge vers ~t~**.

   **Majoration de l'écart.** D'après la question 2), pour tout entier naturel ~p~ :

   $$T_{2p+1}\leqslant t\leqslant T_{2p}$$

   Si ~n=2p~ :

   $$\begin{align*} 0\leqslant T_{2p}-t &\leqslant T_{2p}-T_{2p+1} \\ 0\leqslant T_{2p}-t &\leqslant w_{2p+1} \end{align*}$$

   Si ~n=2p+1~, on utilise $t\leqslant T_{2p+2}$ :

   $$\begin{align*} 0\leqslant t-T_{2p+1} &\leqslant T_{2p+2}-T_{2p+1} \\ 0\leqslant t-T_{2p+1} &\leqslant w_{2p+2} \end{align*}$$

   Dans les deux cas, **$|T_n-t|\leqslant w_{n+1}$**.

4. Pour tout entier naturel ~n~, $w_n=\dfrac{1}{2n+1}$ est strictement positif. Comme ~2n+3>2n+1>0~, on a ~w_{n+1}<w_n~ : la suite est décroissante. Enfin ~2n+1~ tend vers $+\infty$, donc ~w_n~ tend vers ~0~. On peut appliquer la question 3), avec $w_{n+1}=\dfrac{1}{2n+3}$, puis multiplier par ~4~ :

   $$|4T_n-\pi|\leqslant\dfrac{4}{2n+3}$$

   Il suffit que $\dfrac{4}{2n+3}\leqslant0.01$ :

   $$\begin{align*} 4 &\leqslant 0.01(2n+3) \\ 400 &\leqslant 2n+3 \\ 198.5 &\leqslant n \end{align*}$$

   L'entier ~n=199~ convient. La somme va de ~w_0~ à ~w_{199}~ : **~200~ termes** suffisent.

   ```python
   def approche_pi(n):
       t = 0
       signe = 1
       for k in range(n + 1):
           t = t + signe / (2 * k + 1)
           signe = -signe
       return 4 * t
   ```

   `approche_pi(199)` renvoie environ ~3.13659~ : l'écart avec $\pi\approx3.14159$ est d'environ ~0.005~, bien inférieur à ~0.01~.
