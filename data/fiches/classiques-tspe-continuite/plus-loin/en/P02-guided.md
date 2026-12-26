Can a single equality be enough to recognise a function? We look for the functions ~f~, defined on $\mathbb{R}$, which satisfy relation (E): for **all** real numbers ~x~ and ~y~,

$$f(x+y)=f(x)+f(y)$$

1. **First consequences.**
   a. Let ~a~ be a real number. Check that the linear function ~f~ defined by ~f(x)=ax~ satisfies relation (E).

      From now on, we look for possible others: ~f~ is any function that satisfies (E).
   b. By choosing ~x~ and ~y~ well, prove that ~f(0)=0~.
   c. Prove that ~f(-x)=-f(x)~ for every real number ~x~.
2. **Integers, then fractions.** Let ~a=f(1)~.
   a. Let ~x~ be a real number. Prove by induction that, for every natural number ~n~:

      $$f(n\times x)=n\times f(x)$$

   b. Deduce that ~f(n)=an~ for every natural number ~n~, then that ~f(p)=ap~ for every integer ~p~.
   c. A **rational** number is a quotient $\dfrac{p}{q}$, where ~p~ is an integer and ~q~ is an integer greater than or equal to ~1~. By working out $f\left(q\times\dfrac{p}{q}\right)$ in two ways, prove that:

      $$f\left(\dfrac{p}{q}\right)=a\times\dfrac{p}{q}$$

3. **All real numbers.** Suppose now that ~f~ is **continuous** on $\mathbb{R}$. We are going to approach a real number by decimal numbers.

   **A tool: the integer part.** The integer part of a real number ~y~, written $⌊y⌋$, is the greatest integer less than or equal to ~y~. For example, $⌊3.7⌋=3$, $⌊5⌋=5$ and $⌊-1.3⌋=-2$. So the next integer, $⌊y⌋+1$, is strictly greater than ~y~:

   $$⌊y⌋\leqslant y<⌊y⌋+1$$

   Let ~x~ be a real number. For every natural number ~n~, let:

   $$d_n=\dfrac{⌊10^n\times x⌋}{10^n}$$

   a. For practice: let $x=\sqrt{2}$, with $\sqrt{2}\approx1.41421$. Work out ~d_0~, ~d_1~, ~d_2~ and ~d_3~.
   b. We return to any real number ~x~. Justify that ~d_n~ is a rational number, then prove that:

      $$x-\dfrac{1}{10^n}<d_n\leqslant x$$

      Deduce the limit of the sequence ~(d_n)~.
   c. Express ~f(d_n)~ in terms of ~a~ and ~d_n~. Deduce that ~f(x)=ax~, then conclude: what are all the functions that are continuous on $\mathbb{R}$ and satisfy (E)?
4. **A weaker hypothesis.** Suppose only that ~f~ satisfies (E) and that it is continuous at ~0~.
   a. Let ~x~ be a real number. Simplify ~f(x+h)-f(x)~ for every real number ~h~.
   b. Recall that ~f~ is continuous at ~x~ when $\lim\limits_{h \to 0} f(x+h)=f(x)$. Prove that ~f~ is continuous on $\mathbb{R}$. What can we conclude?
5. **Functions that preserve midpoints.** Let ~u~ be a function that is continuous on $\mathbb{R}$ and satisfies relation (M): for all real numbers ~x~ and ~y~,

   $$u\left(\dfrac{x+y}{2}\right)=\dfrac{u(x)+u(y)}{2}$$

   In other words, the image of the midpoint is the midpoint of the images. Let ~b=u(0)~ and ~v(x)=u(x)-b~.
   a. Prove that ~v~ also satisfies relation (M), and that ~v(0)=0~.
   b. Prove that $v\left(\dfrac{x}{2}\right)=\dfrac{v(x)}{2}$ for every real number ~x~. Deduce that ~v~ satisfies relation (E).
   c. Find all the functions that are continuous on $\mathbb{R}$ and satisfy relation (M).
