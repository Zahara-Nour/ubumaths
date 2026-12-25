Set a calculator to radians. Type a number, then keep pressing the cos key: each time, the calculator replaces the number displayed by its cosine. The display ends up settling at ~0.739085~…, whatever the starting number. Why? And after how many presses?

1. The number that stops moving. For every real number ~x~, let $g(x)=\cos x-x$.
   a. Show that the equation $\cos x=x$ has a unique solution in $[0\,;1]$. It is written $\alpha$. Give two bounds for $\alpha$ that are ~0.001~ apart.
   b. Show that the equation $\cos x=x$ has no other solution in $\mathbb{R}$. You may treat ~x< -1~, $-1\leqslant x<0$ and ~x>1~ separately.
2. Two cosines are closer together than the starting numbers. Let $k=\sin 1$.
   a. Explain why, for every ~x~ in $[0\,;1]$, $0\leqslant\sin x\leqslant k<1$.
   b. Show that the function $h$ defined by $h(x)=\cos x+kx$ is increasing on $[0\,;1]$.
   c. Let ~a~ and ~b~ be two real numbers in $[0\,;1]$ such that $a\leqslant b$. Show that $0\leqslant\cos a-\cos b\leqslant k(b-a)$. Deduce that, for all real numbers ~a~ and ~b~ in $[0\,;1]$, $\left|\cos a-\cos b\right|\leqslant k\left|a-b\right|$.
3. Convergence. We start from a number $u_0$ in $[0\,;1]$. For every natural number ~n~, let $u_{n+1}=\cos(u_n)$.
   a. Show by induction that $0\leqslant u_n\leqslant1$ for every natural number ~n~.
   b. Show by induction that $\left|u_n-\alpha\right|\leqslant k^n$ for every natural number ~n~.
   c. Deduce the limit of the sequence $(u_n)$.
4. How many presses?
   a. Determine the smallest integer ~n~ such that $k^n\leqslant10^{-6}$. Interpret.
   b. We start from $u_0=1$. Complete this program so that it displays the first integer ~n~ such that $\left|u_n-\alpha\right|\leqslant10^{-6}$. Run it.

      ```python
      from math import cos

      alpha = 0.7390851332
      u = 1
      n = 0
      while abs(u-alpha) > 10**(-6):
          u = ...
          n = ...
      print(n)
      ```

   c. Determine the limit of $\dfrac{\cos x-\cos\alpha}{x-\alpha}$ as ~x~ tends to $\alpha$. Explain why fewer presses are needed than expected.
5. We now start from any real number ~t~. Show that after two presses, the number displayed is in $[0\,;1]$. Conclude.
6. In degrees, the cos key replaces ~x~ by $c(x)=\cos\left(\dfrac{\pi x}{180}\right)$. We accept that the equation $c(x)=x$ has a unique solution $\beta$ in $[0\,;1]$.
   a. Set the calculator to degrees, type ~1~, then press the cos key three times. What do you notice?
   b. Calculate $c'(x)$. Show that $-\dfrac{\pi}{180}\leqslant c'(x)\leqslant0$ for every ~x~ in $[0\,;1]$.
   c. Which number replaces ~k~ in the inequality of question 2) c)? Explain what you noticed.
