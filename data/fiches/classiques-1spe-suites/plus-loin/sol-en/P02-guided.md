The equality in question 2) a) does all the work: it shows that the terms stay above $\sqrt{2}$ and that the gap is, roughly speaking, squared at each step.

1.
   a. The area is ~2~, so the other side measures $\dfrac{2}{u_n}$. The number ~u_{n+1}~ is the **mean of the two sides** of the rectangle: it is one side of the next rectangle.

   b. $$\begin{align*} u_1 &= \dfrac{1}{2}\left(2+\dfrac{2}{2}\right)=\dfrac{3}{2} \\ u_2 &= \dfrac{1}{2}\left(\dfrac{3}{2}+\dfrac{4}{3}\right)=\dfrac{1}{2}\times\dfrac{17}{6}=\dfrac{17}{12} \\ u_3 &= \dfrac{1}{2}\left(\dfrac{17}{12}+\dfrac{24}{17}\right)=\dfrac{1}{2}\times\dfrac{577}{204}=\dfrac{577}{408} \end{align*}$$

2.
   a. We write everything over the same denominator:

      $$\begin{align*} u_{n+1}-\sqrt{2} &= \dfrac{u_n}{2}+\dfrac{1}{u_n}-\sqrt{2} \\ &= \dfrac{u_n^2-2\sqrt{2}\,u_n+2}{2u_n} \\ &= \dfrac{(u_n-\sqrt{2})^2}{2u_n} \end{align*}$$

   b. For the first term, $u_0=2>\sqrt{2}$.

      If $u_n>\sqrt{2}$ for some ~n~, then $(u_n-\sqrt{2})^2>0$ and ~2u_n>0~, so $u_{n+1}-\sqrt{2}>0$, that is $u_{n+1}>\sqrt{2}$: the inequality carries over to the next term.

      Step by step (this is a proof by induction), $u_n>\sqrt{2}$ for every natural number ~n~.

   c. We study the sign of the difference between two consecutive terms:

      $$\begin{align*} u_{n+1}-u_n &= \dfrac{u_n}{2}+\dfrac{1}{u_n}-u_n \\ &= \dfrac{2-u_n^2}{2u_n} \end{align*}$$

      Since $u_n>\sqrt{2}>0$, we have ~u_n^2>2~, so the numerator is strictly negative and the denominator strictly positive. Hence ~u_{n+1}-u_n<0~: the sequence ~(u_n)~ is **strictly decreasing**.

3.
   a. By question 2) a), $e_{n+1}=\dfrac{e_n^2}{2u_n}$, and $e_n>0$ for every ~n~ by question 2) b). Since $u_n>\sqrt{2}>1$, we have ~2u_n>2~. Dividing $e_n^2>0$ by a number greater than ~2~ gives a result smaller than half of $e_n^2$:

      $$0<e_{n+1}<\dfrac{e_n^2}{2}$$

      The sequence ~(u_n)~ is decreasing, so $e_n\leqslant e_0=2-\sqrt{2}<1$. Hence $e_n^2<e_n$, and then $e_{n+1}<\dfrac{e_n}{2}$.

      At each step, the gap is more than halved. Step by step, $0<e_n\leqslant\dfrac{e_0}{2^n}$, which gets as close as we like to ~0~: **the limit of the sequence ~(u_n)~ is $\sqrt{2}$**.

   b. If $0<e_n<10^{-p}$, then $e_n^2<10^{-2p}$, so:

      $$e_{n+1}<\dfrac{10^{-2p}}{2}$$

      A gap of less than ~10^{-p}~ corresponds to about ~p~ correct decimal places. At the next step, there are about ~2p~ of them: the number of correct decimal places **roughly doubles at each step**. With a calculator:

      $$\begin{align*} e_1 &\approx 0.086 \\ e_2 &\approx 0.0025 \\ e_3 &\approx 0.0000021 \end{align*}$$

      Three steps are enough for a gap of about $2.1\times10^{-6}$.

4. We replace ~u~ by the mean of ~u~ and $\dfrac{2}{u}$, and repeat this ~n~ times:

   ```python
   def heron(n):
       u = 2
       for k in range(n):
           u = (u + 2 / u) / 2
       return u
   ```

   `heron(4)` returns about ~1.414213562375~, to be compared with $\sqrt{2}\approx1.414213562373$. The gap is about $1.6\times10^{-12}$: ~11~ decimal places are correct, after only four steps.
