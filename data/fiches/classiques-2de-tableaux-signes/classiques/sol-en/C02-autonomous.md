The idea: before we multiply an inequality by a number, we must know the sign of this number. If we do not know it, we consider two cases, or we compare with zero.

1.
   a. We try ~x=-1~. Its reciprocal is ~-1~, and $-1\leqslant1$: the number ~-1~ is a solution. However, it is not in the interval $[1\,;+\infty[$. **The number ~-1~ is a counterexample.** Any other strictly negative number works too.
   b. **When we multiply both sides of an inequality by a strictly negative number, the direction changes.** For example, we start from ~2<3~. When we multiply by ~5~, we get ~10<15~. When we multiply by ~-5~, we get ~-10> -15~. The pupil multiplies by ~x~ without changing the direction: the pupil assumes that ~x>0~, without saying it.

2.
   a. We look at the two cases one after the other.

      **Case ~x>0~.** We multiply by ~x~, which is strictly positive: the direction does not change. We get $1\leqslant x$. In this case, the solutions are the numbers in $[1\,;+\infty[$.

      **Case ~x<0~.** We multiply by ~x~, which is strictly negative: the direction changes. We get $1\geqslant x$. This is true for all negative numbers. In this case, all the numbers in $]-\infty\,;0[$ are solutions.

      We put the two cases together. **The solution set is $]-\infty\,;0[\,\cup\,[1\,;+\infty[$.** The pupil forgot all the strictly negative numbers.

   b. We write both terms over the same denominator ~x~, which is not zero:

      $$\begin{align*} \dfrac{1}{x}-1 &= \dfrac{1}{x}-\dfrac{x}{x} \\ &= \dfrac{1-x}{x} \end{align*}$$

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

3.
   a. We do not multiply by ~x-3~, because its sign depends on ~x~. We compare with zero:

      $$\begin{align*} \dfrac{2x+1}{x-3}-1 &= \dfrac{2x+1}{x-3}-\dfrac{x-3}{x-3} \\ &= \dfrac{2x+1-(x-3)}{x-3} \\ &= \dfrac{2x+1-x+3}{x-3} \\ &= \dfrac{x+4}{x-3} \end{align*}$$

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

   b. We do not divide by ~x~, because its sign depends on ~x~. The inequality is equivalent to ~x^2-3x>0~, that is to ~x(x-3)>0~. The factor ~x~ is positive after ~0~, and the factor ~x-3~ is positive after ~3~.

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

4.
   a. For ~x~ non-zero, we have ~x^2>0~, whether ~x~ is positive or negative. **So we multiply by a strictly positive number: the direction does not change.** For ~x~ non-zero, each line is equivalent to the one before:

      $$\begin{align*} \dfrac{1}{x} &\leqslant 1 \\ \dfrac{1}{x}\times x^2 &\leqslant x^2 \\ x &\leqslant x^2 \\ 0 &\leqslant x^2-x \\ 0 &\leqslant x(x-1) \end{align*}$$

      We draw up the sign table of the product. The factor ~x~ is positive after ~0~, and the factor ~x-1~ is positive after ~1~.

      ```variation
      variable: x
      domain: -inf, 0, 1, +inf

      sign: x
        -inf,0: -
        0: z
        0,1: +
        1,+inf: +

      sign: x-1
        -inf,0: -
        0,1: -
        1: z
        1,+inf: +

      sign: x(x-1)
        -inf,0: +
        0: z
        0,1: -
        1: z
        1,+inf: +
      ```

      We keep the "plus" columns and the number ~1~, where the product is zero. The product is also zero at ~0~, but ~0~ has been excluded from the start, because it has no reciprocal. **We find $]-\infty\,;0[\,\cup\,[1\,;+\infty[$ again.**

   b. We first look at the sign of ~x^2+1~.

      For every real number ~x~, we have $x^2\geqslant0$, so $x^2+1\geqslant1$. The number ~x^2+1~ is always strictly positive: we can multiply by it, and the direction never changes. Each line is equivalent to the one before:

      $$\begin{align*} \dfrac{4}{x^2+1} &\geqslant 2 \\ 4 &\geqslant 2(x^2+1) \\ 4 &\geqslant 2x^2+2 \\ 2 &\geqslant 2x^2 \\ 1 &\geqslant x^2 \end{align*}$$

      The numbers whose square is at most ~1~ are the numbers between ~-1~ and ~1~. Both endpoints are included, because their square is equal to ~1~. **The solution set is $[-1\,;1]$.**
