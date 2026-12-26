People sometimes say that a function is continuous when we can draw its graph "without lifting the pencil". Here is a function for which this picture is no longer enough. Dirichlet gave it as an example in 1829.

**Reminders.** A **rational** number is a quotient $\dfrac{p}{q}$, where ~p~ is an integer and ~q~ is an integer greater than or equal to ~1~. A real number that is not rational is called **irrational**. The sum, the difference and the product of two rational numbers are rational; so is the quotient of a rational number by a non-zero rational number. We accept that $\sqrt{2}$ is irrational.

**Dirichlet's function** is the function ~D~ defined on $\mathbb{R}$ by:

$$D(x)=\begin{cases}1 & \text{if } x \text{ is rational}\\ 0 & \text{if } x \text{ is irrational}\end{cases}$$

1. **A few images.**
   a. Find $D\left(\dfrac{1}{3}\right)$, ~D(0.75)~ and $D(\sqrt{2})$.
   b. Using a proof by contradiction, prove that $1+\sqrt{2}$ is irrational. Deduce $D(1+\sqrt{2})$.
2. **A tool for proving that a function is not continuous.** Let ~F~ be a function defined on $\mathbb{R}$ and let ~c~ be a real number. We know that, if ~F~ is continuous at ~c~ and if a sequence ~(t_n)~ converges to ~c~, then the sequence ~(F(t_n))~ converges to ~F(c)~. So, if we find **a single** sequence ~(t_n)~ which converges to ~c~, whereas ~(F(t_n))~ does not converge to ~F(c)~, we have proved that ~F~ **is not continuous at ~c~**.

   For example, let ~H~ be the function equal to ~0~ if ~x<0~ and to ~1~ if $x\geqslant0$. The sequence with general term $t_n=-\dfrac{1}{n}$, with ~n>=1~, converges to ~0~. All its terms are strictly negative, so ~H(t_n)=0~: the sequence ~(H(t_n))~ converges to ~0~. But ~H(0)=1~. So ~H~ is not continuous at ~0~.

   We apply this tool to ~D~ at a **rational** number ~r~. For every integer ~n>=1~, let:

   $$u_n=r+\dfrac{\sqrt{2}}{n}$$

   a. Find the limit of the sequence ~(u_n)~.
   b. Express $\sqrt{2}$ in terms of ~n~, ~u_n~ and ~r~. Deduce, by contradiction, that ~u_n~ is irrational.
   c. Prove that ~D~ is not continuous at ~r~.
3. **At an irrational number.** The **integer part** of a real number ~y~, written $⌊y⌋$, is the greatest integer less than or equal to ~y~. For example, $⌊3.7⌋=3$, $⌊5⌋=5$ and $⌊-1.3⌋=-2$. So the next integer, $⌊y⌋+1$, is strictly greater than ~y~:

   $$⌊y⌋\leqslant y<⌊y⌋+1$$

   Let ~x~ be a real number. For every natural number ~n~, let:

   $$d_n=\dfrac{⌊10^n\times x⌋}{10^n}$$

   For example, for $x=\sqrt{2}$, the first terms are ~1~, ~1.4~, ~1.41~ and ~1.414~.

   a. Justify that ~d_n~ is rational, then prove that:

      $$x-\dfrac{1}{10^n}<d_n\leqslant x$$

      Deduce the limit of the sequence ~(d_n)~.
   b. Suppose that ~x~ is irrational. Prove that ~D~ is not continuous at ~x~.
   c. At which real numbers is the function ~D~ continuous? Why can we not draw its graph?
4. **Too many periods.** A real number ~T>0~ is a **period** of ~D~ when ~D(x+T)=D(x)~ for every real number ~x~.
   a. Let ~T~ be a strictly positive rational number. Prove that ~x+T~ is rational if and only if ~x~ is rational. Deduce that ~T~ is a period of ~D~.
   b. Does the function ~D~ have a smallest strictly positive period?
5. **Continuous at a single point.** Let ~f~ be the function defined on $\mathbb{R}$ by $f(x)=x\times D(x)$.
   a. Justify that $|f(x)|\leqslant|x|$ for every real number ~x~. Deduce that ~f~ is continuous at ~0~.
   b. Using the sequences ~(u_n)~ and ~(d_n)~, prove that ~f~ is not continuous at any non-zero real number.
6. **Differentiable at a single point.** Let ~g~ be the function defined on $\mathbb{R}$ by $g(x)=x^2\times D(x)$.
   a. For every non-zero real number ~h~, simplify $\dfrac{g(h)-g(0)}{h}$. Deduce that ~g~ is differentiable at ~0~ and give ~g'(0)~.
   b. Prove that ~g~ is not differentiable at any non-zero real number.
