On mesure l'écart à $\sqrt{2}$ : il reste positif, et il est, à peu de chose près, élevé au carré à chaque étape.

1. $$\begin{align*} u_1 &= \dfrac{1}{2}\left(2+\dfrac{2}{2}\right)=\dfrac{3}{2} \\ u_2 &= \dfrac{1}{2}\left(\dfrac{3}{2}+\dfrac{4}{3}\right)=\dfrac{17}{12} \\ u_3 &= \dfrac{1}{2}\left(\dfrac{17}{12}+\dfrac{24}{17}\right)=\dfrac{577}{408} \end{align*}$$

2. On réduit au même dénominateur :

   $$\begin{align*} u_{n+1}-\sqrt{2} &= \dfrac{u_n}{2}+\dfrac{1}{u_n}-\sqrt{2} \\ &= \dfrac{u_n^2-2\sqrt{2}\,u_n+2}{2u_n} \\ &= \dfrac{(u_n-\sqrt{2})^2}{2u_n} \end{align*}$$

   **Minoration.** $u_0=2>\sqrt{2}$. Si $u_n>\sqrt{2}$ à un certain rang, alors $(u_n-\sqrt{2})^2>0$ et ~2u_n>0~, donc $u_{n+1}>\sqrt{2}$. De proche en proche (c'est un raisonnement par récurrence), $u_n>\sqrt{2}$ pour tout entier naturel ~n~.

   **Sens de variation.** On calcule :

   $$\begin{align*} u_{n+1}-u_n &= \dfrac{u_n}{2}+\dfrac{1}{u_n}-u_n \\ &= \dfrac{2-u_n^2}{2u_n} \end{align*}$$

   Comme $u_n>\sqrt{2}$, on a ~u_n^2>2~, donc ~u_{n+1}-u_n<0~ : la suite est strictement décroissante.

   **Conclusion.** La suite ~(u_n)~ est décroissante et tous ses termes sont supérieurs à $\sqrt{2}$ : d'après le théorème admis, elle converge.

3. D'après la question 2), $e_n>0$ et $e_{n+1}=\dfrac{e_n^2}{2u_n}$. Comme $u_n>\sqrt{2}>1$, on a ~2u_n>2~, donc :

   $$0<e_{n+1}<\dfrac{e_n^2}{2}$$

   **Limite.** La suite est décroissante, donc $e_n\leqslant e_0=2-\sqrt{2}<1$. Ainsi $e_n^2<e_n$, puis $e_{n+1}<\dfrac{e_n}{2}$ : l'écart est plus que divisé par ~2~ à chaque étape. De proche en proche, $0<e_n\leqslant\dfrac{e_0}{2^n}$, qui se rapproche autant qu'on veut de ~0~. **La limite de la suite ~(u_n)~ est $\sqrt{2}$.**

   **Décimales.** Si $e_n<10^{-p}$, alors $e_{n+1}<\dfrac{10^{-2p}}{2}$. Un écart inférieur à ~10^{-p}~ correspond à environ ~p~ décimales exactes ; à l'étape suivante, il y en a environ ~2p~. On le voit sur les premiers écarts : $e_1\approx0.086$, $e_2\approx0.0025$ et $e_3\approx2.1\times10^{-6}$.

4. On répète ~n~ fois le remplacement de ~u~ par la moyenne de ~u~ et de $\dfrac{2}{u}$ :

   ```python
   def heron(n):
       u = 2
       for k in range(n):
           u = (u + 2 / u) / 2
       return u
   ```

   `heron(4)` renvoie environ ~1.414213562375~. L'écart avec $\sqrt{2}$ est d'environ $1.6\times10^{-12}$ : on obtient **~11~ décimales exactes** en quatre étapes.
