We measure the gap to $\sqrt{2}$: it stays positive and is, roughly speaking, squared at each step.

1. $$\begin{align*} u_1 &= \dfrac{1}{2}\left(2+\dfrac{2}{2}\right)=\dfrac{3}{2} \\ u_2 &= \dfrac{1}{2}\left(\dfrac{3}{2}+\dfrac{4}{3}\right)=\dfrac{17}{12} \\ u_3 &= \dfrac{1}{2}\left(\dfrac{17}{12}+\dfrac{24}{17}\right)=\dfrac{577}{408} \end{align*}$$

2. We write everything over the same denominator:

   $$\begin{align*} u_{n+1}-\sqrt{2} &= \dfrac{u_n}{2}+\dfrac{1}{u_n}-\sqrt{2} \\ &= \dfrac{u_n^2-2\sqrt{2}\,u_n+2}{2u_n} \\ &= \dfrac{(u_n-\sqrt{2})^2}{2u_n} \end{align*}$$

   **Lower bound.** $u_0=2>\sqrt{2}$. If $u_n>\sqrt{2}$ for some ~n~, then $(u_n-\sqrt{2})^2>0$ and ~2u_n>0~, so $u_{n+1}>\sqrt{2}$. Step by step (this is a proof by induction), $u_n>\sqrt{2}$ for every natural number ~n~.

   **Decreasing sequence.** We work out:

   $$\begin{align*} u_{n+1}-u_n &= \dfrac{u_n}{2}+\dfrac{1}{u_n}-u_n \\ &= \dfrac{2-u_n^2}{2u_n} \end{align*}$$

   Since $u_n>\sqrt{2}$, we have ~u_n^2>2~, so ~u_{n+1}-u_n<0~: the sequence is strictly decreasing.

   **Conclusion.** The sequence ~(u_n)~ is decreasing and all its terms are greater than $\sqrt{2}$: by the assumed theorem, it converges.

3. By question 2), $e_n>0$ and $e_{n+1}=\dfrac{e_n^2}{2u_n}$. Since $u_n>\sqrt{2}>1$, we have ~2u_n>2~, so:

   $$0<e_{n+1}<\dfrac{e_n^2}{2}$$

   **Limit.** The sequence is decreasing, so $e_n\leqslant e_0=2-\sqrt{2}<1$. Hence $e_n^2<e_n$, and then $e_{n+1}<\dfrac{e_n}{2}$: the gap is more than halved at each step. Step by step, $0<e_n\leqslant\dfrac{e_0}{2^n}$, which gets as close as we like to ~0~. **The limit of the sequence ~(u_n)~ is $\sqrt{2}$.**

   **Decimal places.** If $e_n<10^{-p}$, then $e_{n+1}<\dfrac{10^{-2p}}{2}$. A gap of less than ~10^{-p}~ corresponds to about ~p~ correct decimal places; at the next step, there are about ~2p~ of them. The first gaps show this: $e_1\approx0.086$, $e_2\approx0.0025$ and $e_3\approx2.1\times10^{-6}$.

4. We replace ~u~ by the mean of ~u~ and $\dfrac{2}{u}$, and repeat this ~n~ times:

   ```python
   def heron(n):
       u = 2
       for k in range(n):
           u = (u + 2 / u) / 2
       return u
   ```

   `heron(4)` returns about ~1.414213562375~. The gap to $\sqrt{2}$ is about $1.6\times10^{-12}$: we obtain **~11~ correct decimal places** in four steps.
