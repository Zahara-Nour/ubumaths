The graph of a convex function lies above each of its tangent lines. A single tangent line, the one at the point with ~x~-coordinate ~m~, is enough to compare the image of the mean with the mean of the images.

1. **The number ~m~ belongs to ~I~.** Let ~c~ be the smallest of the numbers ~x_i~ and ~d~ the largest. For each ~i~, we have $c\leqslant x_i\leqslant d$ and $p_i\geqslant0$, so:

   $$p_ic\leqslant p_ix_i\leqslant p_id$$

   We add up these ~n~ double inequalities. Since the sum of the weights is ~1~, we obtain $c\leqslant m\leqslant d$. The numbers ~c~ and ~d~ are in the interval ~I~, so ~m~ is too.

   **A tangent line.** The function ~f~ is twice differentiable and $f''(x)\geqslant0$ on ~I~, so ~f~ is convex and its graph lies above all its tangent lines. The tangent line at the point with ~x~-coordinate ~m~ has equation ~y=f(m)+f'(m)(x-m)~. So, at the ~x~-coordinate ~x_i~:

   $$f(x_i)\geqslant f(m)+f'(m)(x_i-m)$$

   **The sum.** We multiply by $p_i\geqslant0$, which keeps the direction of the inequality:

   $$p_if(x_i)\geqslant p_if(m)+f'(m)(p_ix_i-p_im)$$

   We add up the ~n~ inequalities. On the right:

   - the sum of the $p_if(m)$ is ~f(m)~, because the sum of the weights is ~1~;
   - the sum of the $p_ix_i$ is ~m~, and that of the $p_im$ is also ~m~. So the part containing ~f'(m)~ is equal to $f'(m)\times(m-m)=0$.

   This leaves **Jensen's inequality**:

   $$f(m)\leqslant p_1f(x_1)+\ldots+p_nf(x_n)$$

2. **The example.** The three stages take ~1~ h, $\dfrac{60}{90}=\dfrac{2}{3}$ h and $\dfrac{60}{180}=\dfrac{1}{3}$ h, which is ~2~ h in all for ~180~ km. **The average speed is ~90~ km/h.** The mean of the three speeds is $\dfrac{60+90+180}{3}=110$ km/h: **the average speed is smaller**.

   **The general case.** Let ~D~ be the length of a stage and ~w~ the average speed. Stage number ~i~ takes a time $\dfrac{D}{v_i}$. The total time is the sum of the times of the stages. It is also the total distance ~nD~ divided by ~w~:

   $$\dfrac{nD}{w}=\dfrac{D}{v_1}+\ldots+\dfrac{D}{v_n}$$

   We divide both sides by ~nD~, which is not zero:

   $$\dfrac{1}{w}=\dfrac{1}{n}\left(\dfrac{1}{v_1}+\ldots+\dfrac{1}{v_n}\right)$$

   On $]0\,;+\infty[$, the reciprocal function has derivative $-\dfrac{1}{x^2}$ and second derivative $\dfrac{2}{x^3}$, which is positive: it is convex. Let ~m~ be the mean of the speeds. Jensen's inequality, with all weights equal to $\dfrac{1}{n}$, gives:

   $$\begin{align*} \dfrac{1}{m} &\leqslant \dfrac{1}{n}\left(\dfrac{1}{v_1}+\ldots+\dfrac{1}{v_n}\right) \\ \dfrac{1}{m} &\leqslant \dfrac{1}{w} \end{align*}$$

   The numbers ~m~ and ~w~ are strictly positive and the reciprocal function is strictly decreasing on $]0\,;+\infty[$, so **$w\leqslant m$**: the average speed is always less than or equal to the mean of the speeds.

3. Let $\ell_1, \ell_2, \ldots, \ell_n$ be the lengths of the pieces and ~S~ the sum of the areas.

   **A lower bound for ~S~.** A piece of length $\ell_i$ forms a square of side $\dfrac{\ell_i}{4}$ and area $\dfrac{\ell_i^2}{16}$. So:

   $$S=\dfrac{\ell_1^2+\ell_2^2+\ldots+\ell_n^2}{16}$$

   The mean length of a piece is $q=\dfrac{L}{n}$. The square function has second derivative ~2~, which is positive: it is convex on $\mathbb{R}$. Jensen's inequality, with all weights equal to $\dfrac{1}{n}$, gives:

   $$\left(\dfrac{L}{n}\right)^2\leqslant\dfrac{\ell_1^2+\ldots+\ell_n^2}{n}$$

   We multiply by ~n~, then divide by ~16~: $S\geqslant\dfrac{L^2}{16n}$.

   **This value is reached.** If all the pieces have the same length ~q~, then:

   $$S=n\times\dfrac{q^2}{16}=\dfrac{L^2}{16n}$$

   **So the smallest possible total area is $\dfrac{L^2}{16n}$.**

   **It is reached only in this case.** For every real number ~x~, ~x^2-(2qx-q^2)=(x-q)^2~. We write this equality for each length $\ell_i$ and add up. The sum of the $\ell_i^2$ is ~16S~ and that of the $\ell_i$ is ~L=nq~, so:

   $$\begin{align*} & (\ell_1-q)^2+\ldots+(\ell_n-q)^2 \\ &= 16S-(2q\times nq-nq^2) \\ &= 16S-nq^2 \\ &= 16S-\dfrac{L^2}{n} \end{align*}$$

   If $S=\dfrac{L^2}{16n}$, this sum of squares is zero, so each square is zero: all the $\ell_i$ are equal to ~q~. **The minimum is reached when all the pieces have the same length, and only in this case.**
