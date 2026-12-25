Everyone knows that $(a+b)^2=a^2+2ab+b^2$. We are looking for a formula for $(a+b)^n$, where ~n~ is an integer, $n\geqslant1$, and where ~a~ and ~b~ are two real numbers. It is called **Newton's binomial formula**:

$$\begin{align*} (a+b)^n &= \dbinom{n}{0}b^n+\dbinom{n}{1}ab^{n-1}+\ldots \\ &+\dbinom{n}{k}a^kb^{n-k}+\ldots+\dbinom{n}{n}a^n \end{align*}$$

The number placed in front of $a^kb^{n-k}$ is called the **coefficient** of this term.

1. Warm up.
   a. Expand $(a+b)^3$ starting from $(a+b)^2$.
   b. Check the binomial formula for ~n=2~ and ~n=3~.
2. A proof by counting. We write $(a+b)^n=(a+b)\times(a+b)\times\ldots\times(a+b)$, with ~n~ factors. When we expand without grouping anything, we choose either ~a~ or ~b~ in each factor, and we multiply the letters chosen.
   a. How many products do we get? Under what condition is a product equal to $a^kb^{n-k}$?
   b. Deduce the binomial formula.
3. A proof by induction. We assume that the formula is true for an integer $n\geqslant1$, and we expand $(a+b)^{n+1}=a(a+b)^n+b(a+b)^n$.
   a. Let ~k~ be an integer from ~1~ to ~n~. Show that the coefficient of $a^kb^{n+1-k}$ is $\dbinom{n}{k-1}+\dbinom{n}{k}$.
   b. Complete the proof.
4. Use it.
   a. Expand $(x+2)^5$.
   b. What is the coefficient of $x^3$ in the expansion of $(2x-1)^6$?
   c. Calculate $11^4$ and $11^5$. Compare their digits with rows ~4~ and ~5~ of Pascal's triangle, and explain.
   d. Write $1.01^{10}=(0.01+1)^{10}$ and calculate by hand the sum of the first four terms of the formula. Compare with the calculator.
5. Sums of coefficients.
   a. Calculate $\dbinom{n}{0}+\dbinom{n}{1}+\ldots+\dbinom{n}{n}$. What does this sum count, for a set with ~n~ elements?
   b. By choosing $a=-1$ and ~b=1~, show that a set with ~n~ elements, with $n\geqslant1$, has as many subsets with an even number of elements as subsets with an odd number of elements.
   c. Let $f(x)=(1+x)^n$. Write $f'(x)$ in two ways, then show that:

      $$\dbinom{n}{1}+2\dbinom{n}{2}+\ldots+n\times\dbinom{n}{n}=n\,2^{n-1}$$

      Deduce the average number of elements of a subset, all subsets being equally likely.
6. A number that is almost an integer.
   a. Let $S=(2+\sqrt{3})^{10}+(2-\sqrt{3})^{10}$. Expand both powers and show that ~S~ is an integer.
   b. Calculate ~S~.
   c. We are given that $\sqrt{3}>1.73$. Show that $0<(2-\sqrt{3})^{10}<10^{-5}$. What can be said about the first digits after the decimal point of $(2+\sqrt{3})^{10}$?
