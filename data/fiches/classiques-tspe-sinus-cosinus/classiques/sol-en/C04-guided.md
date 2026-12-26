We show that each press of the key brings the number displayed closer to $\alpha$, and we measure by how much.

1.
   a. The function ~g~ is differentiable on $[0\,;1]$ and $g'(x)=-\sin x-1$. On $[0\,;1]$, $\sin x\geqslant0$, so $g'(x)<0$: ~g~ is strictly decreasing. It is also continuous, with $g(0)=1>0$ and $g(1)=\cos 1-1\approx-0.46<0$. By the corollary of the intermediate value theorem, the equation $g(x)=0$ has a unique solution in $[0\,;1]$. **So the equation $\cos x=x$ has a unique solution $\alpha$ in $[0\,;1]$.**

      The calculator gives $g(0.739)\approx0.00014>0$ and $g(0.740)\approx-0.0015<0$. So **$0.739<\alpha<0.740$**.

      ```courbe
      x: 0 ; 1
      y: 0 ; 1.1
      grille: 0.2
      f(x) = cos(x)   bleu
      d(x) = x   orange pointillé
      points: A(0.7391 ; 0.7391)
      taille: moyenne
      description: On the interval [0 ; 1], the curve of the cosine function, in blue, goes down from 1 to about 0.54. It meets the line with equation y = x, dotted in orange, at a single point A, with x-coordinate about 0.739.
      ```

      The point ~A~, common to the curve of the cosine function and the line with equation ~y=x~, has ~x~-coordinate $\alpha$.
   b. A cosine is always between ~-1~ and ~1~. **If ~x>1~ or ~x< -1~**, we therefore cannot have $\cos x=x$. **If $-1\leqslant x<0$**, then ~x~ is in $\left]-\dfrac{\pi}{2}\,;0\right[$, so $\cos x>0>x$: equality is again impossible. **There is no solution other than $\alpha$ in $\mathbb{R}$.**

2.
   a. Since $1<\dfrac{\pi}{2}$, the sine function is strictly increasing on $[0\,;1]$. So, for every ~x~ in $[0\,;1]$, $\sin 0\leqslant\sin x\leqslant\sin 1$, that is $0\leqslant\sin x\leqslant k$. Moreover, $\sin 1<\sin\dfrac{\pi}{2}=1$. **So ~k<1~**: $k\approx0.8415$.
   b. For every ~x~ in $[0\,;1]$, $h'(x)=-\sin x+k\geqslant0$ by the previous question. **The function $h$ is increasing on $[0\,;1]$.**
   c. The cosine function is decreasing on $[0\,;1]$ and $a\leqslant b$, so $\cos a\geqslant\cos b$: $0\leqslant\cos a-\cos b$. The function $h$ is increasing, so $h(a)\leqslant h(b)$:

      $$\begin{align*} \cos a+ka &\leqslant \cos b+kb \\ \cos a-\cos b &\leqslant k(b-a) \end{align*}$$

      **So $0\leqslant\cos a-\cos b\leqslant k(b-a)$.**

      If $a\leqslant b$, then $\left|\cos a-\cos b\right|=\cos a-\cos b$ and $\left|a-b\right|=b-a$: the required inequality is true. If ~a>b~, we swap ~a~ and ~b~, which does not change the absolute values. **In all cases, $\left|\cos a-\cos b\right|\leqslant k\left|a-b\right|$.**

3.
   a. **Base case.** $u_0$ is in $[0\,;1]$ by hypothesis.

      **Inductive step.** Let ~n~ be a natural number such that $0\leqslant u_n\leqslant1$. The cosine function is decreasing on $[0\,;1]$, so $\cos 1\leqslant\cos(u_n)\leqslant\cos 0$. Now $\cos 1\approx0.54$ is positive and $\cos 0=1$. So $0\leqslant u_{n+1}\leqslant1$.

      **Conclusion.** By induction, **$0\leqslant u_n\leqslant1$ for every natural number ~n~**.
   b. **Base case.** $u_0$ and $\alpha$ are in $[0\,;1]$, so $\left|u_0-\alpha\right|\leqslant1=k^0$.

      **Inductive step.** Let ~n~ be a natural number such that $\left|u_n-\alpha\right|\leqslant k^n$. We know that $u_{n+1}=\cos(u_n)$ and $\alpha=\cos\alpha$. The numbers $u_n$ and $\alpha$ are in $[0\,;1]$, so, by question 2) c):

      $$\begin{align*} \left|u_{n+1}-\alpha\right| &= \left|\cos(u_n)-\cos\alpha\right| \\ &\leqslant k\left|u_n-\alpha\right| \\ &\leqslant k\times k^n=k^{n+1} \end{align*}$$

      **Conclusion.** By induction, **$\left|u_n-\alpha\right|\leqslant k^n$ for every natural number ~n~**.
   c. Since $0<k<1$, $k^n$ tends to ~0~. By the squeeze theorem, $\left|u_n-\alpha\right|$ tends to ~0~. **The sequence $(u_n)$ converges to $\alpha$.**

