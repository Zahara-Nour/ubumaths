A sequence that satisfies $(R)$ is entirely determined by its first two terms. So it is enough to build, from geometric sequences, a sequence that satisfies $(R)$ and starts with ~0~ and ~1~.

1.
   a. The equation can be written ~x^2-x-1=0~. Its discriminant is $\Delta=(-1)^2-4\times1\times(-1)=5$. It is strictly positive: there are two solutions.

      $$\begin{align*} \phi &= \dfrac{1+\sqrt{5}}{2}\approx1.618 \\ \psi &= \dfrac{1-\sqrt{5}}{2}\approx-0.618 \end{align*}$$

   b. We multiply both sides of $\phi^2=\phi+1$ by $\phi^n$:

      $$\phi^{n+2}=\phi^{n+1}+\phi^n$$

      This is the relation $(R)$ for the sequence $(\phi^n)$. The number $\psi$ is a solution of the same equation, so $\psi^2=\psi+1$. Multiplying by $\psi^n$, we get $\psi^{n+2}=\psi^{n+1}+\psi^n$: the sequence $(\psi^n)$ also satisfies $(R)$.

2.
   a. We use question 1) b), then regroup the terms:

      $$\begin{align*} w_{n+2} &= A\phi^{n+2}+B\psi^{n+2} \\ &= A(\phi^{n+1}+\phi^n)+B(\psi^{n+1}+\psi^n) \\ &= (A\phi^{n+1}+B\psi^{n+1})+(A\phi^n+B\psi^n) \\ &= w_{n+1}+w_n \end{align*}$$

   b. ~w_0=A+B~ and $w_1=A\phi+B\psi$. The condition ~w_0=0~ gives ~B=-A~. The condition ~w_1=1~ then becomes $A(\phi-\psi)=1$. Now:

      $$\phi-\psi=\dfrac{1+\sqrt{5}}{2}-\dfrac{1-\sqrt{5}}{2}=\sqrt{5}$$

      So $A=\dfrac{1}{\sqrt{5}}$ and $B=-\dfrac{1}{\sqrt{5}}$.

   c. With these values, $w_n=\dfrac{\phi^n-\psi^n}{\sqrt{5}}$. The sequences ~(w_n)~ and $(F_n)$ have the same first two terms, ~0~ and ~1~.

      If $w_n=F_n$ and $w_{n+1}=F_{n+1}$ for some ~n~, then $w_{n+2}=w_{n+1}+w_n=F_{n+1}+F_n=F_{n+2}$: the equality carries over to the next term. Step by step, all the terms are equal:

      $$F_n=\dfrac{\phi^n-\psi^n}{\sqrt{5}}$$

3.
   a. We have $|\psi|\approx0.618$, so $|\psi|<1$ and $|\psi^n|\leqslant1$ for every natural number ~n~. Moreover $\sqrt{5}>2$, so $\dfrac{1}{\sqrt{5}}<\dfrac{1}{2}$. Hence:

      $$\left|\dfrac{\psi^n}{\sqrt{5}}\right|\leqslant\dfrac{1}{\sqrt{5}}<\dfrac{1}{2}$$

      By Binet's formula, $\dfrac{\phi^n}{\sqrt{5}}-F_n=\dfrac{\psi^n}{\sqrt{5}}$. So the distance between the integer $F_n$ and $\dfrac{\phi^n}{\sqrt{5}}$ is strictly less than $\dfrac{1}{2}$: it is **the closest integer**.

   b. With a calculator:

      $$\dfrac{\phi^{20}}{\sqrt{5}}\approx6765.00003$$

      $$\dfrac{\phi^{30}}{\sqrt{5}}\approx832040.0000002$$

      So **$F_{20}=6765$** and **$F_{30}=832040$**.

4. We replace $F_{n+1}$ and $F_n$ using Binet's formula:

   $$\begin{align*} F_{n+1}-\phi F_n &= \dfrac{\phi^{n+1}-\psi^{n+1}-\phi^{n+1}+\phi\psi^n}{\sqrt{5}} \\ &= \dfrac{\psi^n(\phi-\psi)}{\sqrt{5}} \\ &= \psi^n \end{align*}$$

   because $\phi-\psi=\sqrt{5}$. For ~n>=1~, $F_n$ is not zero. We divide by $F_n$:

   $$\dfrac{F_{n+1}}{F_n}-\phi=\dfrac{\psi^n}{F_n}$$

   Since $|\psi|<1$, the number $\psi^n$ gets closer and closer to ~0~, while $F_n\geqslant1$. So the gap gets closer and closer to ~0~: **the quotient of two consecutive terms approaches the golden ratio $\phi\approx1.618034$**. For example:

   $$\begin{align*} \dfrac{F_6}{F_5} &= \dfrac{8}{5}=1.6 \\ \dfrac{F_{11}}{F_{10}} &= \dfrac{89}{55}\approx1.61818 \\ \dfrac{F_{16}}{F_{15}} &= \dfrac{987}{610}\approx1.618033 \end{align*}$$
