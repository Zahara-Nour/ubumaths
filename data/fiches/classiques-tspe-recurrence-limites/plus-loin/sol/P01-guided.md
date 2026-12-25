L'écart entre deux suites adjacentes ne peut pas devenir négatif : les suites se bloquent l'une l'autre, ce qui les oblige à converger, et leur écart nul à la limite impose la même limite.

1.
   a. Pour tout entier ~n>=1~ :

      $$\begin{align*} a_{n+1}-a_n &= \dfrac{1}{n}-\dfrac{1}{n+1} \\ &= \dfrac{1}{n(n+1)} \end{align*}$$

      Ce nombre est strictement positif : la suite ~(a_n)~ est **croissante**.

      Comme $0<n^2<(n+1)^2$, on a $\dfrac{1}{(n+1)^2}<\dfrac{1}{n^2}$, donc ~b_{n+1}<b_n~ : la suite ~(b_n)~ est **décroissante**.

   b. L'écart vaut :

      $$b_n-a_n=\dfrac{1}{n^2}+\dfrac{1}{n}$$

      Or $\lim\limits_{n \to +\infty} \dfrac{1}{n^2}=0$ et $\lim\limits_{n \to +\infty} \dfrac{1}{n}=0$. Par somme, l'écart a pour limite ~0~. Les trois conditions sont réunies : les suites ~(a_n)~ et ~(b_n)~ sont **adjacentes**. Par somme encore, **chacune a pour limite ~1~**.

2.
   a. Pour tout entier naturel ~n~ :

      $$\begin{align*} d_{n+1}-d_n &= (v_{n+1}-u_{n+1})-(v_n-u_n) \\ &= (v_{n+1}-v_n)-(u_{n+1}-u_n) \end{align*}$$

      La suite ~(v_n)~ est décroissante, donc $v_{n+1}-v_n\leqslant0$. La suite ~(u_n)~ est croissante, donc $u_{n+1}-u_n\geqslant0$. Ainsi $d_{n+1}-d_n\leqslant0$ : la suite ~(d_n)~ est **décroissante**.

   b. Supposons qu'il existe un entier ~p~ tel que ~d_p<0~. La suite ~(d_n)~ est décroissante, donc $d_n\leqslant d_p$ pour tout entier ~n>=p~.

      Par définition des suites adjacentes, ~(d_n)~ a pour limite ~0~. On passe à la limite dans l'inégalité large $d_n\leqslant d_p$, où ~d_p~ ne dépend pas de ~n~ : on obtient $0\leqslant d_p$. C'est impossible, puisque ~d_p<0~.

      Il n'existe donc aucun entier ~p~ tel que ~d_p<0~. Pour tout entier naturel ~n~, $d_n\geqslant0$, c'est-à-dire **$u_n\leqslant v_n$**.

   c. La suite ~(u_n)~ est croissante, donc $u_0\leqslant u_n$. La suite ~(v_n)~ est décroissante, donc $v_n\leqslant v_0$. Avec la question 2) b) :

      $$u_0\leqslant u_n\leqslant v_n\leqslant v_0$$

      La suite ~(u_n)~ est croissante et majorée par ~v_0~, donc **elle converge**. La suite ~(v_n)~ est décroissante et minorée par ~u_0~, donc **elle converge**.

   d. On note $\ell$ la limite de ~(u_n)~ et $\ell'$ celle de ~(v_n)~. Par différence, ~(v_n-u_n)~ a pour limite $\ell'-\ell$. Or cette limite est ~0~ et une suite n'a qu'une seule limite. Donc $\ell'-\ell=0$ : **$\ell'=\ell$**.

   e. On fixe ~n~. Pour tout entier ~p>=n~, on a $u_n\leqslant u_p$, car ~(u_n)~ est croissante. Quand ~p~ tend vers $+\infty$, ~u_p~ tend vers $\ell$ et ~u_n~ ne change pas. On passe à la limite dans l'inégalité large : $u_n\leqslant\ell$.

      De même, ~(v_n)~ est décroissante, donc $v_p\leqslant v_n$ pour tout entier ~p>=n~. À la limite, $\ell\leqslant v_n$. Finalement :

      $$u_n\leqslant\ell\leqslant v_n$$

