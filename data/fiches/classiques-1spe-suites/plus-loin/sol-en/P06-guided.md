In each case, we solve the associated equation. The number of its real solutions decides the form of the sequence.

1.
   a. $$\begin{align*} u_2 &= 5\times4-6\times1=14 \\ u_3 &= 5\times14-6\times4=46 \\ u_4 &= 5\times46-6\times14=146 \end{align*}$$

   b. Let ~(w_n)~ be the other sequence: ~w_0=u_0~ and ~w_1=u_1~. If the two sequences agree for the indices ~n~ and ~n+1~, then:

      $$w_{n+2}=5w_{n+1}-6w_n=5u_{n+1}-6u_n=u_{n+2}$$

      So they also agree for the index ~n+2~. Step by step, all their terms are equal: **two initial terms and the relation determine the whole sequence**.

2.
   a. The sequence ~(q^n)~ satisfies the relation if and only if, for every natural number ~n~, ~q^{n+2}=5q^{n+1}-6q^n~, that is:

      $$q^n\times q^2=q^n(5q-6)$$

      Since ~q!=0~, we have ~q^n!=0~ and we can divide by ~q^n~: the relation is equivalent to ~q^2=5q-6~.

      The equation can be written ~q^2-5q+6=0~. Its discriminant is $\Delta=25-24=1$. The solutions are:

      $$\dfrac{5-1}{2}=2\ \text{ and }\ \dfrac{5+1}{2}=3$$

   b. Let $w_n=A\times3^n+B\times2^n$. By question 2) a), ~3^{n+2}=5*3^{n+1}-6*3^n~ and ~2^{n+2}=5*2^{n+1}-6*2^n~. We work out:

      $$\begin{align*} 5w_{n+1} &= 5A\times3^{n+1}+5B\times2^{n+1} \\ 6w_n &= 6A\times3^n+6B\times2^n \end{align*}$$

      We subtract, grouping the terms in ~A~, then the terms in ~B~:

      $$5w_{n+1}-6w_n=A\times3^{n+2}+B\times2^{n+2}=w_{n+2}$$

      So the sequence ~(w_n)~ satisfies the relation.

      The conditions ~w_0=1~ and ~w_1=4~ become ~A+B=1~ and ~3A+2B=4~. We replace ~B~ by ~1-A~ in the second one: ~3A+2-2A=4~, so ~A=2~, and then ~B=-1~.

      The sequences ~(w_n)~ and ~(u_n)~ satisfy the same relation and have the same first two terms. By question 1) b), they are equal: **$u_n=2\times3^n-2^n$**. Check: $u_4=2\times81-16=146$.

3.
   a. The associated equation is ~q^2=4q-4~, that is ~q^2-4q+4=0~, or ~(q-2)^2=0~. Its only solution is ~2~.

      Let $w_n=n\times2^n$. We work out the right-hand side of the relation:

      $$\begin{align*} 4w_{n+1}-4w_n &= 4(n+1)2^{n+1}-4n\times2^n \\ &= 2(n+1)2^{n+2}-n\times2^{n+2} \\ &= (2n+2-n)2^{n+2} \\ &= (n+2)2^{n+2} \end{align*}$$

      We obtain ~w_{n+2}~: the sequence satisfies the relation.

   b. We look for ~A~ and ~B~ such that $(A+Bn)\times2^n$ equals ~1~ for ~n=0~ and ~6~ for ~n=1~. For ~n=0~: ~A=1~. For ~n=1~: ~2(A+B)=6~, so ~A+B=3~ and ~B=2~.

      This sequence satisfies the same relation as ~(v_n)~ and has the same first two terms. So they are equal, for the same reason as in question 1) b): **$v_n=(1+2n)\times2^n$**.

4.
   a. The associated equation is ~q^2=q-1~, that is ~q^2-q+1=0~. Its discriminant is $\Delta=1-4=-3$. It is strictly negative: the equation has **no real solution**. No geometric sequence ~(q^n)~, with ~q~ a non-zero real number, satisfies the relation.

   b. $$\begin{align*} t_2 &= 1-1=0 \\ t_3 &= 0-1=-1 \\ t_4 &= -1-0=-1 \\ t_5 &= -1-(-1)=0 \\ t_6 &= 0-(-1)=1 \\ t_7 &= 1-0=1 \end{align*}$$

      We have ~t_6=t_0~ and ~t_7=t_1~. So from ~t_6~ onwards, we start again with the same two terms and the same relation. Since two initial terms determine the whole sequence, we get the same values again: for every natural number ~n~, **~t_{n+6}=t_n~**. The sequence is **periodic**, with period ~6~.

      Since $100=6\times16+4$, we have ~t_{100}=t_4=-1~.
