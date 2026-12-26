We take logarithms to turn the product ~n!~ into a sum, we show that the remainder ~d_n~ has a limit, then we return to ~n!~ with the exponential.

1.
   a. For ~n=1~: $d_1=\ln(1)-\dfrac{3}{2}\ln(1)+1$. Since $\ln(1)=0$, **~d_1=1~**.

      For ~n=2~: $d_2=\ln(2)-\dfrac{5}{2}\ln(2)+2$, so **$d_2=2-\dfrac{3}{2}\ln(2)$**, about ~0.960~.

   b. We have $(n+1)!=n!\times(n+1)$, and the logarithm of a product is the sum of the logarithms: **$\ln((n+1)!)=\ln(n!)+\ln(n+1)$**.

      We write the definition of ~d_n~ with ~n+1~ in place of ~n~. Since $(n+1)+\dfrac{1}{2}=n+\dfrac{3}{2}$, we have:

      $$\begin{align*} d_{n+1} &= \ln((n+1)!)-\left(n+\dfrac{3}{2}\right)\ln(n+1) \\ & +n+1 \end{align*}$$

      We replace $\ln((n+1)!)$ by $\ln(n!)+\ln(n+1)$. The number $\ln(n+1)$ is then multiplied by $1-\left(n+\dfrac{3}{2}\right)=-\left(n+\dfrac{1}{2}\right)$:

      $$d_{n+1}=\ln(n!)-\left(n+\dfrac{1}{2}\right)\ln(n+1)+n+1$$

   c. We subtract. The terms $\ln(n!)$ and ~n~ cancel out:

      $$\begin{align*} & d_n-d_{n+1} \\ &= \left(n+\dfrac{1}{2}\right)(\ln(n+1)-\ln(n))-1 \\ &= \left(n+\dfrac{1}{2}\right)\ln\left(\dfrac{n+1}{n}\right)-1 \\ &= \left(n+\dfrac{1}{2}\right)\ln\left(1+\dfrac{1}{n}\right)-1 \end{align*}$$

2.
   a. $g(0)=\ln(1)-0=0$. The derivative of $\dfrac{2x}{2+x}$ is:

      $$\dfrac{2(2+x)-2x\times1}{(2+x)^2}=\dfrac{4}{(2+x)^2}$$

      So:

      $$\begin{align*} g'(x) &= \dfrac{1}{1+x}-\dfrac{4}{(2+x)^2} \\ &= \dfrac{(2+x)^2-4(1+x)}{(1+x)(2+x)^2} \\ &= \dfrac{4+4x+x^2-4-4x}{(1+x)(2+x)^2} \\ &= \dfrac{x^2}{(1+x)(2+x)^2} \end{align*}$$

   b. For $x\geqslant0$, the numerator is positive or zero and the denominator is strictly positive: $g'(x)\geqslant0$.

      Moreover, $1+x\geqslant1$ and $2+x\geqslant2$, so $(1+x)(2+x)^2\geqslant4$. Dividing ~x^2~ by a number greater than or equal to ~4~ gives at most $\dfrac{x^2}{4}$. **So $0\leqslant g'(x)\leqslant\dfrac{x^2}{4}$.**

   c. Since $g'(x)\geqslant0$, ~g~ is increasing on $[0\,;+\infty[$. So, for $x\geqslant0$, $g(x)\geqslant g(0)$, that is **$g(x)\geqslant0$**.

   d. The derivative of $\dfrac{x^3}{12}$ is $\dfrac{3x^2}{12}=\dfrac{x^2}{4}$. So:

      $$k'(x)=\dfrac{x^2}{4}-g'(x)$$

      By question 2) b), $k'(x)\geqslant0$: ~k~ is increasing on $[0\,;+\infty[$. Since ~k(0)=0~, we have $k(x)\geqslant0$, that is $g(x)\leqslant\dfrac{x^3}{12}$. With question 2) c), **$0\leqslant g(x)\leqslant\dfrac{x^3}{12}$**.

3.
   a. Since $n=\dfrac{1}{x}$:

      $$n+\dfrac{1}{2}=\dfrac{1}{x}+\dfrac{1}{2}=\dfrac{2+x}{2x}$$

      By definition of ~g~, we have $\ln(1+x)=g(x)+\dfrac{2x}{2+x}$. Question 1) c) gives:

      $$\begin{align*} d_n-d_{n+1} &= \dfrac{2+x}{2x}\times\ln(1+x)-1 \\ &= \dfrac{2+x}{2x}\times g(x)+1-1 \\ &= \dfrac{2+x}{2x}\times g(x) \end{align*}$$

   b. We multiply $0\leqslant g(x)\leqslant\dfrac{x^3}{12}$ by $\dfrac{2+x}{2x}$, which is positive:

      $$0\leqslant d_n-d_{n+1}\leqslant\dfrac{2+x}{2x}\times\dfrac{x^3}{12}$$

      The right-hand side is equal to $\dfrac{(2+x)x^2}{24}$. Since $x\leqslant1$, we have $2+x\leqslant3$, so it is less than or equal to $\dfrac{3x^2}{24}=\dfrac{x^2}{8}$. Since $x=\dfrac{1}{n}$, **$0\leqslant d_n-d_{n+1}\leqslant\dfrac{1}{8n^2}$**.

   c. Since $n\geqslant1$, we have $n+1\leqslant n+n=2n$. We multiply by ~4n~, which is positive: $4n(n+1)\leqslant8n^2$. The reciprocal function is decreasing on $]0\,;+\infty[$, so $\dfrac{1}{8n^2}\leqslant\dfrac{1}{4n(n+1)}$.

      Moreover:

      $$\dfrac{1}{n}-\dfrac{1}{n+1}=\dfrac{(n+1)-n}{n(n+1)}=\dfrac{1}{n(n+1)}$$

      Dividing by ~4~, $\dfrac{1}{4n(n+1)}=\dfrac{1}{4n}-\dfrac{1}{4(n+1)}$. With question 3) b):

      $$0\leqslant d_n-d_{n+1}\leqslant\dfrac{1}{4n}-\dfrac{1}{4(n+1)}$$