3.
   a. $$\begin{align*} S_1 &= 1 \\ S_2 &= 1-\dfrac{1}{2}=\dfrac{1}{2} \\ S_3 &= \dfrac{1}{2}+\dfrac{1}{3}=\dfrac{5}{6} \\ S_4 &= \dfrac{5}{6}-\dfrac{1}{4}=\dfrac{7}{12} \end{align*}$$

   b. Pour passer de ~S_{2n}~ à ~S_{2n+2}~, on ajoute l'inverse de l'entier impair ~2n+1~, puis on retranche celui de l'entier pair ~2n+2~ :

      $$\begin{align*} S_{2n+2}-S_{2n} &= \dfrac{1}{2n+1}-\dfrac{1}{2n+2} \\ &= \dfrac{1}{(2n+1)(2n+2)} \end{align*}$$

      Ce nombre est strictement positif pour tout entier naturel ~n~ : la suite ~(S_{2n})~ est **croissante**.

   c. Pour passer de ~S_{2n+1}~ à ~S_{2n+3}~, on retranche l'inverse de ~2n+2~, puis on ajoute celui de ~2n+3~ :

      $$\begin{align*} S_{2n+3}-S_{2n+1} &= -\dfrac{1}{2n+2}+\dfrac{1}{2n+3} \\ &= \dfrac{-1}{(2n+2)(2n+3)} \end{align*}$$

      Ce nombre est strictement négatif : la suite ~(S_{2n+1})~ est **décroissante**.

   d. Il reste à étudier l'écart :

      $$S_{2n+1}-S_{2n}=\dfrac{1}{2n+1}$$

      Comme ~2n+1~ a pour limite $+\infty$, cet écart a pour limite ~0~. La suite ~(S_{2n})~ est croissante, la suite ~(S_{2n+1})~ est décroissante et leur écart tend vers ~0~ : elles sont **adjacentes**.

   e. D'après le théorème des suites adjacentes, les suites ~(S_{2n})~ et ~(S_{2n+1})~ convergent vers la même limite. D'après le résultat admis, **la suite ~(S_n)~ converge** vers cette limite commune.

4.
   a. D'après le théorème des suites adjacentes, pour tout entier naturel ~p~ :

      $$S_{2p}\leqslant s\leqslant S_{2p+1}$$

      **Si ~n~ est pair**, on écrit ~n=2p~. L'encadrement précédent donne :

      $$\begin{align*} 0\leqslant s-S_{2p} &\leqslant S_{2p+1}-S_{2p} \\ 0\leqslant s-S_{2p} &\leqslant \dfrac{1}{2p+1} \end{align*}$$

      Comme ~2p+1=n+1~, on obtient $|S_n-s|\leqslant\dfrac{1}{n+1}$.

      **Si ~n~ est impair**, on écrit ~n=2p+1~. On a $s\leqslant S_{2p+1}$ et, en appliquant l'encadrement au rang ~p+1~, $S_{2p+2}\leqslant s$. Donc :

      $$\begin{align*} 0\leqslant S_{2p+1}-s &\leqslant S_{2p+1}-S_{2p+2} \\ 0\leqslant S_{2p+1}-s &\leqslant \dfrac{1}{2p+2} \end{align*}$$

      Comme ~2p+2=n+1~, on obtient encore $|S_n-s|\leqslant\dfrac{1}{n+1}$.

   b. À chaque tour, on ajoute l'inverse de ~k~ avec le bon signe, puis on change ce signe :

      ```python
      def somme(n):
          s = 0
          signe = 1
          for k in range(1, n + 1):
              s = s + signe / k
              signe = -signe
          return s
      ```

      On obtient $S_{10}\approx0.6456$ et $S_{11}\approx0.7365$. Comme $S_{10}\leqslant s\leqslant S_{11}$ :

      $$0.645<s<0.737$$

      La valeur admise, $\ln(2)\approx0.6931$, est bien dans cet intervalle.

