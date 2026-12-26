No fraction of integers is equal to $\pi$. Johann Heinrich Lambert proved it in the 18th century. Here is another proof, using integrals. The idea: if $\pi$ were a fraction, we could build an integer lying strictly between $0$ and $1$.

**Factorials.** For every integer $n\geqslant1$, let $n!$ ("$n$ factorial") be the product $1\times2\times\ldots\times n$. Let $0!=1$. So, for every integer $n\geqslant1$, we have $n!=n\times(n-1)!$.

**The integrals.** For every integer $n\geqslant0$ and every real number $x$, let:

$$f_n(x)=\dfrac{(x(\pi-x))^n}{n!}$$

So we have $f_0(x)=1$ and $f_1(x)=x(\pi-x)$. Let also:

$$I_n=\int_0^{\pi} f_n(x)\sin(x)\,\mathrm{d}x$$

1. **Two values.**
   a. Calculate $I_0$.
   b. Using integration by parts twice, prove that $I_1=4$.
2. **Two derivatives.** Let $n$ be an integer, $n\geqslant2$, and $x$ a real number.
   a. Prove that $f_n'(x)=(\pi-2x)f_{n-1}(x)$. (This equality is also true for $n=1$.)
   b. Check that $(\pi-2x)^2=\pi^2-4x(\pi-x)$ and that $x(\pi-x)f_{n-2}(x)=(n-1)f_{n-1}(x)$.
   c. Deduce that:

      $$f_n''(x)=\pi^2f_{n-2}(x)-(4n-2)f_{n-1}(x)$$

3. **A relation.** Let $n$ be an integer, $n\geqslant2$.
   a. Using integration by parts twice, prove that:

      $$I_n=-\int_0^{\pi} f_n''(x)\sin(x)\,\mathrm{d}x$$

   b. Deduce that $I_n=(4n-2)I_{n-1}-\pi^2I_{n-2}$. Calculate $I_2$.
4. **Bounds.** We accept without proof that, if a continuous function on $[0\,;\pi]$ is positive or zero and is not the zero function, then its integral from $0$ to $\pi$ is strictly positive.
   a. Prove that $0\leqslant x(\pi-x)\leqslant\dfrac{\pi^2}{4}$ for every $x$ in $[0\,;\pi]$.
   b. Deduce that, for every integer $n\geqslant0$:

      $$0<I_n\leqslant\dfrac{\pi}{n!}\left(\dfrac{\pi^2}{4}\right)^n$$

5. **Integers.** Suppose that $\pi=\dfrac{p}{q}$, where $p$ and $q$ are two strictly positive integers. For every integer $n\geqslant0$, let $K_n=q^nI_n$.
   a. Calculate $K_0$ and $K_1$. Prove that, for every integer $n\geqslant2$:

      $$K_n=(4n-2)q\times K_{n-1}-p^2\times K_{n-2}$$

   b. Prove by induction that $K_n$ is an integer for every integer $n\geqslant0$.
6. **The contradiction.**
   a. Let $c$ be a real number, $c>0$, and $N$ an integer such that $N\geqslant2c$. Prove that, for every integer $n\geqslant N$:

      $$\dfrac{c^{n+1}}{(n+1)!}\leqslant\dfrac{1}{2}\times\dfrac{c^n}{n!}$$

      Deduce that $\dfrac{c^n}{n!}$ tends to $0$ as $n$ tends to $+\infty$.
   b. By choosing $c=\dfrac{q\pi^2}{4}$, prove that $0<K_n<1$ from a certain rank onwards. Conclude.
   c. **Going even further.** Now suppose that it is $\pi^2$ that is equal to $\dfrac{p}{q}$, and keep $K_n=q^nI_n$. What does the relation in question 5) a) become? Prove that $\pi^2$ is irrational.
