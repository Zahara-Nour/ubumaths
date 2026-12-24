Being above a tangent is a question of sign: we study the difference between the function and its tangent. The second derivative gives this sign for all the tangents at once.

1.
   a. We have ~f'(x)=2x~, so the tangent has equation ~y=f(a)+f'(a)(x-a)~, that is:

      $$y=a^2+2a(x-a)=2ax-a^2$$

   b. We recognise a perfect square:

      $$x^2-(2ax-a^2)=x^2-2ax+a^2=(x-a)^2$$

      A square is positive or zero, so ~x^2>=2ax-a^2~ for all real numbers ~a~ and ~x~. The curve is above all its tangents: **the square function is convex on $\mathbb{R}$**. Moreover ~f''(x)=2~, which is strictly positive.

2.
   a. ~g(a)=f(a)-f(a)-f'(a)*0=0~. We differentiate ~g~ term by term: the derivative of the constant ~f(a)~ is ~0~, and the derivative of the linear function ~f'(a)(x-a)~ is its gradient ~f'(a)~. So ~g'(x)=f'(x)-f'(a)~.

   b. The derivative of ~f'~ is ~f''~, which is positive or zero: **~f'~ is increasing on $I$**.
      - If ~x<=a~, then ~f'(x)<=f'(a)~, so ~g'(x)<=0~.
      - If ~x>=a~, then ~f'(x)>=f'(a)~, so ~g'(x)>=0~.

   c. Let ~p~ and ~q~ be the endpoints of the interval $I$. We have ~g(a)=0~, so:

      ```variation
      variable: x
      domain: p, a, q

      sign: g'(x)
        p,a: -
        a: z
        a,q: +

      variation: g(x)
        p: , top
        a: 0, bottom
        q: , top
      ```

      The minimum of ~g~ on $I$ is ~0~, so ~g(x)>=0~ for every ~x~ in $I$, that is, $f(x)\geqslant f(a)+f'(a)(x-a)$. The number ~a~ can be any number in $I$: the curve is above all its tangents, so **~f~ is convex on $I$**.

   d. The second derivative of ~-f~ is ~-f''~, which is positive or zero. By question 2) c), ~-f~ is convex: for all ~a~ and ~x~ in $I$, $-f(x)\geqslant-f(a)-f'(a)(x-a)$. We multiply both sides by ~-1~, which reverses the inequality:

      $$f(x)\leqslant f(a)+f'(a)(x-a)$$

      The curve of ~f~ is below all its tangents: **~f~ is concave on $I$**.

3.
   a. For ~x>0~, $f(x)=\dfrac{1}{x}=x^{-1}$. We use the derivative of $x^n$ with ~n=-1~, then ~n=-2~:

      $$\begin{align*} f'(x) &= -x^{-2}=-\dfrac{1}{x^2} \\ f''(x) &= 2x^{-3}=\dfrac{2}{x^3} \end{align*}$$

      Since ~x>0~, we have ~f''(x)>0~: **the reciprocal function is convex on $]0\,;+\infty[$**.

   b. ~f'(x)=4x^3~ and ~f''(x)=12x^2~, which is positive or zero: ~f~ is convex on $\mathbb{R}$. Since ~f(1)=1~ and ~f'(1)=4~, the tangent at the point with ~x~-coordinate ~1~ has equation ~y=1+4(x-1)~, or ~y=4x-3~. The curve is above this tangent, so **~x^4>=4x-3~ for every real number ~x~**.

   c. We have $f'(x)=\dfrac{1}{2\sqrt{x}}=\dfrac{1}{v(x)}$ with $v(x)=2\sqrt{x}$. Then $v'(x)=\dfrac{1}{\sqrt{x}}$ and $(v(x))^2=4x$. So:

      $$\begin{align*} f''(x) &= -\dfrac{v'(x)}{(v(x))^2} \\ &= -\dfrac{1}{\sqrt{x}}\times\dfrac{1}{4x} \\ &= -\dfrac{1}{4x\sqrt{x}} \end{align*}$$

      For ~x>0~, this number is strictly negative: **the square root function is concave on $]0\,;+\infty[$**.

   d. Since ~f(1)=1~ and $f'(1)=\dfrac{1}{2}$, the tangent at the point with ~x~-coordinate ~1~ has equation $y=1+\dfrac{1}{2}(x-1)$, or $y=\dfrac{x+1}{2}$. The curve is below this tangent, so $\sqrt{x}\leqslant\dfrac{x+1}{2}$ for every ~x>0~.

   e. The number $\dfrac{a}{b}$ is strictly positive, so we can use it in place of ~x~.

      $$\sqrt{\dfrac{a}{b}}\leqslant\dfrac{1}{2}\left(\dfrac{a}{b}+1\right)$$

      We multiply both sides by ~b~, which is strictly positive. On the left, $b\sqrt{\dfrac{a}{b}}=\sqrt{b^2\times\dfrac{a}{b}}=\sqrt{ab}$. On the right, we get $\dfrac{a+b}{2}$. So:

      $$\sqrt{ab}\leqslant\dfrac{a+b}{2}$$

4.
   a. ~f'(x)=3x^2-12x+9~ and ~f''(x)=6x-12=6(x-2)~.

      ```variation
      variable: x
      domain: -inf, 2, +inf

      sign: f''(x)
        -inf,2: -
        2: z
        2,+inf: +
      ```

      By question 2), ~f~ is **concave on $]-\infty\,;2]$** and **convex on $[2\,;+\infty[$**.

   b. ~f(2)=8-24+18=2~ and ~f'(2)=12-24+9=-3~. The tangent $T$ has equation ~y=2-3(x-2)~, or **~y=-3x+8~**.

   c. We expand:

      $$\begin{align*} (x-2)^3 &= (x-2)(x^2-4x+4) \\ &= x^3-6x^2+12x-8 \end{align*}$$

      On the other hand, ~f(x)-(-3x+8)=x^3-6x^2+12x-8~. The two expressions are equal, so ~f(x)-(-3x+8)=(x-2)^3~. A cube has the same sign as the original number.

      If ~x<2~, then ~(x-2)^3<0~: the curve is **below** $T$. If ~x>2~, then ~(x-2)^3>0~: the curve is **above** $T$.

      The curve crosses its tangent at the point $A(2\,;2)$: **$A$ is a point of inflection**. It is also the point where ~f''~ is zero and changes sign.

      ```courbe
      x: -1 ; 5
      y: -2 ; 6
      grille: 1 ; 1
      f(x) = x^3-6*x^2+9*x   bleu
      tangente: f ; 2
      points: A(2 ; 2)
      taille: moyenne
      description: The curve of f and its tangent T at the point A(2 ; 2). The curve is below T before A and above T after A.
      ```
