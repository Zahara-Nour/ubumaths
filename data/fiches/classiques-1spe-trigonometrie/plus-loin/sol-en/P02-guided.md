We calculate the same distance in two ways, before and after a rotation: this gives $\cos(a-b)$. All the other formulae follow from it.

1. With ~a=b=0~: $\cos(0+0)=1$, but $\cos0+\cos0=2$. **The cosine of a sum is not the sum of the cosines.**

2.
   a. We have $M(\cos a\,;\sin a)$ and $N(\cos b\,;\sin b)$. So:

      $$\begin{align*} MN^2 &= (\cos b-\cos a)^2+(\sin b-\sin a)^2 \\ &= \cos^2a+\sin^2a+\cos^2b+\sin^2b \\ &\ \ \ -2\cos a\cos b-2\sin a\sin b \\ &= 2-2(\cos a\cos b+\sin a\sin b) \end{align*}$$

      We used the equality $\cos^2t+\sin^2t=1$ twice.

   b. We have $M'(\cos(a-b)\,;\sin(a-b))$ and $I(1\,;0)$. So:

      $$\begin{align*} IM'^2 &= (\cos(a-b)-1)^2+\sin^2(a-b) \\ &= 1-2\cos(a-b)+1 \\ &= 2-2\cos(a-b) \end{align*}$$

   c. The rotation preserves distances, so $IM'^2=MN^2$:

      $$\begin{align*} &2-2\cos(a-b) \\ &=2-2(\cos a\cos b+\sin a\sin b) \end{align*}$$

      Subtract ~2~, then divide by ~-2~: **$\cos(a-b)=\cos a\cos b+\sin a\sin b$**.

3.
   a. We have ~a+b=a-(-b)~, $\cos(-b)=\cos b$ and $\sin(-b)=-\sin b$. So:

      $$\cos(a+b)=\cos a\cos b-\sin a\sin b$$

   b. Apply the formula of question 2) c) to the real numbers $\dfrac{\pi}{2}-a$ and ~b~:

      $$\begin{align*} &\sin(a+b) \\ &=\cos\left(\left(\dfrac{\pi}{2}-a\right)-b\right) \\ &=\cos\left(\dfrac{\pi}{2}-a\right)\cos b+\sin\left(\dfrac{\pi}{2}-a\right)\sin b \\ &=\sin a\cos b+\cos a\sin b \end{align*}$$

   c. Replace ~b~ with ~-b~: **$\sin(a-b)=\sin a\cos b-\cos a\sin b$**.

   d. $\dfrac{\pi}{3}+\dfrac{\pi}{4}=\dfrac{4\pi}{12}+\dfrac{3\pi}{12}=\dfrac{7\pi}{12}$. So:

      $$\begin{align*} \cos\dfrac{7\pi}{12} &= \dfrac{1}{2}\times\dfrac{\sqrt{2}}{2}-\dfrac{\sqrt{3}}{2}\times\dfrac{\sqrt{2}}{2} \\ &= \dfrac{\sqrt{2}-\sqrt{6}}{4} \\ \sin\dfrac{7\pi}{12} &= \dfrac{\sqrt{3}}{2}\times\dfrac{\sqrt{2}}{2}+\dfrac{1}{2}\times\dfrac{\sqrt{2}}{2} \\ &= \dfrac{\sqrt{6}+\sqrt{2}}{4} \end{align*}$$

      The cosine is negative, as expected, because $\dfrac{7\pi}{12}$ is between $\dfrac{\pi}{2}$ and $\pi$.

4.
   a. With ~b=a~, the formula for $\sin(a+b)$ gives $\sin(2a)=2\sin a\cos a$, and the one for $\cos(a+b)$ gives $\cos(2a)=\cos^2a-\sin^2a$. Replace $\sin^2a$ with $1-\cos^2a$, or $\cos^2a$ with $1-\sin^2a$:

      $$\begin{align*} \cos(2a) &= \cos^2a-(1-\cos^2a) \\ &= 2\cos^2a-1 \\ \cos(2a) &= (1-\sin^2a)-\sin^2a \\ &= 1-2\sin^2a \end{align*}$$

   b. Expand the right-hand side:

      $$\begin{align*} &\sqrt{2}\cos\left(x-\dfrac{\pi}{4}\right) \\ &=\sqrt{2}\left(\cos x\times\dfrac{\sqrt{2}}{2}+\sin x\times\dfrac{\sqrt{2}}{2}\right) \\ &=\cos x+\sin x \end{align*}$$

      A cosine is at most ~1~, so $\cos x+\sin x\leqslant\sqrt{2}$. Equality holds for $x=\dfrac{\pi}{4}$, because $\cos0=1$. **The maximum is $\sqrt{2}$, reached at $\dfrac{\pi}{4}$.**

5.
   a. Since $2\sin\alpha\cos\alpha=\sin(2\alpha)$:

      $$d(\alpha)=\dfrac{v^2\sin(2\alpha)}{g}$$

      The number $\dfrac{v^2}{g}$ is positive and does not depend on $\alpha$. So the distance is greatest when $\sin(2\alpha)=1$. But $0<2\alpha<\pi$, so $2\alpha=\dfrac{\pi}{2}$ and **$\alpha=\dfrac{\pi}{4}$**, that is, $45^\circ$.

   b. We have $2\left(\dfrac{\pi}{2}-\alpha\right)=\pi-2\alpha$, and $\sin(\pi-2\alpha)=\sin(2\alpha)$. So $d\left(\dfrac{\pi}{2}-\alpha\right)=d(\alpha)$: a low kick and a high kick can land in the same place.

   c. For ~v=20~, $\dfrac{v^2}{g}=\dfrac{400}{9.81}$.

      - For $45^\circ$, $\sin90^\circ=1$: the distance is about ~40.8~ m.
      - For $30^\circ$, $\sin60^\circ=\dfrac{\sqrt{3}}{2}$: the distance is about ~35.3~ m.
      - For $60^\circ$, the distance is the same, ~35.3~ m, because $60^\circ=90^\circ-30^\circ$.

6.
   a. Let $k=\cos a$. Then $\cos(2a)=2k^2-1$ and $\sin(2a)\sin a=2\sin^2a\cos a=2(1-k^2)k$. Apply the formula for $\cos(a+b)$ to the real numbers ~2a~ and ~a~:

      $$\begin{align*} \cos(3a) &= \cos(2a)\cos a-\sin(2a)\sin a \\ &= (2k^2-1)k-2(1-k^2)k \\ &= 2k^3-k-2k+2k^3 \\ &= 4k^3-3k \\ &= 4\cos^3a-3\cos a \end{align*}$$

   b. For $a=\dfrac{\pi}{9}$, we have $3a=\dfrac{\pi}{3}$ and $\cos(3a)=\dfrac{1}{2}$. So $4c^3-3c=\dfrac{1}{2}$. Multiplying by ~2~ gives ~8c^3-6c=1~, that is, ~8c^3-6c-1=0~: **~c~ is a solution of the equation**. Check with a calculator: $c\approx0.9397$.
