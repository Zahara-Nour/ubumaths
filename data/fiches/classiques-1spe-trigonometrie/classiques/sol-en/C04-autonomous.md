The isosceles triangle ~ACD~ produces half of the original angle, in a right-angled triangle ~DBC~ whose sides can all be calculated.

1. In the triangle ~ABC~, right-angled at ~B~, $\sin\dfrac{\pi}{6}=\dfrac{BC}{AC}=\dfrac{1}{2}$, so ~AC=2~, then $AB=2\cos\dfrac{\pi}{6}=\sqrt{3}$.

   The points ~D~, ~A~, ~B~ lie on a line in this order, so $\widehat{CAD}=\pi-\dfrac{\pi}{6}=\dfrac{5\pi}{6}$. The triangle ~ACD~ is isosceles with ~AC=AD~, so $\widehat{ADC}=\dfrac{1}{2}\left(\pi-\dfrac{5\pi}{6}\right)=\dfrac{\pi}{12}$.

   In the triangle ~DBC~, right-angled at ~B~, $DB=2+\sqrt{3}$ and ~BC=1~. By Pythagoras' theorem:

   $$\begin{align*} DC^2 &= (2+\sqrt{3})^2+1 \\ &= 8+4\sqrt{3} \end{align*}$$

   Now $(\sqrt{6}+\sqrt{2})^2=6+2\sqrt{12}+2=8+4\sqrt{3}$. Both numbers are positive, so $DC=\sqrt{6}+\sqrt{2}$.

   We multiply the numerator and the denominator by $\sqrt{6}-\sqrt{2}$, using $(\sqrt{6}+\sqrt{2})(\sqrt{6}-\sqrt{2})=4$:

   $$\begin{align*} \cos\dfrac{\pi}{12} &= \dfrac{DB}{DC}=\dfrac{2+\sqrt{3}}{\sqrt{6}+\sqrt{2}} \\ &= \dfrac{(2+\sqrt{3})(\sqrt{6}-\sqrt{2})}{4} \\ &= \dfrac{2\sqrt{6}-2\sqrt{2}+3\sqrt{2}-\sqrt{6}}{4} \\ &= \dfrac{\sqrt{6}+\sqrt{2}}{4} \end{align*}$$

   Similarly:

   $$\sin\dfrac{\pi}{12}=\dfrac{BC}{DC}=\dfrac{1}{\sqrt{6}+\sqrt{2}}=\dfrac{\sqrt{6}-\sqrt{2}}{4}$$

2. We compare each angle with $\dfrac{\pi}{12}$, then read the symmetries on the unit circle.

   $\dfrac{5\pi}{12}=\dfrac{\pi}{2}-\dfrac{\pi}{12}$, so:

   $$\cos\dfrac{5\pi}{12}=\sin\dfrac{\pi}{12}=\dfrac{\sqrt{6}-\sqrt{2}}{4}$$

   $\dfrac{11\pi}{12}=\pi-\dfrac{\pi}{12}$, so:

   $$\cos\dfrac{11\pi}{12}=-\cos\dfrac{\pi}{12}=-\dfrac{\sqrt{6}+\sqrt{2}}{4}$$

   $\dfrac{13\pi}{12}=\pi+\dfrac{\pi}{12}$, so:

   $$\sin\dfrac{13\pi}{12}=-\sin\dfrac{\pi}{12}=\dfrac{\sqrt{2}-\sqrt{6}}{4}$$

3. Now $\widehat{CAD}=\pi-x$, so $\widehat{ADC}=\dfrac{x}{2}$. As ~AC=1~, we have $AB=\cos x$, $BC=\sin x$ and $DB=1+\cos x$. By Pythagoras' theorem:

   $$\begin{align*} DC^2 &= (1+\cos x)^2+\sin^2 x \\ &= 1+2\cos x+\cos^2 x+\sin^2 x \\ &= 2+2\cos x \end{align*}$$

   In the triangle ~DBC~, $\cos\dfrac{x}{2}=\dfrac{DB}{DC}$. As $1+\cos x>0$:

   $$\cos^2\dfrac{x}{2}=\dfrac{(1+\cos x)^2}{2(1+\cos x)}=\dfrac{1+\cos x}{2}$$

   With $x=\dfrac{\pi}{4}$, we obtain $\cos^2\dfrac{\pi}{8}=\dfrac{2+\sqrt{2}}{4}$, then $\sin^2\dfrac{\pi}{8}=1-\dfrac{2+\sqrt{2}}{4}=\dfrac{2-\sqrt{2}}{4}$. The cosine and the sine are positive, so:

   $$\cos\dfrac{\pi}{8}=\dfrac{\sqrt{2+\sqrt{2}}}{2}$$

   $$\sin\dfrac{\pi}{8}=\dfrac{\sqrt{2-\sqrt{2}}}{2}$$

4. Let ~O~ be the centre of the circle, and ~M~ and ~N~ two consecutive vertices: $\widehat{MON}=\dfrac{2\pi}{12}=\dfrac{\pi}{6}$. The height from ~O~ divides the isosceles triangle ~OMN~ into two right-angled triangles with hypotenuse ~1~ and angle $\dfrac{\pi}{12}$ at ~O~. **So the side is $2\sin\dfrac{\pi}{12}=\dfrac{\sqrt{6}-\sqrt{2}}{2}$.**

   The height from ~M~ is $OM\sin\dfrac{\pi}{6}=\dfrac{1}{2}$ and ~ON=1~, so the area of the triangle ~OMN~ is $\dfrac{1}{4}$. The area of the polygon is $12\times\dfrac{1}{4}$, that is **exactly ~3~**. It is contained in the disc of radius ~1~, whose area is $\pi$, and does not fill it: **$\pi>3$**.