5.
   a. Dans ~T_n~, les termes de rang pair sont ajoutés et ceux de rang impair sont retranchés. Pour tout entier naturel ~n~ :

      $$\begin{align*} T_{2n+2}-T_{2n} &= -w_{2n+1}+w_{2n+2} \\ T_{2n+3}-T_{2n+1} &= w_{2n+2}-w_{2n+3} \end{align*}$$

      La suite ~(w_n)~ est décroissante, donc $w_{2n+2}\leqslant w_{2n+1}$ et $w_{2n+3}\leqslant w_{2n+2}$. La première différence est négative ou nulle : ~(T_{2n})~ est **décroissante**. La seconde est positive ou nulle : ~(T_{2n+1})~ est **croissante**.

   b. L'écart entre les deux suites est :

      $$T_{2n}-T_{2n+1}=w_{2n+1}$$

      La suite ~(w_n)~ a pour limite ~0~ : tout intervalle ouvert contenant ~0~ contient tous les ~w_n~ à partir d'un certain rang ~N~. Si ~n>=N~, alors ~2n+1>=N~, donc cet intervalle contient aussi ~w_{2n+1}~. Ainsi $\lim\limits_{n \to +\infty} w_{2n+1}=0$.

      La suite ~(T_{2n+1})~ est croissante, la suite ~(T_{2n})~ est décroissante et leur écart tend vers ~0~ : elles sont adjacentes. Elles convergent donc vers la même limite. D'après le résultat admis à la question 3) e), **la suite ~(T_n)~ converge**.

   c. D'après le théorème des suites adjacentes, pour tout entier naturel ~p~ :

      $$T_{2p+1}\leqslant t\leqslant T_{2p}$$

      **Si ~n=2p~ :**

      $$\begin{align*} 0\leqslant T_{2p}-t &\leqslant T_{2p}-T_{2p+1} \\ 0\leqslant T_{2p}-t &\leqslant w_{2p+1} \end{align*}$$

      **Si ~n=2p+1~**, on utilise $t\leqslant T_{2p+2}$ :

      $$\begin{align*} 0\leqslant t-T_{2p+1} &\leqslant T_{2p+2}-T_{2p+1} \\ 0\leqslant t-T_{2p+1} &\leqslant w_{2p+2} \end{align*}$$

      Dans les deux cas, **$|T_n-t|\leqslant w_{n+1}$** : l'erreur ne dépasse pas le premier terme que l'on n'a pas écrit.

6.
   a. Pour tout entier naturel ~n~, ~2n+1>0~, donc ~w_n>0~. Comme ~2n+3>2n+1>0~, on a ~w_{n+1}<w_n~ : la suite est décroissante. Enfin ~2n+1~ tend vers $+\infty$, donc ~w_n~ tend vers ~0~. Les conditions sont remplies.

      D'après la question 5) c), avec $w_{n+1}=\dfrac{1}{2(n+1)+1}=\dfrac{1}{2n+3}$ :

      $$\left|T_n-\dfrac{\pi}{4}\right|\leqslant\dfrac{1}{2n+3}$$

      On multiplie par ~4~ :

      $$|4T_n-\pi|\leqslant\dfrac{4}{2n+3}$$

   b. On cherche ~n~ tel que $\dfrac{4}{2n+3}\leqslant0.01$. Comme ~2n+3>0~ :

      $$\begin{align*} 4 &\leqslant 0.01(2n+3) \\ 400 &\leqslant 2n+3 \\ 198.5 &\leqslant n \end{align*}$$

      L'inégalité garantit la précision voulue à partir de **~n=199~**. La somme va de ~w_0~ à ~w_{199}~ : elle contient **~200~ termes**.

   c. On ajoute les ~w_k~ pour ~k~ allant de ~0~ à ~n~, en changeant de signe à chaque tour :

      ```python
      def approche_pi(n):
          t = 0
          signe = 1
          for k in range(n + 1):
              t = t + signe / (2 * k + 1)
              signe = -signe
          return 4 * t
      ```

      `approche_pi(199)` renvoie environ ~3.13659~. L'écart avec $\pi\approx3.14159$ est d'environ ~0.005~ : il est bien inférieur à ~0.01~. Cette somme est simple, mais elle s'approche lentement de $\pi$ : il faut beaucoup de termes pour peu de décimales.
