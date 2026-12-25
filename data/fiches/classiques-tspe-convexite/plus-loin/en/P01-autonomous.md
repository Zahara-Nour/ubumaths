The graph of a convex function lies below its chords: this is a property of **two** points on the graph. What does it become with ~n~ points? The inequality we obtain is named after the Danish mathematician Johan Jensen.

**Definition.** Consider numbers $x_1, x_2, \ldots, x_n$ and **weights** $p_1, p_2, \ldots, p_n$, positive or zero, whose sum is equal to ~1~. The **weighted mean** of the numbers ~x_i~ with weights ~p_i~ is:

$$m=p_1x_1+p_2x_2+\ldots+p_nx_n$$

For example, a student has marks of ~8~ (counted ~1~ time) and ~16~ (counted ~3~ times). The weights are $\dfrac{1}{4}$ and $\dfrac{3}{4}$, and the student's mean mark is $\dfrac{1}{4}\times8+\dfrac{3}{4}\times16=14$. If all the weights are equal to $\dfrac{1}{n}$, we get the usual mean.

1. **Jensen's inequality.** Let ~f~ be a twice differentiable function on an open interval ~I~, such that $f''(x)\geqslant0$ for every ~x~ in ~I~. Let $x_1, x_2, \ldots, x_n$ be numbers in ~I~, and let ~m~ be their weighted mean with weights $p_1, p_2, \ldots, p_n$. Explain why ~m~ belongs to ~I~, then prove that:

   $$f(m)\leqslant p_1f(x_1)+\ldots+p_nf(x_n)$$

   In other words, the image of the mean is less than or equal to the mean of the images. You may use the tangent line to the graph of ~f~ at the point with ~x~-coordinate ~m~.
2. **Speeds.** A train travels three stages of ~60~ km, at speeds of ~60~, ~90~ and ~180~ km/h. Compare its average speed over the whole journey with the mean of the three speeds. Prove that the result of this comparison is general: for ~n~ stages of the same length, travelled at strictly positive speeds $v_1, v_2, \ldots, v_n$, the average speed over the whole journey is always less than or equal to the mean of the speeds.
3. **A piece of string.** A piece of string of length ~L~ is cut into ~n~ pieces. Each piece is used to form the outline of a square. What is the smallest possible value of the sum of the areas of the ~n~ squares? For which ways of cutting is it reached? For this last question, you may work out ~x^2-(2qx-q^2)~, where ~q~ is the mean length of a piece.
