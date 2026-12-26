Expanding a power means choosing a letter in each factor: the coefficients count these choices.

1.
   a. We write $(a+b)^n=(a+b)\times(a+b)\times\ldots\times(a+b)$, with ~n~ factors. Expanding means choosing ~a~ or ~b~ in each factor, multiplying the letters chosen, then adding all the products obtained.

      A product is equal to $a^kb^{n-k}$ when we have chosen ~a~ in exactly ~k~ factors. Choosing these factors means choosing a combination of ~k~ factors out of ~n~: so there are $\dbinom{n}{k}$ products equal to $a^kb^{n-k}$. The integer ~k~ takes all the values from ~0~ to ~n~. **By grouping the equal products, we get the binomial formula.**
   b. **Base case.** For ~n=1~, the formula gives $\dbinom{1}{0}b+\dbinom{1}{1}a=b+a$: it is true.

      **Inductive step.** We assume that the formula is true for an integer $n\geqslant1$. We expand $(a+b)^{n+1}=a(a+b)^n+b(a+b)^n$.

      Let ~k~ be an integer from ~1~ to ~n~. A term in $a^kb^{n+1-k}$ comes from $a\times a^{k-1}b^{n+1-k}$, with coefficient $\dbinom{n}{k-1}$, and from $b\times a^kb^{n-k}$, with coefficient $\dbinom{n}{k}$. By Pascal's rule, its coefficient is:

      $$\dbinom{n}{k-1}+\dbinom{n}{k}=\dbinom{n+1}{k}$$

      The extreme terms $a^{n+1}$ and $b^{n+1}$ each have the coefficient ~1~, equal to $\dbinom{n+1}{n+1}$ and to $\dbinom{n+1}{0}$. The formula is true at rank ~n+1~.

      **Conclusion.** By induction, **the formula is true for every integer $n\geqslant1$**.
   c. We take ~a=x~, ~b=2~ and ~n=5~. The coefficients are ~1~, ~5~, ~10~, ~10~, ~5~, ~1~:

      $$\begin{align*} (x+2)^5 &= x^5+5x^4\times2+10x^3\times2^2 \\ &+10x^2\times2^3+5x\times2^4+2^5 \\ &= x^5+10x^4+40x^3 \\ &+80x^2+80x+32 \end{align*}$$

      For $(2x-1)^6$, we take ~a=2x~, ~b=-1~ and ~n=6~. The term in $x^3$ is obtained for ~k=3~:

      $$\dbinom{6}{3}(2x)^3(-1)^3=20\times8x^3\times(-1)=-160x^3$$

      **The coefficient is ~-160~.**

2.
   a. The number of subsets with ~k~ elements is $\dbinom{n}{k}$. We take ~a=1~ and ~b=1~ in the binomial formula:

      $$\dbinom{n}{0}+\dbinom{n}{1}+\ldots+\dbinom{n}{n}=2^n$$

      **The set has $2^n$ subsets.**
   b. We take $a=-1$ and ~b=1~. Since $n\geqslant1$, $(-1+1)^n=0$:

      $$\dbinom{n}{0}-\dbinom{n}{1}+\dbinom{n}{2}-\ldots+(-1)^n\times\dbinom{n}{n}=0$$

      The terms where ~k~ is even are preceded by the sign $+$: they count the subsets with an even number of elements. The others are preceded by the sign $-$. The difference is zero: **there are as many subsets of each kind**, that is, $2^{n-1}$.
   c. Let $f(x)=(1+x)^n$. Differentiating the power, $f'(x)=n(1+x)^{n-1}$. Expanding first, with ~a=x~ and ~b=1~, then differentiating each term:

      $$f'(x)=\dbinom{n}{1}+2\dbinom{n}{2}x+\ldots+n\times\dbinom{n}{n}x^{n-1}$$

      For ~x=1~, we get:

      $$\dbinom{n}{1}+2\dbinom{n}{2}+\ldots+n\times\dbinom{n}{n}=n\,2^{n-1}$$

      This is the total of the numbers of elements of all the subsets. We divide by their number $2^n$, since they are equally likely:

      $$\dfrac{n\,2^{n-1}}{2^n}=\dfrac{n}{2}$$

      **On average, a subset contains half of the elements.**

3. Let ~S~ be this sum. In $(2+\sqrt{3})^{10}$, the term number ~k~ is $\dbinom{10}{k}(\sqrt{3})^k\,2^{10-k}$. In $(2-\sqrt{3})^{10}$, it is $\dbinom{10}{k}(-\sqrt{3})^k\,2^{10-k}$.

   If ~k~ is odd, these two terms are opposite and cancel out. If ~k~ is even, they are equal, and $(\sqrt{3})^k=3^{\frac{k}{2}}$ is an integer. **So ~S~ is an integer.** It equals twice the sum of the terms where ~k~ is even:

   | $k$ | calculation | value |
   | --- | --- | --- |
   | $0$ | $1\times1\times1\,024$ | $1\,024$ |
   | $2$ | $45\times3\times256$ | $34\,560$ |
   | $4$ | $210\times9\times64$ | $120\,960$ |
   | $6$ | $210\times27\times16$ | $90\,720$ |
   | $8$ | $45\times81\times4$ | $14\,580$ |
   | $10$ | $1\times243\times1$ | $243$ |

   The total is $262\,087$, so **$S=2\times262\,087=524\,174$**.

   We have $1.73<\sqrt{3}<2$, so $0<2-\sqrt{3}<0.27$. The function $x\mapsto x^{10}$ is strictly increasing on $[0\,;+\infty[$, and $0.27^{10}\approx2.1\times10^{-6}$. So:

   $$0<(2-\sqrt{3})^{10}<0.27^{10}<10^{-5}$$

   Now $(2+\sqrt{3})^{10}=S-(2-\sqrt{3})^{10}$, so:

   $$524\,173.99999<(2+\sqrt{3})^{10}<524\,174$$

   **After the decimal point, the decimal expansion does start with five digits 9**: this number is almost an integer.
