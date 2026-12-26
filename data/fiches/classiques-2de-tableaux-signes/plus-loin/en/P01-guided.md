A **quadratic** is an expression of the form $ax^2+bx+c$, where $a$, $b$ and $c$ are three fixed numbers, with $a\neq0$. For example, ~x^2+6x+5~ is a quadratic. For which values of ~x~ is it positive? negative? Here is a method that gives the answer, on this example.

**Step 1: the aim.** The quadratic ~x^2+6x+5~ is a sum. But a sign table needs a **product**. So we try to factorise.

**Step 2: recognise the beginning of a square.** We know that ~(x+3)^2=x^2+6x+9~. The first two terms are exactly ~x^2+6x~. We subtract ~9~ from both sides:

$$x^2+6x=(x+3)^2-9$$

To find ~3~, we take **half** of ~6~: when we expand ~(x+3)^2~, the middle term is $2\times3\times x$. With a minus sign, it works the same way: ~x^2-10x~ is the beginning of ~(x-5)^2=x^2-10x+25~, so ~x^2-10x=(x-5)^2-25~.

**Step 3: substitute.** We replace ~x^2+6x~ in the quadratic:

$$\begin{align*} x^2+6x+5 &= (x+3)^2-9+5 \\ &= (x+3)^2-4 \end{align*}$$

This form, ~(x+3)^2-4~, is called the **completed square form** of the quadratic: a square, plus or minus a number. The letter ~x~ now appears only once.

**Step 4: factorise.** We have $4=2^2$. We recognise a difference of two squares, and we use $A^2-B^2=(A-B)(A+B)$ with ~A=x+3~ and ~B=2~:

$$\begin{align*} (x+3)^2-4 &= (x+3)^2-2^2 \\ &= (x+3-2)(x+3+2) \\ &= (x+1)(x+5) \end{align*}$$

**Step 5: draw the sign table.** The expression ~x+5~ is zero for ~x=-5~. It is a linear expression with coefficient ~1~, which is positive: it is negative before ~-5~ and positive after. In the same way, ~x+1~ is zero for ~x=-1~, negative before and positive after. The last row comes from the sign rule for a product.

```variation
variable: x
domain: -inf, -5, -1, +inf

sign: x+5
  -inf,-5: -
  -5: z
  -5,-1: +
  -1,+inf: +

sign: x+1
  -inf,-5: -
  -5,-1: -
  -1: z
  -1,+inf: +

sign: x^2+6x+5
  -inf,-5: +
  -5: z
  -5,-1: -
  -1: z
  -1,+inf: +
```

**Conclusion.** The quadratic ~x^2+6x+5~ is strictly negative on $]-5\,;-1[$, zero for ~x=-5~ and for ~x=-1~, and strictly positive on $]-\infty\,;-5[$ and on $]-1\,;+\infty[$. We check with two values: for ~x=0~, it equals ~5~, and for ~x=-3~, it equals ~-4~.

**Two useful remarks.** If the number in front of ~x^2~ is not ~1~, we first take it out as a factor: ~3x^2+18x+15=3(x^2+6x+5)~; in the same way, ~-x^2-6x-5=-(x^2+6x+5)~. If a positive number is not the square of an integer, it is still a square, that of its square root: $7=(\sqrt{7})^2$.

1. Your turn. We study the sign of ~x^2-4x-5~.
   a. Find the square that begins with ~x^2-4x~, then write ~x^2-4x~ using this square.
   b. Write ~x^2-4x-5~ in completed square form, then factorise.
   c. Draw the sign table of ~x^2-4x-5~, then solve the inequality ~x^2-4x-5<0~.
2. Two surprises.
   a. Write ~x^2-6x+9~ as a square. For which values of ~x~ is this quadratic zero? Can it be negative?
   b. Write ~x^2+2x+5~ in completed square form. Deduce its sign. Do we need a table?
3. A number in front of ~x^2~.
   a. Take out ~2~ as a factor in ~2x^2+4x-6~, then factorise the quadratic in brackets.
   b. Draw the sign table of ~2x^2+4x-6~. For which values of ~x~ is this quadratic strictly negative?
   c. Take out ~-1~ as a factor in ~-x^2+6x-8~, then draw its sign table. What is the effect of the minus sign in front of the bracket?
4. With a square root. We study the sign of ~x^2-2x-2~.
   a. Write this quadratic in completed square form, then factorise it.
   b. Solve the inequality $x^2-2x-2\geqslant0$.
5. Always strictly positive? The letters $b$ and $c$ stand for fixed real numbers.
   a. Write ~x^2+6x+c~ in completed square form.
   b. For which values of $c$ is the quadratic ~x^2+6x+c~ strictly positive for every real number ~x~? For the other values of $c$, give a value of ~x~ that does not work.
   c. Expand $\left(x+\dfrac{b}{2}\right)^2$, then write ~x^2+bx+c~ in completed square form.
   d. Prove that ~x^2+bx+c~ is strictly positive for every real number ~x~ if and only if ~b^2-4c<0~. In Year 12, this number ~b^2-4c~, which gives the result without redoing the calculation, will have a name: the discriminant.
6. A ball is thrown upwards. Its height, in metres, after ~t~ seconds is modelled by ~h(t)=-5t^2+20t+1~, for ~t~ between ~0~ and ~4~.
   a. Show that ~h(t)-16=-5(t^2-4t+3)~.
   b. Factorise ~t^2-4t+3~. For how long is the ball at a height of ~16~ metres or more?
   c. Write ~h(t)~ using the square ~(t-2)^2~. What is the maximum height of the ball, and when is it reached?
