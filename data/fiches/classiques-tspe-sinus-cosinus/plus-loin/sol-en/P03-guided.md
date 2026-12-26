The derivative of $S_n$ is a sum of cosines that reduces to a very simple quotient. Its sign gives the position of the bumps, and the computer gives their height.

1.
   a. For every integer $m$, $\sin(m(-x))=-\sin(mx)$. All the terms of the sum change sign, so $S_n(-x)=-S_n(x)$: the function is **odd**.

      Moreover, $\sin(m(x+2\pi))=\sin(mx+2m\pi)=\sin(mx)$, because $m$ is an integer. No term changes, so $S_n(x+2\pi)=S_n(x)$.

   b. We have $m(\pi-x)=m\pi-mx$. As $m$ is odd, $m\pi$ equals $\pi$ plus a multiple of $2\pi$. So:

      $$\sin(m\pi-mx)=\sin(\pi-mx)=\sin(mx)$$

      This is true for each term of the sum, so **$S_n(\pi-x)=S_n(x)$**. The numbers $x$ and $\pi-x$ are symmetric about $\dfrac{\pi}{2}$: the line with equation $x=\dfrac{\pi}{2}$ is an axis of symmetry of the curve.

   c. If we know $S_n$ on $\left[0\,;\dfrac{\pi}{2}\right]$, the symmetry about $x=\dfrac{\pi}{2}$ gives it on $[0\,;\pi]$. As the function is odd, we then know it on $[-\pi\,;\pi]$, an interval of length $2\pi$. The period gives the rest.

2.
   a. The sines of $\dfrac{\pi}{2}$, $\dfrac{3\pi}{2}$, $\dfrac{5\pi}{2}$ and $\dfrac{7\pi}{2}$ are $1$, $-1$, $1$ and $-1$. So:

      $$\begin{align*} S_1\left(\dfrac{\pi}{2}\right) &= \dfrac{4}{\pi}\approx1.273 \\ S_2\left(\dfrac{\pi}{2}\right) &= \dfrac{4}{\pi}\left(1-\dfrac{1}{3}\right)\approx0.849 \\ S_3\left(\dfrac{\pi}{2}\right) &= \dfrac{4}{\pi}\left(1-\dfrac{1}{3}+\dfrac{1}{5}\right)\approx1.103 \\ S_4\left(\dfrac{\pi}{2}\right) &= \dfrac{4}{\pi}\left(1-\dfrac{1}{3}+\dfrac{1}{5}-\dfrac{1}{7}\right)\approx0.922 \end{align*}$$

      These values are alternately above and below $c\left(\dfrac{\pi}{2}\right)=1$, and they get closer to it.

   b. The sum of $n$ terms equals $\dfrac{\pi}{4}S_n\left(\dfrac{\pi}{2}\right)$. By the admitted result, $S_n\left(\dfrac{\pi}{2}\right)$ tends to $c\left(\dfrac{\pi}{2}\right)=1$. By product, the sum tends to **$\dfrac{\pi}{4}$**.

3.
   a. As $\cos(-b)=\cos(b)$ and $\sin(-b)=-\sin(b)$:

      $$\sin(a-b)=\sin(a)\cos(b)-\cos(a)\sin(b)$$

      We take $a=mx$ and $b=x$ in the two formulae, then subtract. The terms $\sin(mx)\cos(x)$ cancel out:

      $$\begin{align*} &\sin(mx+x)-\sin(mx-x) \\ &= 2\cos(mx)\sin(x) \end{align*}$$

      This is the required equality, because $mx+x=(m+1)x$ and $mx-x=(m-1)x$.

   b. The derivative of $\dfrac{\sin(3x)}{3}$ is $\dfrac{3\cos(3x)}{3}=\cos(3x)$. The same holds for the next term. So:

      $$S_3'(x)=\dfrac{4}{\pi}\left(\cos(x)+\cos(3x)+\cos(5x)\right)$$

      We apply the equality of question a) with $m=1$, $m=3$ and $m=5$:

      $$\begin{align*} 2\sin(x)\cos(x) &= \sin(2x)-\sin(0) \\ 2\sin(x)\cos(3x) &= \sin(4x)-\sin(2x) \\ 2\sin(x)\cos(5x) &= \sin(6x)-\sin(4x) \end{align*}$$

      We add them up: $\sin(2x)$ and $\sin(4x)$ disappear, and $\sin(0)=0$. Only $\sin(6x)$ remains. Multiplying by $\dfrac{4}{\pi}$, we get **$2\sin(x)S_3'(x)=\dfrac{4}{\pi}\sin(6x)$**.

   c. For any $n$, $m$ takes the values $1$, $3$, …, $2n-1$. Each line begins with the sine that the next line subtracts. All that remains is the first term of the last line, $\sin((2n-1+1)x)=\sin(2nx)$, and $-\sin(0)=0$. So:

      $$2\sin(x)S_n'(x)=\dfrac{4}{\pi}\sin(2nx)$$

      On $]0\,;\pi[$, $\sin(x)$ is not zero. We divide by $2\sin(x)$:

      $$S_n'(x)=\dfrac{2}{\pi}\times\dfrac{\sin(2nx)}{\sin(x)}$$

4.
   a. As $x$ runs through $\left]0\,;\dfrac{\pi}{2}\right]$, $4x$ runs through $]0\,;2\pi]$.

      - If $0<x<\dfrac{\pi}{4}$, then $0<4x<\pi$ and $\sin(4x)>0$.
      - If $\dfrac{\pi}{4}<x<\dfrac{\pi}{2}$, then $\pi<4x<2\pi$ and $\sin(4x)<0$.
      - $\sin(4x)=0$ for $x=\dfrac{\pi}{4}$ and for $x=\dfrac{\pi}{2}$.

   b. On $\left]0\,;\dfrac{\pi}{2}\right]$, $\sin(x)>0$, so $S_2'(x)=\dfrac{2}{\pi}\times\dfrac{\sin(4x)}{\sin(x)}$ has the sign of $\sin(4x)$. At $0$, $S_2'(0)=\dfrac{4}{\pi}(1+1)=\dfrac{8}{\pi}>0$. We calculate the values:

      $$\begin{align*} S_2\left(\dfrac{\pi}{4}\right) &= \dfrac{4}{\pi}\left(\dfrac{\sqrt{2}}{2}+\dfrac{1}{3}\times\dfrac{\sqrt{2}}{2}\right) \\ &= \dfrac{4}{\pi}\times\dfrac{2\sqrt{2}}{3} \\ &= \dfrac{8\sqrt{2}}{3\pi}\approx1.200 \end{align*}$$

      and $S_2\left(\dfrac{\pi}{2}\right)=\dfrac{4}{\pi}\times\dfrac{2}{3}=\dfrac{8}{3\pi}\approx0.849$.

      ```variation
      variable: x
      domain: 0, \frac{\pi}{4}, \frac{\pi}{2}

      sign: S_2'(x)
        0,\frac{\pi}{4}: +
        \frac{\pi}{4}: z
        \frac{\pi}{4},\frac{\pi}{2}: -
        \frac{\pi}{2}: z

      variation: S_2(x)
        0: 0, bottom
        \frac{\pi}{4}: \frac{8\sqrt{2}}{3\pi}, top
        \frac{\pi}{2}: \frac{8}{3\pi}, bottom
      ```

