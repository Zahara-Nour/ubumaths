We add up the standards of living to draw the curve. Its shape is explained by its gradients; then we replace it with a convex function, which is easier to study.

1.
   a. The tenths are of equal size. So we add the standards of living of the first tenths and divide by $308\,970$. For ~x=0.2~:

      $$y=\dfrac{9\,960+15\,890}{308\,970}=\dfrac{25\,850}{308\,970}\approx0.084$$

      We continue in the same way:

      | $x$ | Cumulative sum | $y$ |
      | --- | --- | --- |
      | $0.2$ | $25\,850$ | $0.084$ |
      | $0.4$ | $67\,680$ | $0.219$ |
      | $0.5$ | $92\,990$ | $0.301$ |
      | $0.6$ | $121\,280$ | $0.393$ |
      | $0.8$ | $188\,990$ | $0.612$ |
      | $0.9$ | $232\,000$ | $0.751$ |

      For ~x=0~, nobody is counted: **~y=0~**. For ~x=1~, the whole population is counted: **~y=1~**.

   b. For ~x=0.5~, we read ~y=0.301~: **the least well-off half holds about ~30.1~% of the total of the standards of living**. The first nine tenths hold ~75.1~% of it. Now ~100-75.1=24.9~: **the most well-off tenth holds about ~24.9~% of it**, that is nearly a quarter.
   c. We plot the eleven points and draw the ten segments. The dashed line is the one in the next question.

      ```courbe
      x: 0 ; 1
      y: 0 ; 1
      grille: 0.1 ; 0.1
      repere: orthonormé
      f(x) = x   gris pointillé
      données: (0 ; 0) ; (0.1 ; 0.032) ; (0.2 ; 0.084) ; (0.3 ; 0.146) ; (0.4 ; 0.219) ; (0.5 ; 0.301) ; (0.6 ; 0.393) ; (0.7 ; 0.495) ; (0.8 ; 0.612) ; (0.9 ; 0.751) ; (1 ; 1)   bleu
      taille: grande
      description: The blue broken line joins eleven points, from the point (0 ; 0) to the point (1 ; 1). It rises faster and faster and stays below the line with equation y = x, dashed in grey.
      ```

   d. If everyone had the same standard of living, a share ~x~ of the population would hold exactly the share ~x~ of the total. **The curve would be the segment with equation ~y=x~**, from $(0\,;0)$ to $(1\,;1)$.

2.
   a. The mean is $\dfrac{308\,970}{10}=30\,897$: **the mean standard of living is $30\,897$ €**. Let ~v~ be the average standard of living of a tenth. Its segment moves ~0.1~ across and goes up by $\dfrac{v}{308\,970}$, the share of this tenth. So its gradient is:

      $$\dfrac{v}{308\,970\times0.1}=\dfrac{v}{30\,897}$$

      **This is indeed the quotient of the average standard of living of the tenth by the overall mean.**

   b. The two gradients are:

      $$\dfrac{9\,960}{30\,897}\approx0.32\text{ and }\dfrac{76\,970}{30\,897}\approx2.49$$

      The average standard of living of the least well-off ~10~% is about **~32~% of the mean**. That of the most well-off ~10~% is about **~2.5~ times the mean**.

   c. The tenths are ranked from the least to the most well-off: their average standards of living increase. We divide them all by the same positive number, $30\,897$, so **the gradients increase too**. The line rises faster and faster: **it has the shape of the curve of a convex function**, whose derivative is increasing.
   d. The gradient is greater than ~1~ when the average standard of living of the tenth is greater than $30\,897$ €. The 6th tenth is below ($28\,290$ €) and the 7th is above ($31\,670$ €). **It is the 7th tenth**: up to the 6th, the tenths have a standard of living below the mean; from the 7th on, it is above.

3.
   a. We have $L(0)=0\times e^{-1}=0$ and $L(1)=1\times e^0=1$. So **~L(0)=0~ and ~L(1)=1~**. This is necessary: a zero share of the population holds a zero share of the total, and the whole population holds the whole total.
   b. We differentiate a product. The derivative of $x\mapsto e^{x-1}$ is itself, so:

      $$\begin{align*} L'(x) &= 1\times e^{x-1}+x\,e^{x-1} \\ &= (1+x)e^{x-1} \end{align*}$$

      In the same way:

      $$\begin{align*} L''(x) &= 1\times e^{x-1}+(1+x)e^{x-1} \\ &= (2+x)e^{x-1} \end{align*}$$

      For ~x~ in $[0\,;1]$, we have ~1+x>0~, ~2+x>0~ and ~e^(x-1)>0~. So $L'(x)>0$ and $L''(x)>0$: **~L~ is strictly increasing and convex on $[0\,;1]$**.

   c. The points ~O~ and ~A~ are on the curve of ~L~, by question 3) a). So the segment $[OA]$ is a chord, lying on the line with equation ~y=x~. The curve of a convex function is below its chords. So, **for every ~x~ in $[0\,;1]$, ~L(x)<=x~**.

      In words: **the least well-off always hold a share of the total that is smaller than or equal to their share of the population**.

      We only used convexity and the values at ~0~ and at ~1~. **So the result is true for every convex function that is equal to ~0~ at ~0~ and to ~1~ at ~1~.**

   d. We compare the data and the model:

      | $x$ | Data | $L(x)$ |
      | --- | --- | --- |
      | $0.2$ | $0.084$ | $0.090$ |
      | $0.5$ | $0.301$ | $0.303$ |
      | $0.6$ | $0.393$ | $0.402$ |
      | $0.8$ | $0.612$ | $0.655$ |
      | $0.9$ | $0.751$ | $0.814$ |

      Up to ~x=0.6~, the gap is less than ~0.01~: the model is good. It then moves away from the data. For the most well-off tenth, it gives ~1-0.814=0.186~, that is ~18.6~%, instead of ~24.9~%. **The model fits badly for the most well-off: it underestimates their share.**

