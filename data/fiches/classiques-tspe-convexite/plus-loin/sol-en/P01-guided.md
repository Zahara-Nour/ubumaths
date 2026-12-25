The graph of a convex function lies above each of its tangent lines. A single tangent line, chosen well, is enough to compare the image of a mean with the mean of the images.

1.
   a. The weights ~1-t~ and ~t~ are positive or zero, since $0\leqslant t\leqslant1$, and their sum is ~1~: ~m~ is indeed a weighted mean of ~a~ and ~b~. Moreover:

      $$\begin{align*} m-a &= t(b-a) \\ b-m &= (1-t)(b-a) \end{align*}$$

      Since ~b-a>0~, these two numbers are positive or zero, so **$a\leqslant m\leqslant b$**.

   b. The line ~(AB)~ passes through $A(a\,;f(a))$ and has gradient $\dfrac{f(b)-f(a)}{b-a}$. So its point with ~x~-coordinate ~m~ has ~y~-coordinate:

      $$\begin{align*} & f(a)+\dfrac{f(b)-f(a)}{b-a}\times(m-a) \\ &= f(a)+\dfrac{f(b)-f(a)}{b-a}\times t(b-a) \\ &= f(a)+t(f(b)-f(a)) \\ &= (1-t)f(a)+tf(b) \end{align*}$$

      Since $a\leqslant m\leqslant b$, this point is on the chord $[AB]$.

   c. The function ~f~ is convex on ~I~: between ~A~ and ~B~, its graph lies below the chord $[AB]$. At the ~x~-coordinate ~m~, the ~y~-coordinate ~f(m)~ of the point on the graph is therefore less than or equal to that of the point on the chord:

      $$f\left((1-t)a+tb\right)\leqslant(1-t)f(a)+tf(b)$$

2.
   a. Weighted mean of the ~x~-coordinates:

      $$\dfrac{1}{4}\times(-1)+\dfrac{1}{4}\times1+\dfrac{1}{2}\times2=1$$

      Weighted mean of the ~y~-coordinates:

      $$\dfrac{1}{4}\times1+\dfrac{1}{4}\times1+\dfrac{1}{2}\times4=\dfrac{5}{2}$$

   b. The point ~G~ has coordinates $\left(1\,;\dfrac{5}{2}\right)$. The point on the parabola with ~x~-coordinate ~1~ has ~y~-coordinate ~1~: it is the point ~B~. Since $\dfrac{5}{2}>1$, **the point ~G~ is above the parabola**. On the diagram, it is inside the triangle ~ABC~.

      ```figure
      fenetre: -2.6 ; 3 ; -0.7 ; 5.2
      axes: oui
      taille: moyenne
      description: Parabola with equation y = x², triangle ABC whose vertices are on the parabola, and point G(1 ; 2.5) inside the triangle, above the point B.
      ---
      pour i de 0 a 44:
          P[i] = point(-2.2 + i/10, (-2.2 + i/10)^2, visible=faux)
      pour i de 0 a 43:
          segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
      A = point(-1, 1, etiquette="gauche")
      B = point(1, 1, etiquette="bas-droite")
      C = point(2, 4, etiquette="droite")
      polygone(A, B, C, couleur="orange", remplissage="orange", opacite_fond=0.25)
      G = point(1, 2.5, etiquette="bas", couleur="rouge")
      ```

3.
   a. For each ~i~, we have $c\leqslant x_i\leqslant d$. We multiply by the weight $p_i\geqslant0$:

      $$p_ic\leqslant p_ix_i\leqslant p_id$$

      We add up these ~n~ double inequalities. The sum of the weights is ~1~, so the sum of the $p_ic$ is ~c~ and that of the $p_id$ is ~d~. We obtain **$c\leqslant m\leqslant d$**.

      The numbers ~c~ and ~d~ are in the interval ~I~, which contains every number between two of its elements: **~m~ belongs to ~I~**.

   b. The tangent line at the point with ~x~-coordinate ~m~ has equation:

      $$y=f(m)+f'(m)(x-m)$$

      The function ~f~ is twice differentiable and $f''(x)\geqslant0$ on ~I~, so ~f~ is convex and its graph lies above all its tangent lines. At the ~x~-coordinate ~x_i~, this gives:

      $$f(x_i)\geqslant f(m)+f'(m)(x_i-m)$$

   c. Since $p_i\geqslant0$, multiplying by ~p_i~ keeps the direction of the inequality:

      $$p_if(x_i)\geqslant p_if(m)+f'(m)(p_ix_i-p_im)$$

      We add up the ~n~ inequalities. On the right:

      - the sum of the $p_if(m)$ is ~f(m)~, because the sum of the weights is ~1~;
      - the sum of the $p_ix_i$ is ~m~, and that of the $p_im$ is also ~m~. So the part containing ~f'(m)~ is equal to $f'(m)\times(m-m)=0$: **it disappears**.

      This leaves:

      $$f(m)\leqslant p_1f(x_1)+\ldots+p_nf(x_n)$$

   d. The function ~-f~ has second derivative ~-f''~, which is positive or zero. We apply question 3) c) to it:

      $$-f(m)\leqslant-p_1f(x_1)-\ldots-p_nf(x_n)$$

      Multiplying by ~-1~, **the inequality is reversed**: for a concave function,

      $$f(m)\geqslant p_1f(x_1)+\ldots+p_nf(x_n)$$