4.
   a. The natural logarithm function is strictly increasing, so $k^n\leqslant10^{-6}$ is equivalent to $n\ln k\leqslant\ln(10^{-6})$. Since $0<k<1$, $\ln k$ is negative, and the inequality is reversed when we divide:

      $$n\geqslant\dfrac{\ln(10^{-6})}{\ln k}\approx80.04$$

      **The smallest integer that works is ~81~.** After ~81~ presses, we are sure that the gap from $\alpha$ is at most $10^{-6}$, whatever the starting number in $[0\,;1]$.
   b. Here is the completed program.

      ```python
      from math import cos

      alpha = 0.7390851332
      u = 1
      n = 0
      while abs(u-alpha) > 10**(-6):
          u = cos(u)
          n = n+1
      print(n)
      ```

      **It displays ~32~**: starting from ~1~, ~32~ presses are enough.
   c. This quotient is the rate of change of the cosine function between $\alpha$ and ~x~. **Its limit is the derivative at $\alpha$, that is $-\sin\alpha\approx-0.674$.**

      So when $u_n$ is close to $\alpha$, each press multiplies the gap by about ~0.674~, and not by $k\approx0.84$. The number ~k~ is the worst case over the whole interval $[0\,;1]$. **The gap decreases faster than the inequality guarantees**: ~81~ presses are always enough, but this is not the smallest possible number.

5. A cosine is always in $[-1\,;1]$: this is true of the number $\cos t$ displayed after one press. The cosine function is even, so the cosine of this number is also that of a real number in $[0\,;1]$. By the calculation in question 3) a), it is in $[0\,;1]$.

   So from the second press onwards, we are in the situation of question 3), with a starting number in $[0\,;1]$. **The display settles at $\alpha$ whatever the starting number.**

6.
   a. The calculator displays ~0.999847695~, then ~0.999847742~, then ~0.999847742~ again. **The display has almost settled after the first press, and no longer moves from the second one onwards.** So the number $\beta$ is close to ~0.999847742~.
   b. The function $c$ is a composite function, so $c'(x)=-\dfrac{\pi}{180}\sin\left(\dfrac{\pi x}{180}\right)$. For ~x~ in $[0\,;1]$, $\dfrac{\pi x}{180}$ is in $\left[0\,;\dfrac{\pi}{2}\right]$, so its sine is between ~0~ and ~1~. We multiply by $-\dfrac{\pi}{180}$, which is negative: **$-\dfrac{\pi}{180}\leqslant c'(x)\leqslant0$**.
   c. We go through question 2) again with the function $x\mapsto c(x)+\dfrac{\pi}{180}x$. By question 6) b), its derivative is positive or zero, so it is increasing on $[0\,;1]$. Moreover, $c$ is decreasing on $[0\,;1]$. So, for all real numbers ~a~ and ~b~ in $[0\,;1]$:

      $$\left|c(a)-c(b)\right|\leqslant\dfrac{\pi}{180}\left|a-b\right|$$

      **The number ~k~ is replaced by $\dfrac{\pi}{180}\approx0.0175$.** Since $c$ is decreasing, its values on $[0\,;1]$ are between $c(1)\approx0.9998$ and $c(0)=1$: they stay in $[0\,;1]$. So we can apply this inequality to each press, with $b=\beta$. The gap from $\beta$ is multiplied by ~0.0175~ at most: **it is divided by at least ~57~ at each press**. This is why the display settles almost at once.
