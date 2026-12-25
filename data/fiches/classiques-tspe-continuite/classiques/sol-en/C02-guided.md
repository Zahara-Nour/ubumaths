We study the difference between the temperatures at two opposite points: it changes sign when the two points are swapped, so it is zero somewhere.

1.
   a. The equality ~g(x)=0~ means $T(x+\pi)=T(x)$: **the temperature is the same at the point located by ~x~ and at the opposite point**, located by $x+\pi$.

      If ~x~ is in $[0\,;\pi]$, then $x+\pi$ is in $[\pi\,;2\pi]$: ~g(x)~ exists. The function $x\mapsto T(x+\pi)$ is continuous, as a composite of continuous functions. **So ~g~ is continuous on $[0\,;\pi]$**, as a difference of continuous functions.

   b. We calculate $g(0)=T(\pi)-T(0)$ and $g(\pi)=T(2\pi)-T(\pi)$. Now $T(2\pi)=T(0)$, so:

      $$g(\pi)=T(0)-T(\pi)=-g(0)$$

   c. The function ~g~ is continuous on $[0\,;\pi]$. The numbers ~g(0)~ and $g(\pi)$ are opposites, so ~0~ lies between them. By the intermediate value theorem, there is a real number ~c~ in $[0\,;\pi]$ such that ~g(c)=0~, that is, $T(c+\pi)=T(c)$.

      **The points located by ~c~ and $c+\pi$ are opposite and have the same temperature.**

2.
   a. For every real number ~x~, $\cos(x+\pi)=-\cos(x)$ and $\sin(2(x+\pi))=\sin(2x+2\pi)=\sin(2x)$. So:

      $$\begin{align*} T(x+\pi) &= 26-3\cos(x)+2\sin(2x) \\ g(x) &= T(x+\pi)-T(x) \\ &= -3\cos(x)-3\cos(x) \\ &= -6\cos(x) \end{align*}$$

   b. On $[0\,;\pi]$, the cosine is zero only at $\dfrac{\pi}{2}$. So ~g(x)=0~ is equivalent to $x=\dfrac{\pi}{2}$. The opposite point is located by $\dfrac{\pi}{2}+\pi=\dfrac{3\pi}{2}$. We calculate:

      $$\begin{align*} T\left(\dfrac{\pi}{2}\right) &= 26+3\times0+2\sin(\pi)=26 \\ T\left(\dfrac{3\pi}{2}\right) &= 26+3\times0+2\sin(3\pi)=26 \end{align*}$$

      Each pair of opposite points contains a point located by an angle in $[0\,;\pi]$, so we have found them all. **There is only one pair: the points located by $\dfrac{\pi}{2}$ and $\dfrac{3\pi}{2}$, where the temperature is ~26~ °C.**

   c. **Yes.** If ~T~ is constant, for example equal to ~25~, all the pairs of opposite points are suitable.

3.
   a. When ~x~ tends to $\pi$ from below, ~T(x)~ is equal to ~20~, so it tends to ~20~. But $T(\pi)=30$. **The function ~T~ is not continuous at $\pi$.**
   b. If $0\leqslant x<\pi$, then $\pi\leqslant x+\pi<2\pi$, so ~g(x)=30-20=10~. Moreover, $g(\pi)=T(2\pi)-T(\pi)=20-30=-10$. The function ~g~ is never zero: **there are no two opposite points with the same temperature**.

      This is not a contradiction: the proof in question 1) c) uses the continuity of ~T~, and here ~T~ is not continuous. The number ~0~ does lie between ~g(0)=10~ and $g(\pi)=-10$, but ~g~ jumps from ~10~ to ~-10~ without passing through ~0~.

4.
   a. When we add $2\pi$ to the angle, we go all the way round and **come back to the same point on the equator**: so the temperature is the same.
   b. We write the four differences:

      $$\begin{align*} q(0) &= T\left(\dfrac{\pi}{2}\right)-T(0) \\ q\left(\dfrac{\pi}{2}\right) &= T(\pi)-T\left(\dfrac{\pi}{2}\right) \\ q(\pi) &= T\left(\dfrac{3\pi}{2}\right)-T(\pi) \\ q\left(\dfrac{3\pi}{2}\right) &= T(2\pi)-T\left(\dfrac{3\pi}{2}\right) \end{align*}$$

      When we add them, the terms cancel out: $T(2\pi)-T(0)$ is left, which is equal to ~0~. **The sum of the four numbers is zero.**

   c. **No.** The sum of four strictly positive numbers is strictly positive, and the sum of four strictly negative numbers is strictly negative. But this sum is zero.
   d. The function ~q~ is continuous on $\mathbb{R}$, as a difference of continuous functions. There are two cases.

      **One of the four numbers is zero.** Then ~q~ is zero at one of the real numbers ~0~, $\dfrac{\pi}{2}$, $\pi$, $\dfrac{3\pi}{2}$.

      **None of them is zero.** They do not all have the same sign, so one is strictly negative and another is strictly positive. Between the two corresponding real numbers, ~q~ is continuous and ~0~ is an intermediate value. By the intermediate value theorem, ~q~ is zero somewhere.

      In both cases, there is a real number ~s~ such that ~q(s)=0~, that is, $T\left(s+\dfrac{\pi}{2}\right)=T(s)$. **The points located by ~s~ and $s+\dfrac{\pi}{2}$ are a quarter turn apart and have the same temperature.**

      **Remark.** The same proof works for a third of a turn, with three numbers whose sum is zero. It also works for the pressure, and on any circle drawn around the Earth.
