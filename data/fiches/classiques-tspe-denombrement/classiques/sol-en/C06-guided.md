Expanding a power means choosing a letter in each factor: the coefficients count these choices.

1.
   a. We multiply by $(a+b)$, then we group like terms:

      $$\begin{align*} (a+b)^3 &= (a^2+2ab+b^2)(a+b) \\ &= a^3+a^2b+2a^2b \\ &+2ab^2+ab^2+b^3 \\ &= a^3+3a^2b+3ab^2+b^3 \end{align*}$$

   b. For ~n=2~, the coefficients $\dbinom{2}{0}$, $\dbinom{2}{1}$, $\dbinom{2}{2}$ equal ~1~, ~2~, ~1~: the formula gives $b^2+2ab+a^2$. For ~n=3~, the coefficients equal ~1~, ~3~, ~3~, ~1~: it gives $b^3+3ab^2+3a^2b+a^3$. **In both cases, we find the right expansion.**

2.
   a. We choose between ~2~ letters in each of the ~n~ factors: by the multiplication principle, we get **$2^n$ products**. A product is equal to $a^kb^{n-k}$ when we have chosen ~a~ **in exactly ~k~ factors**, and therefore ~b~ in the ~n-k~ others.
   b. Choosing the ~k~ factors where we take ~a~ means choosing a combination of ~k~ factors out of ~n~. So there are $\dbinom{n}{k}$ products equal to $a^kb^{n-k}$. The integer ~k~ can take all the values from ~0~ to ~n~. We group the equal products: the coefficient of $a^kb^{n-k}$ is $\dbinom{n}{k}$. **This is the binomial formula.**

3.
   a. A term in $a^kb^{n+1-k}$ can come from two places.

      In $a(a+b)^n$, it comes from the term in $a^{k-1}b^{n+1-k}$ of $(a+b)^n$. Its coefficient is $\dbinom{n}{k-1}$, since $n-(k-1)=n+1-k$.

      In $b(a+b)^n$, it comes from the term in $a^kb^{n-k}$ of $(a+b)^n$. Its coefficient is $\dbinom{n}{k}$.

      **So the coefficient of $a^kb^{n+1-k}$ is $\dbinom{n}{k-1}+\dbinom{n}{k}$.**
   b. **Base case.** For ~n=1~, the formula gives $\dbinom{1}{0}b+\dbinom{1}{1}a=b+a$: it is true.

      **Inductive step.** We assume that the formula is true for an integer $n\geqslant1$. By Pascal's rule, for ~k~ from ~1~ to ~n~:

      $$\dbinom{n}{k-1}+\dbinom{n}{k}=\dbinom{n+1}{k}$$

      There remain the two extreme terms. The term $a^{n+1}$ comes only from $a\times a^n$, with coefficient $1=\dbinom{n+1}{n+1}$. The term $b^{n+1}$ comes only from $b\times b^n$, with coefficient $1=\dbinom{n+1}{0}$. The formula is true at rank ~n+1~.

      **Conclusion.** By induction, **the binomial formula is true for every integer $n\geqslant1$**.

4.
   a. We take ~a=x~, ~b=2~ and ~n=5~. The coefficients are ~1~, ~5~, ~10~, ~10~, ~5~, ~1~. Starting with the highest power of ~x~:

      $$\begin{align*} (x+2)^5 &= x^5+5x^4\times2+10x^3\times2^2 \\ &+10x^2\times2^3+5x\times2^4+2^5 \\ &= x^5+10x^4+40x^3 \\ &+80x^2+80x+32 \end{align*}$$

   b. We take ~a=2x~, ~b=-1~ and ~n=6~. The term in $x^3$ is obtained for ~k=3~:

      $$\dbinom{6}{3}(2x)^3(-1)^3=20\times8x^3\times(-1)=-160x^3$$

      **The coefficient is ~-160~.**
   c. We find **$11^4=14\,641$** and **$11^5=161\,051$**. We write $11=10+1$:

      $$\begin{align*} 11^4 &= 1\times10^4+4\times10^3+6\times10^2 \\ &+4\times10+1 \end{align*}$$

      All the coefficients have a single digit: they are the digits of $11^4$, and **we can read row ~4~ of Pascal's triangle**, 1, 4, 6, 4, 1.

      Row ~5~ is 1, 5, 10, 10, 5, 1. The number ~10~ is not a digit: when we do the addition, **it creates carries**, and we can no longer read row ~5~.
   d. We take ~a=0.01~, ~b=1~ and ~n=10~. The first four terms are ~1~, $10\times0.01$, $45\times0.01^2$ and $120\times0.01^3$. Their sum is:

      $$1+0.1+0.0045+0.00012=1.10462$$

      The calculator gives $1.01^{10}\approx1.104622$. **The difference is only about ~0.000002~**: the following terms are tiny.