5.
   a. On $]0\,;\pi[$, $S_n'(x)=0$ is equivalent to $\sin(2nx)=0$, that is to $2nx=j\pi$, where $j$ is an integer. So $x=\dfrac{j\pi}{2n}$. The condition $0<x<\pi$ gives $0<j<2n$: $j$ goes from $1$ to $2n-1$. The equation has **$2n-1$ solutions**.

   b. If $0<x<\dfrac{\pi}{2n}$, then $0<2nx<\pi$, so $\sin(2nx)>0$. As $\sin(x)>0$, we have $S_n'(x)>0$: $S_n$ is **increasing** on $\left[0\,;\dfrac{\pi}{2n}\right]$.

      If $n\geqslant2$, consider $\dfrac{\pi}{2n}<x<\dfrac{\pi}{n}$. This interval is contained in $]0\,;\pi[$, and $\pi<2nx<2\pi$, so $\sin(2nx)<0$ and $S_n'(x)<0$: $S_n$ is **decreasing** just after $\dfrac{\pi}{2n}$.

6.
   a. The term added is $\dfrac{\sin(mx)}{m}$:

      ```python
      s = s + sin(m * x) / m
      ```

      The program displays, to four decimal places:

      | $n$ | $h_n$ | $n$ | $h_n$ |
      | --- | --- | --- | --- |
      | $1$ | $1.2732$ | $5$ | $1.1823$ |
      | $2$ | $1.2004$ | $10$ | $1.1798$ |
      | $3$ | $1.1884$ | $50$ | $1.1790$ |

   b. The position $\dfrac{\pi}{2n}$ tends to $0$: the bump **moves right up to the jump**. But its height does not tend to $1$. The sequence is decreasing, so all its terms are greater than or equal to its limit: the bump **always rises above $1$ by at least $0.17$**. It becomes very narrow, but never flattens.

      ```courbe
      x: -pi ; pi
      y: -2 ; 2
      grille: pi/2 ; 1
      c(x) = -1 sur ]-pi ; 0[   noir
      d(x) = 1 sur ]0 ; pi[   noir
      f(x) = 4/pi*(sin(x))   vert pointillé
      g(x) = 4/pi*(sin(x)+sin(3*x)/3)   orange
      h(x) = 4/pi*(sin(x)+sin(3*x)/3+sin(5*x)/5+sin(7*x)/7+sin(9*x)/9)   bleu
      taille: grande
      description: The square wave (black) and the sums S₁ (green dashed), S₂ (orange) and S₅ (blue) between -π and π. As n increases, the curve follows the square wave more closely, but its first bump, close to 0, still rises above 1.
      ```

      The square wave is in black, $S_1$ in green dashes, $S_2$ in orange and $S_5$ in blue.

   c. The bump is to the left of $0.1$ when $\dfrac{\pi}{2n}<0.1$, that is $n>5\pi\approx15.7$. This is true **from $n=16$ onwards**.

      There is no contradiction. In the admitted limit, $x$ is **fixed**: as soon as $n>\dfrac{\pi}{2x}$, the bump has moved to the left of $x$, and it then moves away from it as it approaches $0$. So $S_n(x)$ can tend to $1$. The height $h_n$, however, is measured at a point that **changes with $n$** and follows the bump.

   d. When $x$ increases by $2\pi$, $3x$ increases by $3\times2\pi$: the pattern of $\sin(3x)$ repeats $3$ times more often. Its frequency is $3\times440=1320$ Hz. Similarly, that of $\sin(5x)$ is $5\times440=2200$ Hz. A square wave of $440$ Hz therefore contains the frequencies $440$, $1320$, $2200$ Hz, and so on.
