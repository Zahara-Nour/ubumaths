Can a single equality be enough to recognise a function? We look for the functions ~f~, defined on $\mathbb{R}$, which satisfy relation (E): for **all** real numbers ~x~ and ~y~,

$$f(x+y)=f(x)+f(y)$$

**Two useful notions.** A **rational** number is a quotient $\dfrac{p}{q}$, where ~p~ is an integer and ~q~ is an integer greater than or equal to ~1~.

The **integer part** of a real number ~y~, written $⌊y⌋$, is the greatest integer less than or equal to ~y~. For example, $⌊3.7⌋=3$, $⌊5⌋=5$ and $⌊-1.3⌋=-2$. So the next integer, $⌊y⌋+1$, is strictly greater than ~y~:

$$⌊y⌋\leqslant y<⌊y⌋+1$$

1. **Relation (E).** Prove that the functions that are **continuous** on $\mathbb{R}$ and satisfy (E) are exactly the linear functions, that is, the functions of the form $x\mapsto ax$, where ~a~ is a real number.

   You may let ~a=f(1)~, then work out ~f(x)~ when ~x~ is a natural number, an integer, a rational number, and finally any real number. For this last step, you may study the sequence ~(d_n)~ defined, for every natural number ~n~, by:

   $$d_n=\dfrac{⌊10^n\times x⌋}{10^n}$$

   For example, for $x=\sqrt{2}$, its first terms are ~1~, ~1.4~, ~1.41~ and ~1.414~.
2. **A weaker hypothesis.** Suppose only that ~f~ satisfies (E) and that it is continuous at ~0~. Prove that ~f~ is still a linear function. Recall that ~f~ is continuous at ~x~ when $\lim\limits_{h \to 0} f(x+h)=f(x)$.
3. **Functions that preserve midpoints.** Find all the functions ~u~, continuous on $\mathbb{R}$, such that, for all real numbers ~x~ and ~y~:

   $$u\left(\dfrac{x+y}{2}\right)=\dfrac{u(x)+u(y)}{2}$$

   You may study the function ~v~ defined by ~v(x)=u(x)-u(0)~.
4. **A variation.** Find all the functions ~w~, continuous on $\mathbb{R}$, such that, for all real numbers ~x~ and ~y~:

   $$w(x+y)=w(x)+w(y)+2xy$$