5.
   a. We take ~a=1~ and ~b=1~ in the binomial formula:

      $$\dbinom{n}{0}+\dbinom{n}{1}+\ldots+\dbinom{n}{n}=2^n$$

      The number $\dbinom{n}{k}$ counts the subsets with ~k~ elements. **So the sum counts all the subsets of a set with ~n~ elements: there are $2^n$ of them.**
   b. For $a=-1$ and ~b=1~, the term number ~k~ is $\dbinom{n}{k}(-1)^k$, and $(-1+1)^n=0$ because $n\geqslant1$:

      $$\dbinom{n}{0}-\dbinom{n}{1}+\dbinom{n}{2}-\ldots+(-1)^n\times\dbinom{n}{n}=0$$

      The terms preceded by the sign $+$ are those where ~k~ is even: their sum is the number of subsets with an even number of elements. The terms preceded by the sign $-$ count the other subsets. The difference is zero: **there are as many subsets of each kind**, that is, $2^{n-1}$.
   c. **First way.** We differentiate the power: $f'(x)=n(1+x)^{n-1}$.

      **Second way.** We expand with ~a=x~ and ~b=1~, then we differentiate each term:

      $$\begin{align*} f(x) &= \dbinom{n}{0}+\dbinom{n}{1}x+\ldots+\dbinom{n}{n}x^n \\ f'(x) &= \dbinom{n}{1}+2\dbinom{n}{2}x+\ldots+n\times\dbinom{n}{n}x^{n-1} \end{align*}$$

      For ~x=1~, the first way gives $n\,2^{n-1}$ and the second gives the required sum. **They are equal.**

      This sum is the total of the numbers of elements of all the subsets, because there are $\dbinom{n}{k}$ subsets with ~k~ elements. We divide by the number $2^n$ of subsets, which are equally likely:

      $$\dfrac{n\,2^{n-1}}{2^n}=\dfrac{n}{2}$$

      **On average, a subset contains half of the elements.**

6.
   a. In $(2+\sqrt{3})^{10}$, the term number ~k~ is $\dbinom{10}{k}(\sqrt{3})^k\,2^{10-k}$. In $(2-\sqrt{3})^{10}$, it is $\dbinom{10}{k}(-\sqrt{3})^k\,2^{10-k}$.

      If ~k~ is odd, these two terms are opposite: they cancel out. If ~k~ is even, they are equal, and $(\sqrt{3})^k=3^{\frac{k}{2}}$ is an integer. **So the sum ~S~ contains only integers: it is an integer.**
   b. There remains twice the sum of the terms where ~k~ is even:

      | $k$ | calculation | value |
      | --- | --- | --- |
      | $0$ | $1\times1\times1\,024$ | $1\,024$ |
      | $2$ | $45\times3\times256$ | $34\,560$ |
      | $4$ | $210\times9\times64$ | $120\,960$ |
      | $6$ | $210\times27\times16$ | $90\,720$ |
      | $8$ | $45\times81\times4$ | $14\,580$ |
      | $10$ | $1\times243\times1$ | $243$ |

      The total is $262\,087$, so **$S=2\times262\,087=524\,174$**.
   c. We have $1.73<\sqrt{3}<2$, so $0<2-\sqrt{3}<0.27$. The function $x\mapsto x^{10}$ is strictly increasing on $[0\,;+\infty[$, so:

      $$0<(2-\sqrt{3})^{10}<0.27^{10}<10^{-5}$$

      Indeed, $0.27^{10}\approx2.1\times10^{-6}$. Now $(2+\sqrt{3})^{10}=S-(2-\sqrt{3})^{10}$, so:

      $$524\,173.99999<(2+\sqrt{3})^{10}<524\,174$$

      **After the decimal point, the decimal expansion starts with five digits 9**: this number is almost an integer. More precisely, $(2+\sqrt{3})^{10}\approx524\,173.999998$.
