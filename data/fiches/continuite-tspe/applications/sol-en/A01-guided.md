We study how ~B~ varies, then apply the corollary of the intermediate value theorem on each interval where ~B~ is strictly monotonic: this gives one solution per interval, which we then pin down with a calculator.

1.
   a. ~B'(x)=-3x^2+6x+9~. Expanding the given form:

      $$\begin{align*} -3(x-3)(x+1) &= -3(x^2+x-3x-3) \\ &= -3(x^2-2x-3) \\ &= -3x^2+6x+9 \end{align*}$$

      So ~B'(x)=-3(x-3)(x+1)~.

   b. On $[0\,;5]$, ~x+1>0~: ~B'(x)~ has the same sign as ~-3(x-3)~, that is positive for ~x<3~, zero at ~3~ and negative for ~x>3~.

      ~B(0)=-21~, ~B(3)=-27+27+27-21=6~ and ~B(5)=-125+75+45-21=-26~.

      ```variation
      variable: x
      domain: 0, 3, 5

      sign: B'(x)
        0,3: +
        3: z
        3,5: -

      variation: B(x)
        0: -21, bottom
        3: 6, top
        5: -26, bottom
      ```

2. **On $[0\,;3]$**:

   - ~B~ is continuous on $[0\,;3]$;
   - ~B~ is strictly increasing on $[0\,;3]$;
   - ~0~ lies between ~B(0)=-21~ and ~B(3)=6~.

   By the corollary of the intermediate value theorem, the equation ~B(x)=0~ has a unique solution ~\alpha~ in $[0\,;3]$.

   **On $[3\,;5]$**:

   - ~B~ is continuous on $[3\,;5]$;
   - ~B~ is strictly decreasing on $[3\,;5]$;
   - ~0~ lies between ~B(3)=6~ and ~B(5)=-26~.

   Likewise, the equation ~B(x)=0~ has a unique solution ~\beta~ in $[3\,;5]$.

   Since ~B(3)=6~ is not zero, ~\alpha~ and ~\beta~ are different: the equation ~B(x)=0~ has exactly two solutions in $[0\,;5]$.

3. With a calculator (table of values with step ~0.01~):

   - $B(1.89)\approx-0.025$ is negative and $B(1.90)\approx0.071$ is positive, so ~1.89<\alpha<1.90~;
   - $B(3.93)\approx0.006$ is positive and $B(3.94)\approx-0.132$ is negative, so ~3.93<\beta<3.94~.

4.
   a. On $[0\,;3]$, ~B~ is strictly increasing and is zero at ~\alpha~: ~B(x)<0~ for ~x<\alpha~ and ~B(x)>0~ for ~\alpha<x<=3~. On $[3\,;5]$, ~B~ is strictly decreasing and is zero at ~\beta~: ~B(x)>0~ for ~3<=x<\beta~ and ~B(x)<0~ for ~x>\beta~.

      So ~B(x)>0~ if and only if $x\in\,]\alpha\,;\beta[$.

   b. ~x~ is a number of hundreds of items: ~100x~ items. We have ~189<100\alpha<190~ and ~393<100\beta<394~; more precisely, $100\alpha\approx189.3$ and $100\beta\approx393.05$. The company is profitable when it produces **from ~190~ to ~393~ items per day**.

   ```courbe
   x: -0.5 ; 5.5
   y: -28 ; 10
   grille: 1 ; 4
   B(x) = -x^3+3*x^2+9*x-21 sur [0 ; 5]   bleu   nom=C_B
   points: S(3 ; 6)
   description: Curve of B on [0 ; 5]: it rises from -21 to 6 at x = 3, then falls to -26; it crosses the x-axis near 1.89 and near 3.93.
   ```
