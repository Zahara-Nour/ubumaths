L'égalité de la question 2) a) fait tout le travail : elle montre que les termes restent au-dessus de $\sqrt{2}$ et que l'écart est, à peu de chose près, élevé au carré à chaque étape.

1.
   a. L'aire vaut ~2~, donc l'autre côté mesure $\dfrac{2}{u_n}$. Le nombre ~u_{n+1}~ est la **moyenne des deux côtés** du rectangle : c'est un côté du rectangle suivant.

   b. $$\begin{align*} u_1 &= \dfrac{1}{2}\left(2+\dfrac{2}{2}\right)=\dfrac{3}{2} \\ u_2 &= \dfrac{1}{2}\left(\dfrac{3}{2}+\dfrac{4}{3}\right)=\dfrac{1}{2}\times\dfrac{17}{6}=\dfrac{17}{12} \\ u_3 &= \dfrac{1}{2}\left(\dfrac{17}{12}+\dfrac{24}{17}\right)=\dfrac{1}{2}\times\dfrac{577}{204}=\dfrac{577}{408} \end{align*}$$

2.
   a. On réduit au même dénominateur :

      $$\begin{align*} u_{n+1}-\sqrt{2} &= \dfrac{u_n}{2}+\dfrac{1}{u_n}-\sqrt{2} \\ &= \dfrac{u_n^2-2\sqrt{2}\,u_n+2}{2u_n} \\ &= \dfrac{(u_n-\sqrt{2})^2}{2u_n} \end{align*}$$

   b. Au premier rang, $u_0=2>\sqrt{2}$.

      Si $u_n>\sqrt{2}$ à un certain rang, alors $(u_n-\sqrt{2})^2>0$ et ~2u_n>0~, donc $u_{n+1}-\sqrt{2}>0$, c'est-à-dire $u_{n+1}>\sqrt{2}$ : l'inégalité passe au rang suivant.

      De proche en proche (c'est un raisonnement par récurrence), $u_n>\sqrt{2}$ pour tout entier naturel ~n~.

   c. On étudie le signe de la différence de deux termes consécutifs :

      $$\begin{align*} u_{n+1}-u_n &= \dfrac{u_n}{2}+\dfrac{1}{u_n}-u_n \\ &= \dfrac{2-u_n^2}{2u_n} \end{align*}$$

      Comme $u_n>\sqrt{2}>0$, on a ~u_n^2>2~, donc le numérateur est strictement négatif et le dénominateur strictement positif. Ainsi ~u_{n+1}-u_n<0~ : la suite ~(u_n)~ est **strictement décroissante**.

3.
   a. D'après la question 2) a), $e_{n+1}=\dfrac{e_n^2}{2u_n}$, et $e_n>0$ pour tout ~n~ d'après la question 2) b). Comme $u_n>\sqrt{2}>1$, on a ~2u_n>2~. Diviser $e_n^2>0$ par un nombre plus grand que ~2~ donne un résultat plus petit que la moitié de $e_n^2$ :

      $$0<e_{n+1}<\dfrac{e_n^2}{2}$$

      La suite ~(u_n)~ est décroissante, donc $e_n\leqslant e_0=2-\sqrt{2}<1$. On en déduit $e_n^2<e_n$, puis $e_{n+1}<\dfrac{e_n}{2}$.

      À chaque étape, l'écart est plus que divisé par ~2~. De proche en proche, $0<e_n\leqslant\dfrac{e_0}{2^n}$, qui se rapproche autant qu'on veut de ~0~ : **la limite de la suite ~(u_n)~ est $\sqrt{2}$**.

   b. Si $0<e_n<10^{-p}$, alors $e_n^2<10^{-2p}$, donc :

      $$e_{n+1}<\dfrac{10^{-2p}}{2}$$

      Un écart inférieur à ~10^{-p}~ correspond à environ ~p~ décimales exactes. À l'étape suivante, il y en a environ ~2p~ : le nombre de décimales exactes **double à peu près à chaque étape**. À la calculatrice :

      $$\begin{align*} e_1 &\approx 0.086 \\ e_2 &\approx 0.0025 \\ e_3 &\approx 0.0000021 \end{align*}$$

      Trois étapes suffisent pour un écart d'environ $2.1\times10^{-6}$.

4. On répète ~n~ fois le remplacement de ~u~ par la moyenne de ~u~ et de $\dfrac{2}{u}$ :

   ```python
   def heron(n):
       u = 2
       for k in range(n):
           u = (u + 2 / u) / 2
       return u
   ```

   `heron(4)` renvoie environ ~1.414213562375~, à comparer à $\sqrt{2}\approx1.414213562373$. L'écart est d'environ $1.6\times10^{-12}$ : ~11~ décimales sont exactes, après seulement quatre étapes.
