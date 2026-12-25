The idea: before we multiply an inequality by a number, we must know the sign of this number. If we do not know it, we consider two cases, or we compare with zero.

1.
   a. We work out the reciprocal of each number.

      - For ~x=2~: $\dfrac{1}{2}\leqslant1$. The inequality is **true**.
      - For $x=\dfrac{1}{2}$: the reciprocal is ~2~, and $2\leqslant1$ is false. The inequality is **false**.
      - For ~x=-1~: the reciprocal is ~-1~, and $-1\leqslant1$. The inequality is **true**.

   b. The number ~-1~ is a solution of the inequality, but it is not in the interval $[1\,;+\infty[$. **The counterexample is ~-1~**: the pupil has lost at least one solution.

2.
   a. When we multiply by ~5~, we get ~10~ and ~15~: ~10<15~. The direction is the same. When we multiply by ~-5~, we get ~-10~ and ~-15~: ~-10> -15~. The direction has changed.
   b. We must know **the sign of this number**. If it is strictly positive, the direction of the inequality does not change. If it is strictly negative, the direction changes.
   c. The pupil multiplies by ~x~ without changing the direction. **So the pupil assumes that ~x>0~**, without saying it. But ~x~ can be negative.

3.
   a. We look at the two cases one after the other.

      **Case ~x>0~.** We multiply by ~x~, which is strictly positive: the direction does not change. We get $1\leqslant x$. In this case, the solutions are the numbers in $[1\,;+\infty[$.

      **Case ~x<0~.** We multiply by ~x~, which is strictly negative: the direction changes. We get $1\geqslant x$. This is true for all negative numbers. In this case, all the numbers in $]-\infty\,;0[$ are solutions.

   b. We put together the solutions of the two cases. **The solution set is $]-\infty\,;0[\,\cup\,[1\,;+\infty[$.** The pupil forgot **all the strictly negative numbers**.

   c. We write both terms over the same denominator ~x~, which is not zero:

      $$\begin{align*} \dfrac{1}{x}-1 &= \dfrac{1}{x}-\dfrac{x}{x} \\ &= \dfrac{1-x}{x} \end{align*}$$

   d. A sign table needs a quotient or a product, compared with zero.

      We find the sign of each factor. ~1-x>0~ is equivalent to ~x<1~: ~1-x~ is positive before ~1~, zero at ~1~, negative after. The denominator ~x~ is negative before ~0~, positive after. It must not be zero: ~0~ is a forbidden value. We then apply the rule of signs in each column.

      ```variation
      variable: x
      domain: -inf, 0, 1, +inf

      sign: 1-x
        -inf,0: +
        0,1: +
        1: z
        1,+inf: -

      sign: x
        -inf,0: -
        0: z
        0,1: +
        1,+inf: +

      sign: \dfrac{1-x}{x}
        -inf,0: -
        0: ||
        0,1: +
        1: z
        1,+inf: -
      ```

      $\dfrac{1}{x}\leqslant1$ is equivalent to $\dfrac{1-x}{x}\leqslant0$. So we keep the "minus" columns and the zero. The number ~1~ is included, because the quotient is zero there. The number ~0~ is excluded, because it is the forbidden value.

      **We find $]-\infty\,;0[\,\cup\,[1\,;+\infty[$ again.**

4.
   a. We get $2x+1\geqslant x-3$. We subtract ~x~, then ~1~: $x\geqslant-4$. We find the numbers greater than or equal to ~-4~, except ~3~.
   b. For ~x=0~, the quotient is $\dfrac{1}{-3}=-\dfrac{1}{3}$, which is smaller than ~1~. So ~0~ is not a solution, although $0\geqslant-4$.

      For ~x=-5~, the quotient is $\dfrac{-9}{-8}=\dfrac{9}{8}$, which is greater than ~1~. So ~-5~ is a solution, although ~-5< -4~.

      **The answer of question a) is wrong twice**: it contains a number that does not work, and it forgets a number that works.

   c. We write ~1~ with the denominator ~x-3~, which is not zero. Be careful with the brackets:

      $$\begin{align*} \dfrac{2x+1}{x-3}-1 &= \dfrac{2x+1}{x-3}-\dfrac{x-3}{x-3} \\ &= \dfrac{2x+1-(x-3)}{x-3} \\ &= \dfrac{2x+1-x+3}{x-3} \\ &= \dfrac{x+4}{x-3} \end{align*}$$

   d. We compare with zero.

      So the inequality is equivalent to $\dfrac{x+4}{x-3}\geqslant0$. ~x+4>0~ is equivalent to ~x> -4~, and ~x-3>0~ is equivalent to ~x>3~. The number ~3~ is the forbidden value.

      ```variation
      variable: x
      domain: -inf, -4, 3, +inf

      sign: x+4
        -inf,-4: -
        -4: z
        -4,3: +
        3,+inf: +

      sign: x-3
        -inf,-4: -
        -4,3: -
        3: z
        3,+inf: +

      sign: \dfrac{x+4}{x-3}
        -inf,-4: +
        -4: z
        -4,3: -
        3: ||
        3,+inf: +
      ```

      We keep the "plus" columns and the zero. The number ~-4~ is included, because the quotient is zero there. The number ~3~ is excluded, because it is the forbidden value. **The solution set is $]-\infty\,;-4]\,\cup\,]3\,;+\infty[$.**

5.
   a. For ~x=-1~: ~x^2=1~ and ~3x=-3~. Now ~1> -3~, so ~-1~ is a solution. But ~-1~ is not greater than ~3~: **this solution has been lost**. We divided by ~x~ as if ~x~ were positive.
   b. We factorise: ~x^2-3x=x(x-3)~. The inequality ~x^2>3x~ is equivalent to ~x(x-3)>0~. The factor ~x~ is positive after ~0~, and the factor ~x-3~ is positive after ~3~.

      ```variation
      variable: x
      domain: -inf, 0, 3, +inf

      sign: x
        -inf,0: -
        0: z
        0,3: +
        3,+inf: +

      sign: x-3
        -inf,0: -
        0,3: -
        3: z
        3,+inf: +

      sign: x(x-3)
        -inf,0: +
        0: z
        0,3: -
        3: z
        3,+inf: +
      ```

      We keep the "plus" columns. The numbers ~0~ and ~3~ are excluded, because the inequality is strict and the product is zero there. **The solution set is $]-\infty\,;0[\,\cup\,]3\,;+\infty[$.**

   c. The equation is equivalent to ~x(x-3)=0~. A product is zero when one of its factors is zero: ~x=0~ or ~x=3~. **The solutions are ~0~ and ~3~.** When we divide by ~x~, we only find ~x=3~: **we lose the solution ~0~**, because we cannot divide by ~0~.
   d. We first look at the sign of ~x^2+1~.

      For every real number ~x~, we have $x^2\geqslant0$, so $x^2+1\geqslant1$. The number ~x^2+1~ is always strictly positive: we can multiply by it, and the direction never changes. Each line is equivalent to the one before:

      $$\begin{align*} \dfrac{4}{x^2+1} &\geqslant 2 \\ 4 &\geqslant 2(x^2+1) \\ 4 &\geqslant 2x^2+2 \\ 2 &\geqslant 2x^2 \\ 1 &\geqslant x^2 \end{align*}$$

      The numbers whose square is at most ~1~ are the numbers between ~-1~ and ~1~. Both endpoints are included, because their square is equal to ~1~. **The solution set is $[-1\,;1]$.**

6.
   a. The program tests the numbers from ~-3~ to ~3~, in steps of ~0.1~, except ~0~. This makes ~60~ numbers. We leave out ~0~, because it has no reciprocal: the calculation `1 / x` would give an error.
   b. A number is printed when the two functions disagree. By question 3), this happens for the strictly negative numbers: `vraie(x)` returns `True` and `copie(x)` returns `False`. For the strictly positive numbers, the two answers are the same. **The program prints `-3.0`, `-2.9`, and so on up to `-0.1`. There are ~30~ numbers.**
   c. **The numbers printed are exactly the negative numbers tested.** The pupil is right for the positive numbers, and wrong for all the negative numbers tested. The case ~x<0~ is indeed the one that was forgotten.
   d. **No.** Such a program only tests a limited number of values, here ~60~. It can miss a counterexample which is not in the list. One counterexample is enough to prove that an answer is wrong, but trials are not enough to prove that it is right.