4.
   a. The weighted mean ~m~ is ~E(X)~ and the weighted mean of the images is ~E(f(X))~. For a convex function ~f~:

      $$f(E(X))\leqslant E(f(X))$$

   b. The square function is twice differentiable on $\mathbb{R}$, with second derivative ~2~, which is positive. It is convex, so:

      $$(E(X))^2\leqslant E(X^2)$$

   c. For each ~i~:

      $$p_i(x_i-m)^2=p_ix_i^2-2m\times p_ix_i+m^2\times p_i$$

      We add up these ~n~ equalities. The sum of the $p_ix_i^2$ is ~E(X^2)~, that of the $p_ix_i$ is ~m~ and that of the ~p_i~ is ~1~. So:

      $$\begin{align*} V(X) &= E(X^2)-2m\times m+m^2 \\ &= E(X^2)-m^2 \\ &= E(X^2)-(E(X))^2 \end{align*}$$

      **The gap between the two sides of the inequality in question 4) b) is the variance.** We see again that the variance is positive or zero.

5.
   a. The three stages take ~1~ h, $\dfrac{60}{90}=\dfrac{2}{3}$ h and $\dfrac{60}{180}=\dfrac{1}{3}$ h. **The total time is ~2~ h.** The train has travelled ~180~ km, so **its average speed is ~90~ km/h**.

      The mean of the three speeds is $\dfrac{60+90+180}{3}=110$ km/h. The average speed is smaller: the train spends more time travelling slowly.

   b. Stage number ~i~ takes a time $\dfrac{D}{v_i}$. The total time is the sum of the times of the stages. It is also the total distance ~nD~ divided by ~w~:

      $$\dfrac{nD}{w}=\dfrac{D}{v_1}+\ldots+\dfrac{D}{v_n}$$

      We divide both sides by ~nD~, which is not zero:

      $$\dfrac{1}{w}=\dfrac{1}{n}\left(\dfrac{1}{v_1}+\ldots+\dfrac{1}{v_n}\right)$$

   c. On $]0\,;+\infty[$, the reciprocal function has derivative $-\dfrac{1}{x^2}$ and second derivative $\dfrac{2}{x^3}$, which is positive: it is convex. Let ~m~ be the mean of the speeds. Jensen's inequality, with all weights equal to $\dfrac{1}{n}$, gives:

      $$\begin{align*} \dfrac{1}{m} &\leqslant \dfrac{1}{n}\left(\dfrac{1}{v_1}+\ldots+\dfrac{1}{v_n}\right) \\ \dfrac{1}{m} &\leqslant \dfrac{1}{w} \end{align*}$$

      The numbers ~m~ and ~w~ are strictly positive and the reciprocal function is strictly decreasing on $]0\,;+\infty[$, so **$w\leqslant m$**: the average speed is less than or equal to the mean of the speeds.

6.
   a. A piece of length $\ell_i$ forms a square of side $\dfrac{\ell_i}{4}$ and area $\dfrac{\ell_i^2}{16}$. So:

      $$S=\dfrac{\ell_1^2+\ell_2^2+\ldots+\ell_n^2}{16}$$

      The sum of the lengths is ~L~, so their mean is $\dfrac{L}{n}$. Jensen's inequality for the square function, with all weights equal to $\dfrac{1}{n}$, gives:

      $$\left(\dfrac{L}{n}\right)^2\leqslant\dfrac{\ell_1^2+\ldots+\ell_n^2}{n}$$

      We multiply by ~n~, then divide by ~16~:

      $$\dfrac{L^2}{16n}\leqslant S$$

   b. For each ~i~:

      $$(\ell_i-q)^2=\ell_i^2-2q\ell_i+q^2$$

      We add up these ~n~ equalities. The sum of the $\ell_i^2$ is ~16S~ and that of the $\ell_i$ is ~L=nq~. So:

      $$\begin{align*} & (\ell_1-q)^2+\ldots+(\ell_n-q)^2 \\ &= 16S-2q\times nq+nq^2 \\ &= 16S-nq^2 \\ &= 16S-\dfrac{L^2}{n} \end{align*}$$

      We add $\dfrac{L^2}{n}$ and divide by ~16~:

      $$S=\dfrac{L^2}{16n}+\dfrac{(\ell_1-q)^2+\ldots+(\ell_n-q)^2}{16}$$

      A sum of squares is positive or zero, and it is zero only if each square is zero. **So the total area is as small as possible, equal to $\dfrac{L^2}{16n}$, when all the pieces have the same length ~q~, and only in this case.**

7. On $]0\,;+\infty[$, the square root function has derivative $\dfrac{1}{2\sqrt{x}}$. This is the reciprocal of $2\sqrt{x}$, whose derivative is $\dfrac{1}{\sqrt{x}}$. So the second derivative of the square root function is:

   $$-\dfrac{1}{\sqrt{x}}\times\dfrac{1}{(2\sqrt{x})^2}=-\dfrac{1}{4x\sqrt{x}}$$

   It is negative: the square root function is concave. We apply question 3) d) with all weights equal to $\dfrac{1}{n}$:

   $$\dfrac{\sqrt{x_1}+\ldots+\sqrt{x_n}}{n}\leqslant\sqrt{\dfrac{x_1+\ldots+x_n}{n}}$$

   **The mean of the square roots is less than or equal to the square root of the mean.** With ~1~ and ~49~, the mean of the square roots is $\dfrac{1+7}{2}=4$ and the square root of the mean is $\sqrt{25}=5$. We do have $4\leqslant5$.
