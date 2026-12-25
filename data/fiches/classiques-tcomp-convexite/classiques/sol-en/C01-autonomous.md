We add up the standards of living to draw the curve. Its shape is explained by its gradients; then we replace it with a convex function, which is easier to study.

1. The tenths are of equal size. So we add the standards of living of the first tenths and divide by $308\,970$:

   | $x$ | Cumulative sum | $y$ |
   | --- | --- | --- |
   | $0.2$ | $25\,850$ | $0.084$ |
   | $0.4$ | $67\,680$ | $0.219$ |
   | $0.5$ | $92\,990$ | $0.301$ |
   | $0.6$ | $121\,280$ | $0.393$ |
   | $0.8$ | $188\,990$ | $0.612$ |
   | $0.9$ | $232\,000$ | $0.751$ |

   The curve starts at $(0\,;0)$ and ends at $(1\,;1)$. The dashed line is used at the end of the question.

   ```courbe
   x: 0 ; 1
   y: 0 ; 1
   grille: 0.1 ; 0.1
   repere: orthonormé
   f(x) = x   gris pointillé
   données: (0 ; 0) ; (0.1 ; 0.032) ; (0.2 ; 0.084) ; (0.4 ; 0.219) ; (0.5 ; 0.301) ; (0.6 ; 0.393) ; (0.8 ; 0.612) ; (0.9 ; 0.751) ; (1 ; 1)   bleu
   taille: grande
   description: The blue broken line joins nine points, from the point (0 ; 0) to the point (1 ; 1). It rises faster and faster and stays below the line with equation y = x, dashed in grey.
   ```

   **The least well-off half holds about ~30.1~% of the total.** The most well-off tenth holds ~1-0.751=0.249~ of it, that is **about ~24.9~%**: almost as much, with five times fewer people.

   If everyone had the same standard of living, a share ~x~ of the population would hold the share ~x~ of the total. **The curve would be the segment with equation ~y=x~**, from $(0\,;0)$ to $(1\,;1)$.

2. The mean of the ten standards of living is $\dfrac{308\,970}{10}=30\,897$ €. Let ~v~ be the average standard of living of a tenth. Its segment moves ~0.1~ across and goes up by $\dfrac{v}{308\,970}$. So its gradient is:

   $$\dfrac{v}{308\,970\times0.1}=\dfrac{v}{30\,897}$$

   **This is the quotient of the average standard of living of the tenth by the mean.** For example, it is about ~0.32~ for the 1st tenth and ~2.49~ for the 10th.

   The tenths are ranked from the least to the most well-off, so the gradients increase from one segment to the next. **The line rises faster and faster: it has the shape of the curve of a convex function.**

   The gradient is greater than ~1~ when the average standard of living of the tenth is greater than $30\,897$ €. The 6th tenth is below ($28\,290$ €) and the 7th is above ($31\,670$ €). **So it is the 7th tenth**: from there on, the tenths have a standard of living above the mean.

3. We differentiate twice, using the derivative of a product:

   $$\begin{align*} L'(x) &= e^{x-1}+x\,e^{x-1}=(1+x)e^{x-1} \\ L''(x) &= e^{x-1}+(1+x)e^{x-1}=(2+x)e^{x-1} \end{align*}$$

   On $[0\,;1]$, ~1+x~, ~2+x~ and ~e^(x-1)~ are strictly positive, so $L'(x)>0$ and $L''(x)>0$: **~L~ is increasing and convex**.

   Moreover, ~L(0)=0~ and ~L(1)=1~. The points $(0\,;0)$ and $(1\,;1)$ are on the curve, and the chord joining them lies on the line with equation ~y=x~. The curve of a convex function is below its chords, so **~L(x)<=x~ on $[0\,;1]$**. In words: the least well-off always hold a share of the total that is smaller than or equal to their share of the population.

   We compare the data and the model:

   | $x$ | Data | $L(x)$ |
   | --- | --- | --- |
   | $0.2$ | $0.084$ | $0.090$ |
   | $0.4$ | $0.219$ | $0.220$ |
   | $0.5$ | $0.301$ | $0.303$ |
   | $0.6$ | $0.393$ | $0.402$ |
   | $0.8$ | $0.612$ | $0.655$ |
   | $0.9$ | $0.751$ | $0.814$ |

   Up to ~x=0.6~, the gap is less than ~0.01~: the model is good. For the most well-off tenth, it gives ~1-0.814=0.186~, that is ~18.6~%, instead of ~24.9~%. **The model fits badly for the most well-off: it underestimates their share.**

