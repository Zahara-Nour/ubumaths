The idea: when the result is proportional to the number tried, multiplying the trial number by the right factor is enough to correct the error.

1.
   a. The seventh of ~7~ is ~1~, and ~7+1=8~. To go from ~8~ to ~19~, we must **multiply by $\dfrac{19}{8}$**.
   b. We multiply the trial number:

      $$7\times\dfrac{19}{8}=\dfrac{133}{8}=16.625$$

      Check: the seventh of $\dfrac{133}{8}$ is $\dfrac{19}{8}$, and:

      $$\dfrac{133}{8}+\dfrac{19}{8}=\dfrac{152}{8}=19$$

      **The quantity is $\dfrac{133}{8}$**, that is ~16.625~.

   c. The quarter of ~4~ is ~1~, and ~4+1=5~. To go from ~5~ to ~15~, we multiply by ~3~. So the quantity is ~4*3=12~. Check: ~12+3=15~. **The quantity is ~12~.**

2.
   a. The seventh of ~x~ is $\dfrac{x}{7}$. The equation is $x+\dfrac{x}{7}=19$.
   b. We collect the terms in ~x~, writing $x=\dfrac{7}{7}x$:

      $$\begin{align*} x+\dfrac{x}{7} &= 19 \\ \dfrac{8}{7}x &= 19 \\ x &= 19\times\dfrac{7}{8} \\ x &= \dfrac{133}{8} \end{align*}$$

      **The solution is $\dfrac{133}{8}$**: this is indeed the quantity found in question 1) b).

3.
   a. Problem 24: $a=\dfrac{8}{7}$ and ~c=19~. Problem 26: $x+\dfrac{x}{4}=\dfrac{5}{4}x$, so $a=\dfrac{5}{4}$ and ~c=15~.
   b. We get $at$. This number is not zero, because ~a~ and ~t~ are not zero. To get ~c~, we must multiply by $\dfrac{c}{at}$.
   c. The method multiplies the trial number ~t~ by this number. It gives:

      $$t\times\dfrac{c}{at}=\dfrac{c}{a}$$

      But ~a~ is not zero, so the solution of $ax=c$ is $\dfrac{c}{a}$. **The method always gives the solution**: the trial number ~t~ has disappeared from the result.

4.
   a. With the trial number ~7~, we get ~7+1+3=11~. To go from ~11~ to ~19~, we multiply by $\dfrac{19}{11}$. The method gives:

      $$7\times\dfrac{19}{11}=\dfrac{133}{11}$$

      Now we solve the equation:

      $$\begin{align*} x+\dfrac{x}{7}+3 &= 19 \\ \dfrac{8}{7}x &= 16 \\ x &= 16\times\dfrac{7}{8} \\ x &= 14 \end{align*}$$

      Check: ~14+2+3=19~. The equation has only one solution, ~14~, and $\dfrac{133}{11}$ is not equal to ~14~, because ~14*11=154~. **The method fails: the solution is ~14~.**

   b. With the trial number ~5~, we get ~5^2=25~. To go from ~25~ to ~100~, we multiply by ~4~. The method gives ~5*4=20~. But ~20^2=400~: **~20~ is not the solution**. The positive number whose square is ~100~ is ~10~.
   c. The proof in question 3) uses the form $ax=c$: the result of a trial ~t~ must be $at$. Here, the first equation has the extra number ~3~, and the second one contains ~x^2~. The result is no longer proportional to the number tried.

5.
   a. Trial ~7~: we get ~7+1+3=11~, so $E_1=11-19=-8$. Trial ~21~: we get ~21+3+3=27~, so $E_2=27-19=8$. The formula gives:

      $$\begin{align*} \dfrac{7\times8-21\times(-8)}{8-(-8)} &= \dfrac{56+168}{16} \\ &= \dfrac{224}{16} \\ &= 14 \end{align*}$$

      **We find the solution ~14~ again.**

   b. We subtract the two gaps. The numbers ~b~ and ~c~ cancel out:

      $$\begin{align*} E_2-E_1 &= (ax_2+b-c)-(ax_1+b-c) \\ &= ax_2-ax_1 \\ &= a(x_2-x_1) \end{align*}$$

      This number is not zero, because ~a~ is not zero and the two trials are different.

   c. We replace the gaps by their expressions, then we expand:

      $$\begin{align*} x_1E_2 &= ax_1x_2+x_1(b-c) \\ x_2E_1 &= ax_1x_2+x_2(b-c) \end{align*}$$

      We subtract. The terms $ax_1x_2$ cancel out:

      $$\begin{align*} x_1E_2-x_2E_1 &= x_1(b-c)-x_2(b-c) \\ &= (x_1-x_2)(b-c) \end{align*}$$

   d. We replace the numerator and the denominator. Then we use $x_1-x_2=-(x_2-x_1)$, and we simplify by $x_2-x_1$, which is not zero:

      $$\begin{align*} \dfrac{(x_1-x_2)(b-c)}{a(x_2-x_1)} &= \dfrac{-(b-c)}{a} \\ &= \dfrac{c-b}{a} \end{align*}$$

      But $ax+b=c$ is equivalent to $ax=c-b$, so to $x=\dfrac{c-b}{a}$, because ~a~ is not zero. **The formula does give the solution.**

6.
   a. We expand:

      $$\begin{align*} 5x-8-(2x+31) &= 5x-8-2x-31 \\ &= 3x-39 \end{align*}$$

      The equation ~5x-8=2x+31~ is equivalent to ~3x-39=0~. It has the form $ax+b=c$, with ~a=3~, ~b=-39~ and ~c=0~. Since ~a~ is not zero, the method of two trials applies.

   b. We work out the second gap, then we use the formula of question 5).

      ```python
      def ecart(x):
          return 5 * x - 8 - (2 * x + 31)

      def double_essai(x1, x2):
          E1 = ecart(x1)
          E2 = ecart(x2)
          return (x1 * E2 - x2 * E1) / (E2 - E1)
      ```

   c. The gaps are ~3*10-39=-9~ and ~3*20-39=21~. The formula gives:

      $$\begin{align*} \dfrac{10\times21-20\times(-9)}{21-(-9)} &= \dfrac{210+180}{30} \\ &= \dfrac{390}{30} \\ &= 13 \end{align*}$$

      Check: ~5*13-8=57~ and ~2*13+31=57~. **The solution is ~13~.** Python displays `13.0`.

   d. The two trials are equal, so the two gaps are equal too, and `E2 - E1` is `0`. Python displays an error, because **we cannot divide by ~0~**. The two trials must be different.
