The curve of the square function seems to rest on each of its tangents. We look for the functions that have this property, and for a way to recognise it by calculation.

**Convex functions, concave functions.** Let ~f~ be a differentiable function on an interval $I$.

- ~f~ is **convex** on $I$ if its curve is above all its tangents: for all numbers ~a~ and ~x~ in $I$, $f(x)\geqslant f(a)+f'(a)(x-a)$.
- ~f~ is **concave** on $I$ if its curve is below all its tangents: for all numbers ~a~ and ~x~ in $I$, $f(x)\leqslant f(a)+f'(a)(x-a)$.

"Above" and "below" allow equality: the curve touches the tangent at the point of contact. In the final year, these words are defined using the chords of the curve; we assume that, for a differentiable function, the two definitions mean the same thing.

The first figure shows the curve of a convex function, the second that of a concave function. Three tangents are drawn on each, as dashed lines.

```courbe
x: 0 ; 5
y: 0 ; 5
grille: 1 ; 1
f(x) = 0.5*(x-2.5)^2+1   bleu
tangente: f ; 0.8
tangente: f ; 2.5
tangente: f ; 3.9
taille: petite
description: The curve of a convex function and three of its tangents, dashed. The curve is above each of the tangents.
```

```courbe
x: 0 ; 5
y: 0 ; 5
grille: 1 ; 1
f(x) = 4-0.5*(x-2.5)^2   orange
tangente: f ; 1.1
tangente: f ; 2.5
tangente: f ; 4.2
taille: petite
description: The curve of a concave function and three of its tangents, dashed. The curve is below each of the tangents.
```

**Second derivative.** When the function ~f'~ is itself differentiable, its derivative is written ~f''~ and is called the **second derivative** of ~f~. For example, if ~f(x)=x^3~, then ~f'(x)=3x^2~ and ~f''(x)=6x~.

1. A first example: the square function, ~f(x)=x^2~.
   a. Let ~a~ be a real number. Prove that the tangent to the curve at the point with ~x~-coordinate ~a~ has equation ~y=2ax-a^2~.
   b. Factorise ~x^2-(2ax-a^2)~. Deduce that the square function is convex on $\mathbb{R}$. Work out ~f''(x)~: what is its sign?
2. The general case. Let ~f~ be a function whose second derivative is **positive or zero** on an interval $I$, and let ~a~ be a number in $I$. For every ~x~ in $I$, let ~g(x)~ be the gap between the curve and the tangent at the point with ~x~-coordinate ~a~:

   $$g(x)=f(x)-f(a)-f'(a)(x-a)$$

   a. Work out ~g(a)~. Prove that ~g'(x)=f'(x)-f'(a)~ (~a~, ~f(a)~ and ~f'(a)~ are constants).
   b. Is ~f'~ increasing or decreasing on $I$? Deduce the sign of ~g'(x)~ for ~x<=a~, then for ~x>=a~.
   c. Draw up the variation table of ~g~. Deduce that ~f~ is convex on $I$.
   d. Now suppose that ~f''~ is **negative or zero** on $I$. By applying the result above to the function ~-f~, prove that ~f~ is concave on $I$.
3. Applications.
   a. Prove that the reciprocal function is convex on $]0\,;+\infty[$.
   b. Prove that the function ~f(x)=x^4~ is convex on $\mathbb{R}$. Find its tangent at the point with ~x~-coordinate ~1~, then deduce that ~x^4>=4x-3~ for every real number ~x~.
   c. Let $f(x)=\sqrt{x}$ on $]0\,;+\infty[$. By differentiating $\dfrac{1}{2\sqrt{x}}$ as the reciprocal of the function $2\sqrt{x}$, prove that $f''(x)=-\dfrac{1}{4x\sqrt{x}}$. Is the square root function convex or concave?
   d. Using the tangent at the point with ~x~-coordinate ~1~, prove that $\sqrt{x}\leqslant\dfrac{x+1}{2}$ for every ~x>0~.
   e. Let ~a~ and ~b~ be two strictly positive numbers. By replacing ~x~ with $\dfrac{a}{b}$, prove that $\sqrt{ab}\leqslant\dfrac{a+b}{2}$.
4. When the curve crosses its tangent. A point where the curve of a function **crosses** its tangent, meaning that it goes from one side of this line to the other, is called a **point of inflection**. Let ~f(x)=x^3-6x^2+9x~ for every real number ~x~.
   a. Work out ~f'(x)~, then ~f''(x)~. Study the sign of ~f''(x)~. On which interval is the function ~f~ concave? On which interval is it convex?
   b. Find the equation, in the form ~y=mx+c~, of the tangent $T$ to the curve at the point with ~x~-coordinate ~2~.
   c. Expand ~(x-2)^3~, then prove that ~f(x)-(-3x+8)=(x-2)^3~. Deduce the position of the curve relative to $T$, and conclude.
