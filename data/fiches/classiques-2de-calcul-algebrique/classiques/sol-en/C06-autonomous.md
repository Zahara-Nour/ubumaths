The idea is to write each fraction as a difference of two simpler numbers. When we add them, almost everything cancels out.

1.
   a. We find $S_1=\dfrac{1}{2}$, $S_2=\dfrac{1}{2}+\dfrac{1}{6}=\dfrac{2}{3}$, $S_3=\dfrac{2}{3}+\dfrac{1}{12}=\dfrac{3}{4}$ and $S_4=\dfrac{3}{4}+\dfrac{1}{20}=\dfrac{4}{5}$. We conjecture that $S_n=\dfrac{n}{n+1}$.
   b. We write the two fractions over a common denominator:

      $$\begin{align*} \dfrac{1}{k}-\dfrac{1}{k+1} &= \dfrac{k+1-k}{k(k+1)} \\ &= \dfrac{1}{k(k+1)} \end{align*}$$

      We replace each fraction of $S_n$ with a difference, from ~k=1~ to ~k=n~:

      $$\begin{align*} S_n &= \left(1-\dfrac{1}{2}\right)+\left(\dfrac{1}{2}-\dfrac{1}{3}\right) \\ &\ \ \ +\ldots+\left(\dfrac{1}{n}-\dfrac{1}{n+1}\right) \end{align*}$$

      Each fraction from $\dfrac{1}{2}$ to $\dfrac{1}{n}$ is subtracted once and added once. Only the first and the last are left:

      $$S_n=1-\dfrac{1}{n+1}=\dfrac{n}{n+1}$$

      The formula is proved for every integer $n\geqslant1$. This is called a telescoping sum: it folds up like an old spyglass.

   c. The reciprocal of the ~k~th triangular number is $\dfrac{2}{k(k+1)}$. It is twice a fraction of $S_n$. So the sum of the first ~n~ reciprocals is $2S_n=\dfrac{2n}{n+1}$.

      Since $S_n=1-\dfrac{1}{n+1}$, we have $S_n<1$, so $2S_n<2$. The sum is never greater than ~2~.

2. We use ~(a-b)(a+b)=a^2-b^2~:

   $$\begin{align*} &(\sqrt{k+1}-\sqrt{k})(\sqrt{k+1}+\sqrt{k}) \\ &= (k+1)-k \\ &= 1 \end{align*}$$

   The number $\sqrt{k+1}+\sqrt{k}$ is positive. Dividing by this number, we get $\dfrac{1}{\sqrt{k}+\sqrt{k+1}}=\sqrt{k+1}-\sqrt{k}$. So the sum is:

   $$\begin{align*} &(\sqrt{2}-\sqrt{1})+(\sqrt{3}-\sqrt{2}) \\ &\ \ \ +\ldots+(\sqrt{100}-\sqrt{99}) \\ &= \sqrt{100}-\sqrt{1} \\ &= 9 \end{align*}$$

   The sum is ~9~, a whole number.

3.
   a. The common denominator is ~k(k+1)(k+2)~:

      $$\begin{align*} &\dfrac{1}{k(k+1)}-\dfrac{1}{(k+1)(k+2)} \\ &= \dfrac{(k+2)-k}{k(k+1)(k+2)} \\ &= \dfrac{2}{k(k+1)(k+2)} \end{align*}$$

      This is indeed twice $\dfrac{1}{k(k+1)(k+2)}$.

   b. Let $U$ be this sum. For ~k~ from ~1~ to ~8~:

      $$\begin{align*} 2U &= \left(\dfrac{1}{1\times2}-\dfrac{1}{2\times3}\right) \\ &\ \ \ +\left(\dfrac{1}{2\times3}-\dfrac{1}{3\times4}\right) \\ &\ \ \ +\ldots+\left(\dfrac{1}{8\times9}-\dfrac{1}{9\times10}\right) \\ &= \dfrac{1}{2}-\dfrac{1}{90} \\ &= \dfrac{44}{90} \end{align*}$$

      We divide by ~2~: $U=\dfrac{22}{90}$. The sum is $\dfrac{11}{45}$.

4. Since $k\geqslant2$, we have ~0<k-1<k~. We multiply by ~k~, which is positive: ~0<(k-1)k<k^2~. The fraction with the larger denominator is the smaller one, so $\dfrac{1}{k^2}<\dfrac{1}{(k-1)k}$.

   We use this inequality for each fraction of $T$, except the first term ~1~:

   $$T<1+\dfrac{1}{1\times2}+\dfrac{1}{2\times3}+\ldots+\dfrac{1}{99\times100}$$

   We recognise $S_{99}=\dfrac{99}{100}$ on the right. So $T<1.99$, and $T<2$. A calculator gives $T\approx1.635$.
