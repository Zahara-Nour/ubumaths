We show that each press of the key brings the number displayed closer to $\alpha$, and we measure by how much.

1. Let $g(x)=\cos x-x$; we look for the zeros of ~g~.

   **On $[0\,;1]$**: $g'(x)=-\sin x-1<0$, because $\sin x\geqslant0$. The function ~g~ is continuous and strictly decreasing, with $g(0)=1>0$ and $g(1)=\cos 1-1<0$. By the corollary of the intermediate value theorem, it is zero exactly once.

   **If ~x>1~ or ~x< -1~**: $\cos x$ is between ~-1~ and ~1~, so $\cos x\neq x$.

   **If $-1\leqslant x<0$**: ~x~ is in $\left]-\dfrac{\pi}{2}\,;0\right[$, so $\cos x>0>x$.

   **So the equation $\cos x=x$ has a unique solution $\alpha$ in $\mathbb{R}$, and it is in $[0\,;1]$.** The calculator gives $g(0.739)>0$ and $g(0.740)<0$: **$0.739<\alpha<0.740$**.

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

2. Since $1<\dfrac{\pi}{2}$, the sine function is strictly increasing on $[0\,;1]$: for every ~x~ in $[0\,;1]$, $0\leqslant\sin x\leqslant k$. So $h'(x)=-\sin x+k\geqslant0$: $h$ is increasing on $[0\,;1]$.

   Let ~a~ and ~b~ be two real numbers in $[0\,;1]$ such that $a\leqslant b$. Then $h(a)\leqslant h(b)$:

   $$\begin{align*} \cos a+ka &\leqslant \cos b+kb \\ \cos a-\cos b &\leqslant k(b-a) \end{align*}$$

   Moreover, the cosine function is decreasing on $[0\,;1]$, so $\cos a-\cos b\geqslant0$. Hence $\left|\cos a-\cos b\right|\leqslant k\left|a-b\right|$. If ~a>b~, we swap ~a~ and ~b~, which does not change the absolute values. **The inequality is true for all real numbers ~a~ and ~b~ in $[0\,;1]$.**

3.
   a. **The terms stay in $[0\,;1]$.** This is true for $u_0$. If $0\leqslant u_n\leqslant1$, then $\cos 1\leqslant\cos(u_n)\leqslant1$, because the cosine function is decreasing on $[0\,;1]$. Now $\cos 1>0$, so $0\leqslant u_{n+1}\leqslant1$. By induction, all the terms are in $[0\,;1]$.

      **The gap from $\alpha$.** We show by induction that $\left|u_n-\alpha\right|\leqslant k^n$ for every natural number ~n~. For ~n=0~, $u_0$ and $\alpha$ are in $[0\,;1]$, so $\left|u_0-\alpha\right|\leqslant1=k^0$. If the inequality is true for a natural number ~n~, we apply question 2) to $u_n$ and $\alpha$, with $\alpha=\cos\alpha$:

      $$\begin{align*} \left|u_{n+1}-\alpha\right| &= \left|\cos(u_n)-\cos\alpha\right| \\ &\leqslant k\left|u_n-\alpha\right| \\ &\leqslant k\times k^n=k^{n+1} \end{align*}$$

      So the inequality is true for ~n+1~, and by induction for every natural number ~n~.

      Now $0<\sin 1<\sin\dfrac{\pi}{2}$, so $0<k<1$ and $k^n$ tends to ~0~. By the squeeze theorem, **the sequence $(u_n)$ converges to $\alpha$**.

      **The number of presses.** It is enough that $k^n\leqslant10^{-6}$, that is $n\ln k\leqslant\ln(10^{-6})$. Since $\ln k<0$:

      $$n\geqslant\dfrac{\ln(10^{-6})}{\ln k}\approx80.04$$

      **We are sure of the result after ~81~ presses.** In practice, fewer are often needed: starting from ~1~, a loop in Python shows that ~32~ presses are enough. Near $\alpha$, the derivative of the cosine is close to $-\sin\alpha\approx-0.674$, so each press multiplies the gap by about ~0.674~, and not by $k\approx0.84$.
   b. The number $u_1=\cos(u_0)$ is in $[-1\,;1]$. The cosine function is even, so $u_2=\cos(u_1)$ is also the cosine of a real number in $[0\,;1]$: it is between $\cos 1$ and ~1~, so it is in $[0\,;1]$. From $u_2$ onwards, we are in the situation of question 3) a). **The sequence converges to $\alpha$ whatever the starting number.**

4. The calculator displays ~0.999847695~, then ~0.999847742~, then ~0.999847742~ again. **The display no longer moves from the second press onwards.**

   We go through the reasoning again with the function $c$. Its derivative is $c'(x)=-\dfrac{\pi}{180}\sin\left(\dfrac{\pi x}{180}\right)$. For ~x~ in $[0\,;1]$, this sine is between ~0~ and ~1~, so:

   $$-\dfrac{\pi}{180}\leqslant c'(x)\leqslant0$$

   So the function $c$ is decreasing on $[0\,;1]$, and the function $x\mapsto c(x)+\dfrac{\pi}{180}x$ is increasing there. As in question 2), for all real numbers ~a~ and ~b~ in $[0\,;1]$:

   $$\left|c(a)-c(b)\right|\leqslant\dfrac{\pi}{180}\left|a-b\right|$$

   Since $c$ is decreasing, its values on $[0\,;1]$ are between $c(1)\approx0.9998$ and $c(0)=1$: they stay in $[0\,;1]$. So we can apply this inequality to each press, with $b=\beta$. Now $\dfrac{\pi}{180}\approx0.0175$. **So the gap from $\beta$ is divided by at least ~57~ at each press**: the display settles almost at once.
