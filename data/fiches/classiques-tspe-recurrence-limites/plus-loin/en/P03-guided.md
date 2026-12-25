An insect population changes every year. Let ~u_n~ be the fraction of the maximum population present in year ~n~: ~0~ if the species has died out, ~1~ if the environment is full. When there are few insects, they multiply; when there are too many, food runs short. We choose the following model, called the **logistic map**: ~u_0~ is in the interval $[0\,;1]$ and, for every natural number ~n~:

$$u_{n+1}=r\,u_n(1-u_n)$$

The number ~r~, a constant in the interval $[0\,;4]$, measures the fertility of the species.

1. **First properties.**
   a. Prove that $x(1-x)\leqslant\dfrac{1}{4}$ for every real number ~x~. You may expand $\left(x-\dfrac{1}{2}\right)^2$.
   b. Prove by induction that $0\leqslant u_n\leqslant1$ for every natural number ~n~.
   c. Suppose that ~r<1~. Prove by induction that $u_n\leqslant r^n\times u_0$ for every natural number ~n~. Deduce the limit of the sequence ~(u_n)~, and interpret it.
   d. Suppose that ~r>0~. A number ~c~ is a **fixed point** of the model when ~u_n=c~ implies ~u_{n+1}=c~: the population no longer changes. Prove that the fixed points are ~0~ and $1-\dfrac{1}{r}$.
2. **Observing.** The Python function `logistique(r, u, n)` (*logistique* means logistic, *termes* means terms) must return the list of terms from ~u_0~ to ~u_n~, where `u` starts as the value of ~u_0~. Fill in the dotted gap.

   ```python
   def logistique(r, u, n):
       termes = [u]
       for k in range(n):
           u = ............
           termes.append(u)
       return termes
   ```

   The instruction `logistique(2.5, 0.3, 107)[100:]` displays the terms from ~u_{100}~ to ~u_{107}~. Run it, then replace ~2.5~ by ~3.2~, by ~3.5~ and by ~3.9~. Describe what you observe in each case.
3. **Two values that swap.** Let ~r=3.2~. The program seems to give two alternating values. We are going to prove that such an alternation really exists. Let:

   $$\alpha=\dfrac{4.2-\sqrt{0.84}}{6.4}$$

   $$\beta=\dfrac{4.2+\sqrt{0.84}}{6.4}$$

   a. Prove that $\alpha+\beta=\dfrac{21}{16}$ and that $\alpha\times\beta=\dfrac{105}{256}$.
   b. Two numbers with sum ~s~ and product ~p~ are the solutions of the equation ~x^2-sx+p=0~. Deduce that:

      $$\alpha^2=\dfrac{21}{16}\alpha-\dfrac{105}{256}$$

   c. Prove that $3.2\alpha(1-\alpha)=\beta$. We assume that the same calculation gives $3.2\beta(1-\beta)=\alpha$. What are the terms of the sequence if $u_0=\alpha$?

   We say that $\alpha$ and $\beta$ form a **cycle** of length ~2~.
4. **A formula for ~r=4~.** Now let ~r=4~. We assume that, for every real number ~x~:

   $$\sin(2x)=2\sin(x)\cos(x)$$

   We write $\sin^2(x)$ for the square of $\sin(x)$ and, similarly, $\cos^2(x)$ for the square of $\cos(x)$.
   a. For practice: check the assumed formula for $x=\dfrac{\pi}{6}$.
   b. Prove that $4\sin^2(x)\left(1-\sin^2(x)\right)=\sin^2(2x)$ for every real number ~x~.
   c. Suppose that $u_0=\sin^2(t)$, where ~t~ is a real number. Prove by induction that, for every natural number ~n~:

      $$u_n=\sin^2(2^nt)$$

   d. We compare two starting points, built from ~t~ and from ~t+h~, where ~h~ is a tiny positive number. For a given ~n~, what is the difference between the two numbers whose sine we take? From which value of ~n~ does it exceed ~1~ if $h=10^{-6}$? And if $h=10^{-9}$?
5. **A tiny difference at the start.** Still with ~r=4~, we start on the one hand from ~0.3~, on the other hand from ~0.3+h~. The function `premier_ecart(h)` (*premier écart* means first gap) must return the first value of ~n~ for which the two sequences differ by more than ~0.1~. Fill in the dotted gap, then run it for $h=10^{-6}$, $h=10^{-9}$ and $h=10^{-12}$. In Python, $10^{-6}$ is written `1e-6`. What do we gain by measuring ~u_0~ a thousand times more accurately?

   ```python
   def premier_ecart(h):
       a = 0.3
       b = 0.3 + h
       n = 0
       while abs(a - b) <= 0.1:
           a = 4 * a * (1 - a)
           b = ............
           n = n + 1
       return n
   ```

6. **Even the computer gets it wrong.** Python keeps about sixteen significant figures and rounds every result. The following program (*deux écritures* means two ways of writing) works out in two ways the sequence with first term ~u_0=0.3~, with ~r=4~.

   ```python
   def deux_ecritures():
       a = 0.3
       b = 0.3
       n = 0
       while abs(a - b) <= 0.1:
           a = 4 * a * (1 - a)
           b = 4 * b - 4 * b * b
           n = n + 1
       return n, a, b
   ```

   a. Why should `a` and `b` stay equal? Run `deux_ecritures()` and explain the result, which may vary from one machine to another.
   b. There is nothing random in the model. Does that mean we can predict the state of the population in a hundred years' time?
