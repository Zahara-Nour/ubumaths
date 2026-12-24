Consider the sequence ~(u_n)~ defined by ~u_0=3~ and, for every natural number ~n~:

$$u_{n+1}=\dfrac{4u_n-2}{u_n+1}$$

Such a sequence is called **homographic**: each term is obtained from the previous one by a quotient of two linear expressions. To study it, we look for the **fixed points**, that is, the numbers that the relation leaves unchanged: if one term is equal to a fixed point, so are all the following ones.

1. First steps.
   a. Work out ~u_1~ and ~u_2~ as fractions in their simplest form.
   b. Prove that:

      $$u_{n+1}-1=\dfrac{3(u_n-1)}{u_n+1}$$

      Deduce that ~u_n>1~ for every natural number ~n~. Why is the sequence well defined?
2. A formula for ~u_n~.
   a. The fixed points are the solutions of the equation $\dfrac{4x-2}{x+1}=x$. Show that they are ~1~ and ~2~.
   b. For every natural number ~n~, let $v_n=\dfrac{u_n-2}{u_n-1}$. Prove that the sequence ~(v_n)~ is geometric with common ratio $\dfrac{2}{3}$, then express ~v_n~ in terms of ~n~.
   c. Prove that $u_n=\dfrac{2-v_n}{1-v_n}$. Which number does ~u_n~ approach as ~n~ becomes large?
3. Only one fixed point. Let ~(w_n)~ be the sequence defined by ~w_0=1~ and, for every natural number ~n~:

   $$w_{n+1}=\dfrac{w_n}{1+w_n}$$

   a. Show that ~0~ is the only fixed point and that ~w_n>0~ for every natural number ~n~.
   b. The previous method required two fixed points. Here we study the sequence with general term $\dfrac{1}{w_n}$. Prove that it is arithmetic and deduce ~w_n~ in terms of ~n~.
