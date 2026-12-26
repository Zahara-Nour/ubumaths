The **Fibonacci sequence** is defined by $F_0=0$, $F_1=1$ and, for every natural number ~n~:

$$F_{n+2}=F_{n+1}+F_n$$

Each term is the sum of the previous two. So to work out $F_{30}$, it seems that we need all the terms before it. Here we look for a direct formula.

The idea is to look for other, simpler sequences that satisfy the same relation, called $(R)$:

$$w_{n+2}=w_{n+1}+w_n$$

1. Two geometric sequences.
   a. Solve the equation ~x^2=x+1~ in $\mathbb{R}$. Let $\phi$ be the positive solution (the **golden ratio**) and $\psi$ the negative solution.
   b. By multiplying the equality $\phi^2=\phi+1$ by $\phi^n$, prove that the sequence $(\phi^n)$ satisfies the relation $(R)$. Explain why the sequence $(\psi^n)$ satisfies it too.
2. The formula.
   a. Let ~A~ and ~B~ be two real numbers. Prove that the sequence with general term $w_n=A\phi^n+B\psi^n$ satisfies the relation $(R)$.
   b. Find ~A~ and ~B~ so that ~w_0=0~ and ~w_1=1~.
   c. Deduce **Binet's formula**: for every natural number ~n~,

      $$F_n=\dfrac{\phi^n-\psi^n}{\sqrt{5}}$$

3. A quick calculation.
   a. Prove that $\left|\dfrac{\psi^n}{\sqrt{5}}\right|<\dfrac{1}{2}$ for every natural number ~n~. Deduce that $F_n$ is the integer closest to $\dfrac{\phi^n}{\sqrt{5}}$.
   b. Work out $F_{20}$ and $F_{30}$ with a calculator, without working out the previous terms.
4. Prove that $F_{n+1}-\phi F_n=\psi^n$. Deduce that the quotient $\dfrac{F_{n+1}}{F_n}$ gets closer and closer to $\phi$ as ~n~ becomes large.
