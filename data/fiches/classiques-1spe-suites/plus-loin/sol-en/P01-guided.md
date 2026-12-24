Each proof by induction is written in four parts: name the property, do the base case, then the inductive step, and conclude.

1.
   a. ~S_1=1~, ~S_2=1+3=4~, ~S_3=4+5=9~ and ~S_4=9+7=16~. These are the squares of ~1~, ~2~, ~3~ and ~4~: we conjecture that ~S_n=n^2~.

   b. The ~n~-th odd number is ~2n-1~; the next one is ~2(n+1)-1=2n+1~. So ~S_{n+1}=S_n+2n+1~.

      For every integer ~n>=1~, let $P(n)$ be the property “~S_n=n^2~”.

      **Base case**: ~S_1=1~ and ~1^2=1~, so $P(1)$ is true.

      **Inductive step**: let ~n>=1~ be an integer such that $P(n)$ is true, that is ~S_n=n^2~. We want to prove $P(n+1)$, that is ~S_{n+1}=(n+1)^2~.

      $$\begin{align*} S_{n+1} &= S_n+2n+1 \\ &= n^2+2n+1 \\ &= (n+1)^2 \end{align*}$$

      So $P(n+1)$ is true.

      **Conclusion**: $P(1)$ is true and the inductive step holds, so, for every integer ~n>=1~, **~S_n=n^2~**.

2.
   a. We apply the relation with ~n=0~, then ~n=1~, ~n=2~ and ~n=3~:

      $$\begin{align*} u_1 &= 2\times1-0+1=3 \\ u_2 &= 2\times3-1+1=6 \\ u_3 &= 2\times6-2+1=11 \\ u_4 &= 2\times11-3+1=20 \end{align*}$$

      | $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $u_n$ | $1$ | $3$ | $6$ | $11$ | $20$ |
      | $2^n$ | $1$ | $2$ | $4$ | $8$ | $16$ |
      | $u_n-2^n$ | $0$ | $1$ | $2$ | $3$ | $4$ |

      We conjecture that ~u_n=2^n+n~.

   b. For every natural number ~n~, let $P(n)$ be the property “~u_n=2^n+n~”.

      **Base case**: ~u_0=1~ and ~2^0+0=1~, so $P(0)$ is true.

      **Inductive step**: let ~n~ be a natural number such that $P(n)$ is true, that is ~u_n=2^n+n~. We want to prove that ~u_{n+1}=2^{n+1}+n+1~.

      $$\begin{align*} u_{n+1} &= 2u_n-n+1 \\ &= 2(2^n+n)-n+1 \\ &= 2^{n+1}+2n-n+1 \\ &= 2^{n+1}+n+1 \end{align*}$$

      So $P(n+1)$ is true.

      **Conclusion**: $P(0)$ is true and the inductive step holds, so, for every natural number ~n~, **~u_n=2^n+n~**.

3. The real number ~x>0~ is fixed. For every natural number ~n~, let $P(n)$ be the property “~(1+x)^n>=1+nx~”.

   **Base case**: ~(1+x)^0=1~ and ~1+0*x=1~. Indeed ~1>=1~, so $P(0)$ is true.

   **Inductive step**: let ~n~ be a natural number such that $P(n)$ is true, that is ~(1+x)^n>=1+nx~. Since ~1+x>0~, multiplying by ~1+x~ keeps the direction of the inequality:

   $$\begin{align*} (1+x)^{n+1} &\geqslant (1+nx)(1+x) \\ (1+x)^{n+1} &\geqslant 1+x+nx+nx^2 \\ (1+x)^{n+1} &\geqslant 1+(n+1)x+nx^2 \end{align*}$$

   Now ~nx^2>=0~, so ~1+(n+1)x+nx^2>=1+(n+1)x~. Hence ~(1+x)^{n+1}>=1+(n+1)x~: $P(n+1)$ is true.

   **Conclusion**: $P(0)$ is true and the inductive step holds, so, for every natural number ~n~, **~(1+x)^n>=1+nx~**.

4.
   a. Expanding: ~10(10^n+1)-9=10^{n+1}+10-9=10^{n+1}+1~.

      Suppose that $Q(n)$ is true: there is an integer ~k~ such that ~10^n+1=9k~. Then:

      $$\begin{align*} 10^{n+1}+1 &= 10\times9k-9 \\ &= 9(10k-1) \end{align*}$$

      Since ~10k-1~ is an integer, ~10^{n+1}+1~ is divisible by ~9~: $Q(n+1)$ is true. So the inductive step holds.

   b. We write ~10^n+1=(10^n-1)+2~. The number ~10^n-1~ is ~0~ if ~n=0~, and otherwise is written with ~n~ digits ~9~: it is always divisible by ~9~. So the remainder when ~10^n+1~ is divided by ~9~ is always ~2~, never ~0~: $Q(n)$ is not true for any natural number ~n~.

      It is the **base case** that is impossible: there is no value from which to start. Each domino would indeed knock over the next one, but none of them falls. The inductive step alone proves nothing.
