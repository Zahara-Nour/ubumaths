**Factorials.** For every integer $n\geqslant1$, let ~n!~ ("~n~ factorial") be the product of the integers from ~1~ to ~n~:

$$n!=1\times2\times3\times\ldots\times n$$

For example, $1!=1$, $3!=1\times2\times3=6$ and $10!=3628800$. To go from ~n!~ to ~(n+1)!~, we multiply by ~n+1~:

$$(n+1)!=n!\times(n+1)$$

These numbers grow so fast that calculating them becomes tedious. In 1730, the Scottish mathematician James Stirling published a formula that gives an excellent approximation of them, without multiplying all the integers. In modern notation, it is written:

$$S_n=\sqrt{2\pi n}\left(\dfrac{n}{e}\right)^n$$

**Aim of the exercise.** To understand where this formula comes from, and to show that the quotient $\dfrac{n!}{S_n}$ tends to ~1~.

**The idea.** The logarithm turns a product into a sum. So we study $\ln(n!)$, from which we subtract its main part, $\left(n+\dfrac{1}{2}\right)\ln(n)-n$. We show that what remains, written ~d_n~, has a limit.

**Reminders.** A decreasing sequence that is bounded below converges, and all its terms are greater than or equal to its limit. All the terms of an increasing sequence that converges are less than or equal to its limit.

1. **What remains.** For every integer $n\geqslant1$, let:

   $$d_n=\ln(n!)-\left(n+\dfrac{1}{2}\right)\ln(n)+n$$

   a. Show that ~d_1=1~ and that $d_2=2-\dfrac{3}{2}\ln(2)$.
   b. Explain why $\ln((n+1)!)=\ln(n!)+\ln(n+1)$. Deduce that:

      $$d_{n+1}=\ln(n!)-\left(n+\dfrac{1}{2}\right)\ln(n+1)+n+1$$

   c. Show that:

      $$d_n-d_{n+1}=\left(n+\dfrac{1}{2}\right)\ln\left(1+\dfrac{1}{n}\right)-1$$

2. **An auxiliary function.** To know whether $d_n-d_{n+1}$ is small, we need an accurate approximation of $\ln(1+x)$. We compare it with $\dfrac{2x}{2+x}$. For every $x\geqslant0$, let:

   $$g(x)=\ln(1+x)-\dfrac{2x}{2+x}$$

   a. Calculate ~g(0)~, then show that, for every $x\geqslant0$:

      $$g'(x)=\dfrac{x^2}{(1+x)(2+x)^2}$$

   b. By finding lower bounds for ~1+x~ and ~2+x~, show that $0\leqslant g'(x)\leqslant\dfrac{x^2}{4}$ for every $x\geqslant0$.
   c. Deduce that $g(x)\geqslant0$ for every $x\geqslant0$.
   d. Let $k(x)=\dfrac{x^3}{12}-g(x)$. Find the sign of $k'(x)$, then that of ~k(x)~. Deduce that, for every $x\geqslant0$:

      $$0\leqslant g(x)\leqslant\dfrac{x^3}{12}$$

3. **The gap between two terms.** Let ~n~ be an integer, $n\geqslant1$. Let $x=\dfrac{1}{n}$, so that $0<x\leqslant1$.
   a. Show that $n+\dfrac{1}{2}=\dfrac{2+x}{2x}$. Deduce, using question 1) c), that:

      $$d_n-d_{n+1}=\dfrac{2+x}{2x}\times g(x)$$

   b. Using question 2) d), show that:

      $$0\leqslant d_n-d_{n+1}\leqslant\dfrac{(2+x)x^2}{24}$$

      Using $x\leqslant1$, deduce that $0\leqslant d_n-d_{n+1}\leqslant\dfrac{1}{8n^2}$.
   c. Explain why $n+1\leqslant2n$, then why $\dfrac{1}{8n^2}\leqslant\dfrac{1}{4n(n+1)}$. Check that $\dfrac{1}{n}-\dfrac{1}{n+1}=\dfrac{1}{n(n+1)}$ and conclude that:

      $$0\leqslant d_n-d_{n+1}\leqslant\dfrac{1}{4n}-\dfrac{1}{4(n+1)}$$

4. **The limit.** For every integer $n\geqslant1$, let $c_n=d_n-\dfrac{1}{4n}$.
   a. Using question 3) c), show that the sequence ~(d_n)~ is decreasing and that the sequence ~(c_n)~ is increasing.
   b. Calculate ~c_1~. Deduce that $d_n\geqslant\dfrac{3}{4}$ for every integer $n\geqslant1$, then that the sequence ~(d_n)~ converges. Let $\delta$ ("delta") be its limit.
   c. What is the limit of the sequence ~(c_n)~? Explain why, for every integer $n\geqslant1$:

      $$d_n-\dfrac{1}{4n}\leqslant\delta\leqslant d_n$$

   d. Using $10!=3628800$, show that $0.902\leqslant\delta\leqslant0.928$.
5. **The formula.**
   a. Show that:

      $$d_n=\ln\left(\dfrac{n!}{\sqrt{n}\left(\dfrac{n}{e}\right)^n}\right)$$

   b. Let $K=e^{\delta}$. Deduce that the quotient $\dfrac{n!}{\sqrt{n}\left(\dfrac{n}{e}\right)^n}$ tends to ~K~. Show that $2.46\leqslant K\leqslant2.53$.
   c. We accept without proof that $K=\sqrt{2\pi}$. Check that this value agrees with the previous double inequality, then show that $\dfrac{n!}{S_n}$ tends to ~1~.
   d. Show that $\dfrac{n!}{S_n}=e^{d_n-\delta}$. Deduce that:

      $$1\leqslant\dfrac{n!}{S_n}\leqslant e^{\frac{1}{4n}}$$

      If we replace ~100!~ by $S_{100}$, what is the largest possible error, as a percentage of $S_{100}$?
6. **The digits of ~1000!~** For every ~x>0~, the **logarithm to base ~10~** of ~x~ is the number $\log(x)=\dfrac{\ln(x)}{\ln(10)}$. It has the same algebraic properties and the same direction of variation as $\ln$, and $\log(10^p)=p$ for every integer ~p~.

   An integer ~A~ has ~N~ digits when $10^{N-1}\leqslant A<10^N$, that is when $N-1\leqslant\log(A)<N$. For example, ~524~ has three digits: $10^2\leqslant524<10^3$, and $\log(524)\approx2.72$.
   a. Show that:

      $$\log(S_{1000})=\dfrac{1}{2}\log(2000\pi)+1000(3-\log(e))$$

      Give an approximate value to within ~0.01~.
   b. Using question 5) d), show that:

      $$0\leqslant\log(1000!)-\log(S_{1000})\leqslant\dfrac{1}{4000\ln(10)}$$

      Deduce the number of digits of ~1000!~.
   c. Check with Python. The instruction `str(A)` gives the number `A` written out in digits, and `len` counts these digits.

      ```python
      from math import factorial
      print(len(str(factorial(1000))))
      ```
