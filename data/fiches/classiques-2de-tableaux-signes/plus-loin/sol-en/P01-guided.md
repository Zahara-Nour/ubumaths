The idea is to recognise the beginning of a square: this gives the completed square form, and **that form gives the sign**.

1.
   a. Half of ~4~ is ~2~, and ~(x-2)^2=x^2-4x+4~. We subtract ~4~ from both sides: **~x^2-4x=(x-2)^2-4~**.

   b. We replace ~x^2-4x~:

      $$\begin{align*} x^2-4x-5 &= (x-2)^2-4-5 \\ &= (x-2)^2-9 \end{align*}$$

      Since $9=3^2$, we factorise the difference of two squares:

      $$\begin{align*} (x-2)^2-9 &= (x-2)^2-3^2 \\ &= (x-2-3)(x-2+3) \\ &= (x-5)(x+1) \end{align*}$$

      So **~x^2-4x-5=(x+1)(x-5)~**.

   c. The number ~x+1~ is zero for ~x=-1~, and ~x-5~ is zero for ~x=5~. Their coefficient is ~1~, which is positive: each one is negative before the value that makes it zero, and positive after.

      ```variation
      variable: x
      domain: -inf, -1, 5, +inf

      sign: x+1
        -inf,-1: -
        -1: z
        -1,5: +
        5,+inf: +

      sign: x-5
        -inf,-1: -
        -1,5: -
        5: z
        5,+inf: +

      sign: x^2-4x-5
        -inf,-1: +
        -1: z
        -1,5: -
        5: z
        5,+inf: +
      ```

      The quadratic is strictly negative between ~-1~ and ~5~. The inequality is strict, so the endpoints, where it is zero, are not included: **the solution set is $]-1\,;5[$**.

2.
   a. Half of ~6~ is ~3~, and ~(x-3)^2=x^2-6x+9~. The quadratic is exactly this square: **~x^2-6x+9=(x-3)^2~**.

      A square is zero only when the number being squared is zero. So the quadratic is zero **for ~x=3~ only**. A square is never negative: **this quadratic is never strictly negative**.

      ```variation
      variable: x
      domain: -inf, 3, +inf

      sign: x^2-6x+9
        -inf,3: +
        3: z
        3,+inf: +
      ```

   b. We have ~(x+1)^2=x^2+2x+1~, so ~x^2+2x=(x+1)^2-1~:

      $$\begin{align*} x^2+2x+5 &= (x+1)^2-1+5 \\ &= (x+1)^2+4 \end{align*}$$

      A square is always positive or zero, so $(x+1)^2+4\geqslant4$. **The quadratic ~x^2+2x+5~ is strictly positive for every real number ~x~.** No table is needed: the completed square form is enough.

3.
   a. We have ~2x^2+4x-6=2(x^2+2x-3)~. Since ~x^2+2x=(x+1)^2-1~:

      $$\begin{align*} x^2+2x-3 &= (x+1)^2-1-3 \\ &= (x+1)^2-4 \end{align*}$$

      $$\begin{align*} (x+1)^2-4 &= (x+1)^2-2^2 \\ &= (x+1-2)(x+1+2) \\ &= (x-1)(x+3) \end{align*}$$

      So **~2x^2+4x-6=2(x-1)(x+3)~**.

   b. The number ~x+3~ is zero for ~x=-3~, and ~x-1~ is zero for ~x=1~. Each one is negative before, and positive after. The factor ~2~ is positive: it does not change the signs.

      ```variation
      variable: x
      domain: -inf, -3, 1, +inf

      sign: x+3
        -inf,-3: -
        -3: z
        -3,1: +
        1,+inf: +

      sign: x-1
        -inf,-3: -
        -3,1: -
        1: z
        1,+inf: +

      sign: 2x^2+4x-6
        -inf,-3: +
        -3: z
        -3,1: -
        1: z
        1,+inf: +
      ```

      The quadratic is strictly negative **on $]-3\,;1[$**.

   c. We take out ~-1~ as a factor: ~-x^2+6x-8=-(x^2-6x+8)~. We first study the quadratic in brackets. Since ~x^2-6x=(x-3)^2-9~:

      $$\begin{align*} x^2-6x+8 &= (x-3)^2-9+8 \\ &= (x-3)^2-1 \end{align*}$$

      $$\begin{align*} (x-3)^2-1 &= (x-3)^2-1^2 \\ &= (x-3-1)(x-3+1) \\ &= (x-4)(x-2) \end{align*}$$

      So ~-x^2+6x-8=-(x-2)(x-4)~. The number ~x-2~ is zero for ~x=2~, and ~x-4~ is zero for ~x=4~. Each one is negative before, and positive after. The last row is the opposite of the previous one.

      ```variation
      variable: x
      domain: -inf, 2, 4, +inf

      sign: x-2
        -inf,2: -
        2: z
        2,4: +
        4,+inf: +

      sign: x-4
        -inf,2: -
        2,4: -
        4: z
        4,+inf: +

      sign: x^2-6x+8
        -inf,2: +
        2: z
        2,4: -
        4: z
        4,+inf: +

      sign: -x^2+6x-8
        -inf,2: -
        2: z
        2,4: +
        4: z
        4,+inf: -
      ```

      The quadratic ~-x^2+6x-8~ is strictly positive on $]2\,;4[$, zero at ~2~ and at ~4~, and strictly negative elsewhere. **The minus sign reverses everything**: where ~x^2-6x+8~ is positive, ~-x^2+6x-8~ is negative, and vice versa.

4.
   a. We have ~(x-1)^2=x^2-2x+1~, so ~x^2-2x=(x-1)^2-1~:

      $$\begin{align*} x^2-2x-2 &= (x-1)^2-1-2 \\ &= (x-1)^2-3 \end{align*}$$

      The number ~3~ is not the square of an integer, but $3=(\sqrt{3})^2$:

      $$\begin{align*} (x-1)^2-3 &= (x-1)^2-(\sqrt{3})^2 \\ &= (x-1-\sqrt{3})(x-1+\sqrt{3}) \end{align*}$$

      So **$x^2-2x-2=(x-1-\sqrt{3})(x-1+\sqrt{3})$**.

   b. The number $x-1+\sqrt{3}$ is zero for $x=1-\sqrt{3}$, and $x-1-\sqrt{3}$ is zero for $x=1+\sqrt{3}$. Each one is negative before, and positive after. The smaller of the two values is $1-\sqrt{3}$: it comes first.

      ```variation
      variable: x
      domain: -inf, 1-\sqrt{3}, 1+\sqrt{3}, +inf

      sign: x-1+\sqrt{3}
        -inf,1-\sqrt{3}: -
        1-\sqrt{3}: z
        1-\sqrt{3},1+\sqrt{3}: +
        1+\sqrt{3},+inf: +

      sign: x-1-\sqrt{3}
        -inf,1-\sqrt{3}: -
        1-\sqrt{3},1+\sqrt{3}: -
        1+\sqrt{3}: z
        1+\sqrt{3},+inf: +

      sign: x^2-2x-2
        -inf,1-\sqrt{3}: +
        1-\sqrt{3}: z
        1-\sqrt{3},1+\sqrt{3}: -
        1+\sqrt{3}: z
        1+\sqrt{3},+inf: +
      ```

      We want the quadratic to be positive **or zero**, so the endpoints $1-\sqrt{3}$ and $1+\sqrt{3}$ are included. The solution set is:

      $$]-\infty\,;1-\sqrt{3}]\cup[1+\sqrt{3}\,;+\infty[$$

5.
   a. We have ~x^2+6x=(x+3)^2-9~, so **~x^2+6x+c=(x+3)^2+c-9~**.

   b. A square is always positive or zero, so $(x+3)^2+c-9\geqslant c-9$. We consider two cases.

      If $c>9$, then ~c-9>0~: the quadratic is strictly positive for every real number ~x~.

      If $c\leqslant9$, we choose ~x=-3~. The square is zero, and the quadratic equals ~c-9~, which is negative or zero: ~x=-3~ does not work.

      So the quadratic is strictly positive for every real number ~x~ **exactly when $c>9$**.

   c. We expand:

      $$\begin{align*} \left(x+\dfrac{b}{2}\right)^2 &= x^2+2\times x\times\dfrac{b}{2}+\left(\dfrac{b}{2}\right)^2 \\ &= x^2+bx+\dfrac{b^2}{4} \end{align*}$$

      So $x^2+bx=\left(x+\dfrac{b}{2}\right)^2-\dfrac{b^2}{4}$. We add $c$:

      $$x^2+bx+c=\left(x+\dfrac{b}{2}\right)^2+c-\dfrac{b^2}{4}$$

   d. We argue as with ~x^2+6x+c~. The square is always positive or zero, and it is zero for $x=-\dfrac{b}{2}$. So the smallest value of the quadratic is $c-\dfrac{b^2}{4}$.

      If this number is strictly positive, the quadratic is strictly positive for every real number ~x~. Otherwise, the quadratic is not strictly positive for $x=-\dfrac{b}{2}$.

      So the condition we want is $c-\dfrac{b^2}{4}>0$. We multiply by ~4~, which is positive, so the direction does not change. We then multiply by ~-1~, which is negative, so the direction changes. These inequalities are equivalent:

      $$\begin{align*} c-\dfrac{b^2}{4} &> 0 \\ 4c-b^2 &> 0 \\ b^2-4c &< 0 \end{align*}$$

      **The quadratic is strictly positive for every real number ~x~ if and only if ~b^2-4c<0~.**

      We check with ~x^2+2x+5~, which is always strictly positive: $2^2-4\times5=-16$, and this number is indeed negative.

6.
   a. We calculate, then take out ~-5~ as a factor:

      $$\begin{align*} h(t)-16 &= -5t^2+20t+1-16 \\ &= -5t^2+20t-15 \\ &= -5(t^2-4t+3) \end{align*}$$

   b. We have ~(t-2)^2=t^2-4t+4~, so ~t^2-4t=(t-2)^2-4~:

      $$\begin{align*} t^2-4t+3 &= (t-2)^2-4+3 \\ &= (t-2)^2-1 \\ &= (t-2-1)(t-2+1) \\ &= (t-3)(t-1) \end{align*}$$

      So ~h(t)-16=-5(t-1)(t-3)~. The number ~t-1~ is zero for ~t=1~, negative before and positive after. The number ~t-3~ is zero for ~t=3~, negative before and positive after. Finally, we multiply by ~-5~, which is negative: the signs in the last row are reversed.

      ```variation
      variable: t
      domain: 0, 1, 3, 4

      sign: t-1
        0,1: -
        1: z
        1,3: +
        3,4: +

      sign: t-3
        0,1: -
        1,3: -
        3: z
        3,4: +

      sign: t^2-4t+3
        0,1: +
        1: z
        1,3: -
        3: z
        3,4: +

      sign: h(t)-16
        0,1: -
        1: z
        1,3: +
        3: z
        3,4: -
      ```

      The ball is at ~16~ metres or more when $h(t)-16\geqslant0$, that is when ~t~ is in $[1\,;3]$. The endpoints are included, because the height there is exactly ~16~ metres. Since ~3-1=2~, **the ball is at ~16~ metres or more for ~2~ seconds**, from ~1~ s to ~3~ s.

   c. We have ~t^2-4t=(t-2)^2-4~. We take out ~-5~ as a factor in the first two terms:

      $$\begin{align*} h(t) &= -5(t^2-4t)+1 \\ &= -5((t-2)^2-4)+1 \\ &= -5(t-2)^2+20+1 \\ &= -5(t-2)^2+21 \end{align*}$$

      The number ~-5(t-2)^2~ is negative or zero, because it is the product of a negative number and a square. So $h(t)\leqslant21$, with equality only for ~t=2~.

      **The maximum height is ~21~ metres, reached after ~2~ seconds.**
