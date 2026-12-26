The idea: to compare two numbers, we study the sign of their difference. Here, each difference is a quotient whose sign we can find.

1.
   a. For example, $S\left(\dfrac{1}{4}\right)=\dfrac{1}{4}+4=\dfrac{17}{4}$, because the reciprocal of $\dfrac{1}{4}$ is ~4~.

      | $x$ | $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $1$ | $2$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $S(x)$ | $\dfrac{17}{4}$ | $\dfrac{5}{2}$ | $2$ | $\dfrac{5}{2}$ | $\dfrac{17}{4}$ |

   b. **Two numbers that are reciprocals of each other give the same result.** Proof: the reciprocal of $\dfrac{1}{x}$ is ~x~, so:

      $$S\left(\dfrac{1}{x}\right)=\dfrac{1}{x}+x=S(x)$$

   c. $S(-2)=-2-\dfrac{1}{2}=-\dfrac{5}{2}$. This number is smaller than ~2~: **the statement is false**, and ~-2~ is a counterexample. In the table, the numbers are strictly positive and all the results are at least ~2~. **Conjecture: a strictly positive number plus its reciprocal is always at least ~2~.**

2.
   a. We write everything over the denominator ~x~, then we recognise the expansion of a square:

      $$\begin{align*} S(x)-2 &= x+\dfrac{1}{x}-2 \\ &= \dfrac{x^2+1-2x}{x} \\ &= \dfrac{x^2-2x+1}{x} \\ &= \dfrac{(x-1)^2}{x} \end{align*}$$

   b. A square is positive or zero: $(x-1)^2\geqslant0$. Also, ~x>0~. So the quotient is positive or zero: $S(x)-2\geqslant0$. **For every ~x>0~, we have $S(x)\geqslant2$.** The conjecture is proved.
   c. They are equal when the quotient is zero, that is when ~(x-1)^2=0~. This gives ~x=1~ only. **The minimum of $S$ on $]0\,;+\infty[$ is ~2~, reached at ~1~.**

3.
   a. We do the same calculation with ~+2~:

      $$\begin{align*} S(x)+2 &= x+\dfrac{1}{x}+2 \\ &= \dfrac{x^2+2x+1}{x} \\ &= \dfrac{(x+1)^2}{x} \end{align*}$$

   b. We have $(x+1)^2\geqslant0$, but this time ~x<0~. So the quotient is negative or zero: $S(x)+2\leqslant0$. **For every ~x<0~, we have $S(x)\leqslant-2$.** They are equal when ~(x+1)^2=0~, that is **for ~x=-1~ only**.
   c. If ~x>0~, then $S(x)\geqslant2$. If ~x<0~, then $S(x)\leqslant-2$. There is no other case, because ~x~ is not zero. **So $S$ takes no value strictly between ~-2~ and ~2~.** In particular, **no number ~x~ satisfies $S(x)=1$**.

      The curve of $S$ confirms this result: it never goes between the lines with equations ~y=-2~ and ~y=2~.

      ```courbe
      x: -5 ; 5
      y: -6 ; 6
      grille: 1 ; 1
      S(x) = x+1/x   bleu
      g(x) = 2   rouge pointillé
      h(x) = -2   rouge pointillé
      points: A(1 ; 2), B(-1 ; -2)
      taille: moyenne
      description: The curve of S, in blue, is made of two pieces. For positive x, it is above the line y = 2 and touches it at the point A(1 ; 2). For negative x, it is below the line y = -2 and touches it at the point B(-1 ; -2).
      ```

4.
   a. We expand:

      $$\begin{align*} (2x-1)(x-2) &= 2x^2-4x-x+2 \\ &= 2x^2-5x+2 \end{align*}$$

   b. We write everything over the denominator ~2x~, which is not zero. We then use question a):

      $$\begin{align*} S(x)-\dfrac{5}{2} &= x+\dfrac{1}{x}-\dfrac{5}{2} \\ &= \dfrac{2x^2}{2x}+\dfrac{2}{2x}-\dfrac{5x}{2x} \\ &= \dfrac{2x^2-5x+2}{2x} \\ &= \dfrac{(2x-1)(x-2)}{2x} \end{align*}$$

   c. We compare with zero.

      $S(x)\leqslant\dfrac{5}{2}$ is equivalent to $\dfrac{(2x-1)(x-2)}{2x}\leqslant0$. We find the sign of each factor. ~2x-1>0~ is equivalent to $x>\dfrac{1}{2}$, ~x-2>0~ is equivalent to ~x>2~, and ~2x>0~ is equivalent to ~x>0~. The number ~0~ is the forbidden value.

      ```variation
      variable: x
      domain: -inf, 0, 1/2, 2, +inf

      sign: 2x-1
        -inf,0: -
        0,1/2: -
        1/2: z
        1/2,2: +
        2,+inf: +

      sign: x-2
        -inf,0: -
        0,1/2: -
        1/2,2: -
        2: z
        2,+inf: +

      sign: 2x
        -inf,0: -
        0: z
        0,1/2: +
        1/2,2: +
        2,+inf: +

      sign: \dfrac{(2x-1)(x-2)}{2x}
        -inf,0: -
        0: ||
        0,1/2: +
        1/2: z
        1/2,2: -
        2: z
        2,+inf: +
      ```

      We keep the "minus" columns and the zeros. The numbers $\dfrac{1}{2}$ and ~2~ are included, because the quotient is zero there. The number ~0~ is excluded, because it is the forbidden value. **The solution set is $]-\infty\,;0[\,\cup\left[\dfrac{1}{2}\,;2\right]$.**

   d. **The strictly positive numbers that work are those in the interval $\left[\dfrac{1}{2}\,;2\right]$.** In the table of question 1) a), the endpoints $\dfrac{1}{2}$ and ~2~ give exactly $\dfrac{5}{2}$. These two numbers are reciprocals of each other. The numbers $\dfrac{1}{4}$ and ~4~, outside the interval, give a larger result.