4.
   a. The function $L'$ is continuous on $[0\,;1]$, because it is differentiable. It is strictly increasing, because $L''(x)>0$. Moreover, $L'(0)=e^{-1}\approx0.37$ and $L'(1)=2$, so ~1~ is between $L'(0)$ and $L'(1)$. By the intermediate value theorem (strictly monotonic case), **the equation $L'(x)=1$ has a unique solution ~c~ in $[0\,;1]$**.
   b. With a calculator, $L'(0.557)\approx0.9998$ and $L'(0.558)\approx1.0014$. So **~0.557<c<0.558~**.

      A person of rank ~c~ has exactly the mean standard of living. Since $L'$ is increasing, the people of lower rank are below the mean. **According to this model, about ~56~% of the population has a standard of living below the mean.** This is of the same order as in the data, where the first six tenths are below the mean.

   c. We have $d'(x)=1-L'(x)$. Since $L'$ is strictly increasing and $L'(c)=1$, we have $d'(x)>0$ if ~x<c~ and $d'(x)<0$ if ~x>c~. So **~d~ is increasing on $[0\,;c]$ and decreasing on $[c\,;1]$. The gap is greatest for ~x=c~.**
   d. The equality $L'(c)=1$ reads $(1+c)e^{c-1}=1$, so $e^{c-1}=\dfrac{1}{c+1}$. We substitute:

      $$\begin{align*} d(c) &= c-c\,e^{c-1} \\ &= c-\dfrac{c}{c+1} \\ &= \dfrac{c^2+c-c}{c+1} \end{align*}$$

      So **$d(c)=\dfrac{c^2}{c+1}$**. With ~c~ between ~0.557~ and ~0.558~, we find **$d(c)\approx0.20$**.

      The people above the mean make up the share ~1-c~ of the population. They hold the share ~1-L(c)~ of the total. With equality, they would hold ~1-c~ of it. So they have an excess of:

      $$(1-L(c))-(1-c)=c-L(c)=d(c)$$

      **About ~20~% of the total of the standards of living would have to be transferred**, from the people above the mean to the others.

      In the figure, the gap is the distance between ~P~, on the curve, and ~Q~, on the line with equation ~y=x~. At ~P~, the tangent line has gradient ~1~: it is parallel to this line.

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

5.
   a. We have $h'(x)=e^{x-1}$, so $h(1)=e^0=1$ and ~h'(1)=1~. The tangent line has equation ~y=1*(x-1)+1~, that is **~y=x~**. Moreover, $h''(x)=e^{x-1}>0$: ~h~ is convex on $\mathbb{R}$, so its curve is above its tangent lines. **For every real number ~x~, ~e^(x-1)>=x~.**
   b. Let ~x~ be in $[0\,;1]$. We multiply the previous inequality by ~x~, which is positive or zero: ~x e^(x-1)>=x^2~. So **~L(x)>=M(x)~ on $[0\,;1]$**.

      For each ~x~, the least well-off hold a smaller or equal share with ~M~. **The distribution of country B, given by ~M~, is the more unequal.**

   c. We have $N(0)=0$ and $N(1)=\dfrac{1+1}{2}=1$. We differentiate twice:

      $$N'(x)=\dfrac{1+4x^3}{2}\text{ and }N''(x)=6x^2$$

      For ~x~ in $[0\,;1]$, $N'(x)>0$ and $N''(x)\geqslant 0$: **~N~ is increasing and convex**. We calculate the difference:

      $$\begin{align*} N(x)-M(x) &= \dfrac{x+x^4-2x^2}{2} \\ &= \dfrac{x}{2}\left(x^3-2x+1\right) \end{align*}$$

      We expand the other product:

      $$\begin{align*} (x-1)(x^2+x-1) &= x^3+x^2-x-x^2-x+1 \\ &= x^3-2x+1 \end{align*}$$

      So **$N(x)-M(x)=\dfrac{x}{2}(x-1)(x^2+x-1)$**.

   d. The quadratic ~x^2+x-1~ has discriminant ~1+4=5~. Its roots are $\dfrac{-1-\sqrt{5}}{2}$, which is negative, and $r=\dfrac{\sqrt{5}-1}{2}\approx0.618$. So it is negative on $[0\,;r]$ and positive on $[r\,;1]$. Now, on $[0\,;1]$, $\dfrac{x}{2}\geqslant0$ and ~x-1<=0~. So:

      - **on $[0\,;r]$, ~N(x)>=M(x)~**;
      - **on $[r\,;1]$, ~N(x)<=M(x)~**.

      The curves intersect at the point ~R~ with ~x~-coordinate ~r~.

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

      The least well-off half holds ~M(0.5)=0.25~, that is ~25~%, in country B, and $N(0.5)\approx0.281$, that is ~28.1~%, in country C. The most well-off tenth holds ~1-M(0.9)=0.19~, that is ~19~%, in country B, and $1-N(0.9)\approx0.222$, that is ~22.2~%, in country C.

      In country C, the least well-off have a greater share, but so do the most well-off. **We cannot say which country is the more unequal: it depends on which part of the population we look at.**