4.
   a. The left-hand inequality gives $d_n\geqslant d_{n+1}$: **the sequence ~(d_n)~ is decreasing**.

      The right-hand inequality can also be written, by grouping the terms in ~n~ on one side:

      $$d_n-\dfrac{1}{4n}\leqslant d_{n+1}-\dfrac{1}{4(n+1)}$$

      This is $c_n\leqslant c_{n+1}$: **the sequence ~(c_n)~ is increasing**.

   b. $c_1=1-\dfrac{1}{4}=\dfrac{3}{4}$. The sequence ~(c_n)~ is increasing, so $c_n\geqslant\dfrac{3}{4}$. Now $d_n=c_n+\dfrac{1}{4n}\geqslant c_n$, so **$d_n\geqslant\dfrac{3}{4}$**.

      The sequence ~(d_n)~ is decreasing and bounded below by $\dfrac{3}{4}$: **it converges**.

   c. Since $\dfrac{1}{4n}$ tends to ~0~, **the sequence ~(c_n)~ also converges to $\delta$**. It is increasing, so $c_n\leqslant\delta$. The sequence ~(d_n)~ is decreasing, so $d_n\geqslant\delta$. Thus **$d_n-\dfrac{1}{4n}\leqslant\delta\leqslant d_n$**.

   d. For ~n=10~:

      $$d_{10}=\ln(3628800)-10.5\ln(10)+10$$

      So $d_{10}\approx0.9273$, and $d_{10}-\dfrac{1}{40}\approx0.9023$. Thus **$0.902\leqslant\delta\leqslant0.928$**.

5.
   a. We calculate the logarithm of the denominator:

      $$\begin{align*} & \ln\left(\sqrt{n}\left(\dfrac{n}{e}\right)^n\right) \\ &= \dfrac{1}{2}\ln(n)+n(\ln(n)-1) \\ &= \left(n+\dfrac{1}{2}\right)\ln(n)-n \end{align*}$$

      So the logarithm of the quotient is $\ln(n!)-\left(n+\dfrac{1}{2}\right)\ln(n)+n$: **this is indeed ~d_n~**.

   b. The quotient is equal to $e^{d_n}$. The sequence ~(d_n)~ tends to $\delta$ and the exponential function is continuous, so **this quotient tends to $e^{\delta}=K$**.

      The exponential function is increasing, so $e^{0.902}\leqslant K\leqslant e^{0.928}$. Now $e^{0.902}\approx2.465$ and $e^{0.928}\approx2.529$, so **$2.46\leqslant K\leqslant2.53$**.

   c. $\sqrt{2\pi}\approx2.507$ does lie between ~2.46~ and ~2.53~. Since $\sqrt{2\pi n}=K\sqrt{n}$:

      $$\dfrac{n!}{S_n}=\dfrac{1}{K}\times\dfrac{n!}{\sqrt{n}\left(\dfrac{n}{e}\right)^n}$$

      The second factor tends to ~K~, so **$\dfrac{n!}{S_n}$ tends to $\dfrac{K}{K}=1$**.

   d. By questions 5) b) and 5) c), $\dfrac{n!}{S_n}=\dfrac{e^{d_n}}{e^{\delta}}=e^{d_n-\delta}$. Question 4) c) gives $\delta\leqslant d_n\leqslant\delta+\dfrac{1}{4n}$, so $0\leqslant d_n-\delta\leqslant\dfrac{1}{4n}$. The exponential function is increasing:

      $$1\leqslant\dfrac{n!}{S_n}\leqslant e^{\frac{1}{4n}}$$

      For ~n=100~, $e^{\frac{1}{400}}\approx1.0025$. **The error is less than ~0.26~%** of $S_{100}$, although ~100!~ is greater than $10^{157}$.

6.
   a. We use the properties of the logarithm to base ~10~, with $\log(1000)=3$:

      $$\begin{align*} & \log(S_{1000}) \\ &= \log\left(\sqrt{2000\pi}\right)+1000\log\left(\dfrac{1000}{e}\right) \\ &= \dfrac{1}{2}\log(2000\pi)+1000(3-\log(e)) \end{align*}$$

      The calculator gives **$\log(S_{1000})\approx2567.60$**.

   b. By question 5) d), for ~n=1000~:

      $$0\leqslant\ln\left(\dfrac{1000!}{S_{1000}}\right)\leqslant\dfrac{1}{4000}$$

      We divide by $\ln(10)$, which is positive:

      $$0\leqslant\log(1000!)-\log(S_{1000})\leqslant\dfrac{1}{4000\ln(10)}$$

      This upper bound is less than ~0.001~. So $2567\leqslant\log(1000!)<2568$: **~1000!~ has ~2568~ digits**.

   c. Python displays `2568`: **Stirling's formula gives the right number of digits**, without calculating ~1000!~.