5.
   a. The area is the product of the two sides. **So the other side is $\dfrac{9}{x}$ m long.** The perimeter is twice the sum of the two sides, that is $2\left(x+\dfrac{9}{x}\right)$ metres.
   b. We write everything over the denominator ~x~:

      $$\begin{align*} x+\dfrac{9}{x}-6 &= \dfrac{x^2+9-6x}{x} \\ &= \dfrac{x^2-6x+9}{x} \\ &= \dfrac{(x-3)^2}{x} \end{align*}$$

      Now $(x-3)^2\geqslant0$ and ~x>0~, so this quotient is positive or zero. We deduce that $x+\dfrac{9}{x}\geqslant6$. We multiply by ~2~, which is positive: the perimeter is at least ~12~ m. They are equal only when ~x-3=0~, that is ~x=3~. The other side is then ~9/3=3~ m long. **The smallest perimeter is ~12~ m, and the pen is then a square of side ~3~ m.**

   c. We turn the sentence into an inequality.

      The perimeter must be at most ~20~ m. We divide by ~2~, which is positive, then we compare with zero. Each line is equivalent to the one before:

      $$\begin{align*} 2\left(x+\dfrac{9}{x}\right) &\leqslant 20 \\ x+\dfrac{9}{x} &\leqslant 10 \\ x+\dfrac{9}{x}-10 &\leqslant 0 \\ \dfrac{x^2-10x+9}{x} &\leqslant 0 \end{align*}$$

   d. We expand:

      $$\begin{align*} (x-1)(x-9) &= x^2-9x-x+9 \\ &= x^2-10x+9 \end{align*}$$

      So we look for the numbers ~x>0~ such that $\dfrac{(x-1)(x-9)}{x}\leqslant0$. Since ~x>0~, this quotient has the same sign as ~(x-1)(x-9)~. We draw up the sign table of this product for ~x>0~. The factor ~x-1~ is positive after ~1~, and the factor ~x-9~ is positive after ~9~.

      ```variation
      variable: x
      domain: 0, 1, 9, +inf

      sign: x-1
        0,1: -
        1: z
        1,9: +
        9,+inf: +

      sign: x-9
        0,1: -
        1,9: -
        9: z
        9,+inf: +

      sign: (x-1)(x-9)
        0,1: +
        1: z
        1,9: -
        9: z
        9,+inf: +
      ```

      The numbers ~1~ and ~9~ are included, because the product is zero there. **The possible lengths are the numbers in the interval $[1\,;9]$: the side is between ~1~ m and ~9~ m long.** Check: for ~x=1~, the other side is ~9~ m long, and ~2*(1+9)=20~.

6.
   a. First weighing: the ~1~ kg weight is on the side of arm ~a~, and the flour is on the side of arm ~b~. Let ~m~ be the mass of flour, in kg. Since the scales balance, $1\times a=m\times b$. As ~b~ is not zero, $m=\dfrac{a}{b}$. **The customer gets $\dfrac{a}{b}$ kg.** In the second weighing, ~a~ and ~b~ swap roles: **the customer gets $\dfrac{b}{a}$ kg**.
   b. We work out ~25/20=1.25~ and ~20/25=0.8~. The total is ~1.25+0.8=2.05~. **The customer gets ~2.05~ kg**, that is ~50~ g more than expected.
   c. The number $\dfrac{b}{a}$ is the reciprocal of $\dfrac{a}{b}$. So the total mass, in kg, is:

      $$\dfrac{a}{b}+\dfrac{b}{a}=S\left(\dfrac{a}{b}\right)$$

      The lengths are strictly positive, so $\dfrac{a}{b}>0$. By question 2), this total is at least ~2~. **The customer never gets less than ~2~ kg.** The customer gets exactly ~2~ kg when $\dfrac{a}{b}=1$, that is **only when ~a=b~**. If the arms are unequal, it is the merchant who loses.
