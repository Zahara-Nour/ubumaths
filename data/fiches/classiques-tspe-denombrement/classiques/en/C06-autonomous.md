Everyone knows that $(a+b)^2=a^2+2ab+b^2$. For every integer $n\geqslant1$ and all real numbers ~a~ and ~b~, **Newton's binomial formula** states that:

$$\begin{align*} (a+b)^n &= \dbinom{n}{0}b^n+\dbinom{n}{1}ab^{n-1}+\ldots \\ &+\dbinom{n}{k}a^kb^{n-k}+\ldots+\dbinom{n}{n}a^n \end{align*}$$

1. The proof.
   a. Write $(a+b)^n$ as a product of ~n~ equal factors, and prove the formula by counting.
   b. Prove it in another way, by induction on ~n~. *Hint.* Start from $(a+b)^{n+1}=a(a+b)^n+b(a+b)^n$ and use Pascal's rule.
   c. Expand $(x+2)^5$. What is the coefficient of $x^3$, that is, the number placed in front of $x^3$, in the expansion of $(2x-1)^6$?
2. Sums. Consider a set with ~n~ elements, with $n\geqslant1$.
   a. Find the number of its subsets again, using the binomial formula.
   b. Prove that it has as many subsets with an even number of elements as subsets with an odd number of elements.
   c. We choose a subset at random, all being equally likely. What is, on average, its number of elements? *Hint.* Differentiate the function $x\mapsto(1+x)^n$ in two ways.
3. A number that is almost an integer. Show that $(2+\sqrt{3})^{10}+(2-\sqrt{3})^{10}$ is an integer, and calculate it. We are given that $\sqrt{3}>1.73$. Deduce that, after the decimal point, the decimal expansion of $(2+\sqrt{3})^{10}$ starts with five digits 9.
