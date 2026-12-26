The graph of a convex function lies below its chords: this is a property of **two** points on the graph. What does it become with three points, ten points, ~n~ points? The inequality we obtain is named after the Danish mathematician Johan Jensen.

**Definition.** Consider numbers $x_1, x_2, \ldots, x_n$ and **weights** $p_1, p_2, \ldots, p_n$, positive or zero, whose sum is equal to ~1~. The **weighted mean** of the numbers ~x_i~ with weights ~p_i~ is:

$$m=p_1x_1+p_2x_2+\ldots+p_nx_n$$

For example, a student has marks of ~8~ (counted ~1~ time) and ~16~ (counted ~3~ times). The weights are $\dfrac{1}{4}$ and $\dfrac{3}{4}$, and the student's mean mark is $\dfrac{1}{4}\times8+\dfrac{3}{4}\times16=14$. If all the weights are equal to $\dfrac{1}{n}$, we get the usual mean.

1. **Two points.** Let ~f~ be a convex function on an interval ~I~. Let ~a~ and ~b~ be two numbers in ~I~, with ~a<b~, and let ~t~ be a number in the interval $[0\,;1]$. Let ~m=(1-t)a+tb~. Let ~A~ and ~B~ be the points on the graph of ~f~ with ~x~-coordinates ~a~ and ~b~.
   a. Explain why ~m~ is a weighted mean of ~a~ and ~b~. Express ~m-a~ and ~b-m~ in terms of ~t~, ~a~ and ~b~, then deduce that $a\leqslant m\leqslant b$.
   b. Prove that the point of the chord $[AB]$ with ~x~-coordinate ~m~ has ~y~-coordinate ~(1-t)f(a)+tf(b)~.
   c. Deduce that:

      $$f\left((1-t)a+tb\right)\leqslant(1-t)f(a)+tf(b)$$

2. **Three points.** On the parabola with equation ~y=x^2~, we mark the points $A(-1\,;1)$, $B(1\,;1)$ and $C(2\,;4)$. We give them the weights $\dfrac{1}{4}$, $\dfrac{1}{4}$ and $\dfrac{1}{2}$.
   a. Work out the weighted mean of the three ~x~-coordinates, then that of the three ~y~-coordinates.
   b. Let ~G~ be the point whose coordinates are these two means. Draw the parabola, the triangle ~ABC~ and the point ~G~. Is the point ~G~ above or below the parabola?
3. **The general case.** Let ~f~ be a twice differentiable function on an open interval ~I~, such that $f''(x)\geqslant0$ for every ~x~ in ~I~. Let $x_1, x_2, \ldots, x_n$ be numbers in ~I~, and let ~m~ be their weighted mean with weights $p_1, p_2, \ldots, p_n$.
   a. Let ~c~ be the smallest of the numbers ~x_i~ and ~d~ the largest. Prove that $c\leqslant m\leqslant d$. Why does ~m~ belong to ~I~?
   b. Write an equation of the tangent line to the graph of ~f~ at the point with ~x~-coordinate ~m~. Deduce that, for each number ~x_i~:

      $$f(x_i)\geqslant f(m)+f'(m)(x_i-m)$$

   c. Multiply each of these ~n~ inequalities by its weight ~p_i~, then add them all together. What happens to the part containing ~f'(m)~? Conclude that:

      $$f(m)\leqslant p_1f(x_1)+\ldots+p_nf(x_n)$$

   d. What does this inequality become if $f''(x)\leqslant0$ for every ~x~ in ~I~? You may consider the function ~-f~.

   The inequality in question 3) c) is **Jensen's inequality**: for a convex function, the image of the mean is less than or equal to the mean of the images.
4. **With a random variable.** Let ~X~ be a random variable that takes the values $x_1, x_2, \ldots, x_n$ with probabilities $p_1, p_2, \ldots, p_n$. These probabilities are positive or zero and their sum is ~1~: they are weights, and the weighted mean ~m~ is the expected value ~E(X)~.

   Let ~f(X)~ be the random variable that is equal to ~f(x_i)~ when ~X~ is equal to ~x_i~. Its expected value is worked out with the same probabilities:

   $$E(f(X))=p_1f(x_1)+\ldots+p_nf(x_n)$$

   For example, if ~X~ takes the values ~-1~, ~1~ and ~3~ with probabilities $\dfrac{1}{4}$, $\dfrac{1}{4}$ and $\dfrac{1}{2}$, then:

   $$E(X^2)=\dfrac{1}{4}\times1+\dfrac{1}{4}\times1+\dfrac{1}{2}\times9=5$$

   The values ~-1~ and ~1~ have the same square: ~X^2~ is equal to ~1~ with probability $\dfrac{1}{4}+\dfrac{1}{4}=\dfrac{1}{2}$, and the result is the same.
   a. Write Jensen's inequality using ~E(X)~ and ~E(f(X))~.
   b. What does it give for the square function?
   c. Reminder: the variance of ~X~ is $V(X)=p_1(x_1-m)^2+\ldots+p_n(x_n-m)^2$. By expanding each square, prove that ~V(X)=E(X^2)-(E(X))^2~. How is this linked to question 4) b)?
5. **Speeds.**
   a. A train travels three stages of ~60~ km, at speeds of ~60~, ~90~ and ~180~ km/h. Work out the total time, then the average speed over the whole journey. Compare it with the mean of the three speeds.
   b. We now travel ~n~ stages of the same length ~D~, at strictly positive speeds $v_1, v_2, \ldots, v_n$. Let ~w~ be the average speed over the whole journey. Prove that:

      $$\dfrac{1}{w}=\dfrac{1}{n}\left(\dfrac{1}{v_1}+\dfrac{1}{v_2}+\ldots+\dfrac{1}{v_n}\right)$$

   c. Apply Jensen's inequality to the reciprocal function on $]0\,;+\infty[$ to prove that ~w~ is always less than or equal to the mean of the speeds.
6. **A piece of string.** A piece of string of length ~L~ is cut into ~n~ pieces, of lengths $\ell_1, \ell_2, \ldots, \ell_n$. Each piece is used to form the outline of a square. Let ~S~ be the sum of the areas of the ~n~ squares.
   a. Express ~S~ in terms of the lengths $\ell_i$, then prove that $S\geqslant\dfrac{L^2}{16n}$.
   b. Let $q=\dfrac{L}{n}$. Expand $(\ell_i-q)^2$, add up the ~n~ equalities obtained and deduce that:

      $$S=\dfrac{L^2}{16n}+\dfrac{(\ell_1-q)^2+\ldots+(\ell_n-q)^2}{16}$$

      How should the string be cut to make the total area as small as possible?
7. **Square roots.** Prove that, for all strictly positive numbers $x_1, x_2, \ldots, x_n$, the mean of their square roots is less than or equal to the square root of their mean. Check this with the two numbers ~1~ and ~49~.
