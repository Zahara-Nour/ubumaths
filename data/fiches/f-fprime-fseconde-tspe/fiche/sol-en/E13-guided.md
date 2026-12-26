The curve given is that of ~N~ (the total number). The number of new cases per day is the level below: it is given by the **values** of $N'$; how it changes (going up or down) is given by the **variations** of $N'$, that is, by the **convexity** of ~N~.

1. The curve of ~N~ goes up over the whole of $[0\,;20]$: ~N~ is **increasing**. This is always the case for a total: each day, new cases are added (or none), but none are ever taken away. In other words, $N'(t)\geqslant0$.

2. On the curve: ~N~ is **convex on $[0\,;10]$** (the curve goes up faster and faster) and **concave on $[10\,;20]$** (it goes up more and more slowly). The **point of inflection** has coordinates $(10\,;500)$: the curve crosses its tangent there.

3.
   a. ~N~ convex on $[0\,;10]$: $N'$ is increasing, the number of new cases per day **goes up**. ~N~ concave on $[10\,;20]$: $N'$ is decreasing, this number **goes down**. At the point of inflection, $N'$ is **at its maximum**: ~t=10~ is the **peak day** for new cases.
   b. $N'(10)$ is the gradient of the tangent at $(10\,;500)$, which passes through $(6\,;0)$:

      $$N'(10)=\frac{500-0}{10-6}=125$$

      On the peak day, there are about **125 new cases per day**.

4. The headline is wrong: on day ~14~, ~N~ is still increasing (the total number of cases is still going up, about ~880~ cases). What is going down is $N'$, the number of **new** cases per day, because ~N~ is **concave** on $[10\,;20]$. Trap: mixing up "~N~ goes down" (sign of $N'$) and "$N'$ goes down" (convexity of ~N~). An accurate headline: "**The number of new cases per day is falling.**"

5. $N'$ is positive, increasing on $[0\,;10]$, at its maximum at ~t=10~ (value ~125~), then decreasing on $[10\,;20]$: the curve is **bell-shaped**, almost zero at the start and at the end.

   ```courbe
   x: 0 ; 20
   y: 0 ; 140
   grille: 2 ; 20
   g(x) = 500*exp(-0.5*(x-10))/(1+exp(-0.5*(x-10)))^2   rouge
   points: P(10 ; 125)
   axes: x = t (days) ; y = N'(t)
   taille: grande
   description: Bell-shaped curve of N', almost zero at t = 0 and t = 20, with its maximum at the point P(10 ; 125).
   ```

For information:

$$N(t)=\frac{1000}{1+e^{-0.5(t-10)}}$$

and

$$N'(t)=\frac{500\,e^{-0.5(t-10)}}{\left(1+e^{-0.5(t-10)}\right)^2}$$

so $N'(10)=\frac{500}{4}=125$ and $N(14)\approx881$.