4. The function $L'$ is differentiable, so it is continuous on $[0\,;1]$. It is strictly increasing, because $L''(x)>0$. Moreover, $L'(0)=e^{-1}\approx0.37$ and $L'(1)=2$, so ~1~ is between $L'(0)$ and $L'(1)$. By the intermediate value theorem (strictly monotonic case), **the equation $L'(x)=1$ has a unique solution ~c~ in $[0\,;1]$**.

   With a calculator, $L'(0.557)\approx0.9998$ and $L'(0.558)\approx1.0014$, so **~0.557<c<0.558~**. A person of rank ~c~ has exactly the mean standard of living. **According to this model, about ~56~% of the population has a standard of living below the mean.**

   Let ~d(x)=x-L(x)~. Then $d'(x)=1-L'(x)$. Since $L'$ is strictly increasing and $L'(c)=1$, we have $d'(x)>0$ if ~x<c~ and $d'(x)<0$ if ~x>c~. So ~d~ is increasing on $[0\,;c]$, then decreasing on $[c\,;1]$: **the gap is greatest for ~x=c~**.

   The equality $L'(c)=1$ gives $e^{c-1}=\dfrac{1}{c+1}$. So:

   $$d(c)=c-\dfrac{c}{c+1}=\dfrac{c^2}{c+1}$$

   With ~c~ between ~0.557~ and ~0.558~, we find **$d(c)\approx0.20$**.

   The people whose standard of living is above the mean make up the share ~1-c~ of the population and hold the share ~1-L(c)~ of the total. With equality, they would hold ~1-c~ of it. So they have an excess of:

   $$(1-L(c))-(1-c)=c-L(c)=d(c)$$

   **About ~20~% of the total of the standards of living would have to be taken from them, and given to the others, for everyone to have the same standard of living.** In the figure, the gap is the distance between ~P~ and ~Q~. At ~P~, the tangent line has gradient ~1~: it is parallel to the line with equation ~y=x~.

   ```courbe
   x: 0 ; 1
   y: 0 ; 1
   grille: 0.1 ; 0.1
   repere: orthonormé
   f(x) = x   gris pointillé
   L(x) = x*e^(x-1) sur [0 ; 1]   bleu
   t(x) = x-0.1993 sur [0.2 ; 1]   orange
   points: P(0.557 ; 0.358), Q(0.557 ; 0.557)
   taille: grande
   description: The curve of the model L, in blue, goes from the point (0 ; 0) to the point (1 ; 1) below the line with equation y = x, dashed in grey. At the point P with x-coordinate 0.557, its tangent line, in orange, is parallel to this line. The point Q is on the line, just above P.
   ```

5. We calculate the difference, then expand the other product:

   $$\begin{align*} N(x)-M(x) &= \dfrac{x+x^4-2x^2}{2} \\ &= \dfrac{x}{2}\left(x^3-2x+1\right) \end{align*}$$

   $$\begin{align*} (x-1)(x^2+x-1) &= x^3+x^2-x-x^2-x+1 \\ &= x^3-2x+1 \end{align*}$$

   So **$N(x)-M(x)=\dfrac{x}{2}(x-1)(x^2+x-1)$**.

   The quadratic ~x^2+x-1~ has discriminant ~5~. Its roots are $\dfrac{-1-\sqrt{5}}{2}$, which is negative, and $r=\dfrac{\sqrt{5}-1}{2}\approx0.618$. So it is negative on $[0\,;r]$ and positive on $[r\,;1]$. Now, on $[0\,;1]$, $\dfrac{x}{2}\geqslant0$ and ~x-1<=0~. **So the curve of ~N~ is above that of ~M~ on $[0\,;r]$ and below it on $[r\,;1]$.** They intersect at the point ~R~ with ~x~-coordinate ~r~, and at both ends.

   ```courbe
   x: 0 ; 1
   y: 0 ; 1
   grille: 0.1 ; 0.1
   repere: orthonormé
   f(x) = x   gris pointillé
   M(x) = x^2 sur [0 ; 1]   bleu nom=M
   N(x) = (x+x^4)/2 sur [0 ; 1]   orange nom=N
   points: R(0.618 ; 0.382)
   taille: grande
   description: The curves of M, in blue, and of N, in orange, go from the point (0 ; 0) to the point (1 ; 1) below the line with equation y = x, dashed in grey. The curve of N is above that of M up to the point R with x-coordinate 0.618, then below it.
   ```

   We compare the shares held:

   | Share held | Country B | Country C |
   | --- | --- | --- |
   | Least well-off half | $25$% | $28.1$% |
   | Most well-off tenth | $19$% | $22.2$% |

   In country C, the least well-off have a greater share, but so do the most well-off. **We cannot say which country is the more unequal: it depends on which part of the population we look at.**
