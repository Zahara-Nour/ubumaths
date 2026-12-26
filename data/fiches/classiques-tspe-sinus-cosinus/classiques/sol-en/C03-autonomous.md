The angle is hard to study directly. We use its sine, which we get by calculating an area in two ways.

1. The triangles ~OHA~ and ~OHB~ are right-angled at ~H~. By Pythagoras' theorem, $OA=\sqrt{x^2+1}$ and $OB=\sqrt{x^2+16}$.

   We also calculate the area of the triangle ~OAB~ with the base ~AB=3~ and the height ~OH=x~: it is equal to $\dfrac{3x}{2}$. We set the two expressions equal: $OA\times OB\times\sin\theta=3x$. So:

   $$\sin\theta=\dfrac{3x}{\sqrt{x^2+1}\,\sqrt{x^2+16}}$$

2. The angle ~\theta~ is part of the acute angle $\widehat{HOB}$, so $0<\theta<\dfrac{\pi}{2}$. On this interval, the sine function is strictly increasing and positive. So ~\theta~ is greatest exactly when $\sin^2\theta$ is greatest. We calculate this square, then divide the numerator and the denominator by ~x^2~:

   $$\begin{align*} \sin^2\theta &= \dfrac{9x^2}{x^4+17x^2+16} \\ &= \dfrac{9}{x^2+17+\frac{16}{x^2}} \end{align*}$$

   So it is enough to look for the minimum of $f(x)=x^2+17+\dfrac{16}{x^2}$, which is strictly positive:

   $$\begin{align*} f'(x) &= 2x-\dfrac{32}{x^3}=\dfrac{2(x^4-16)}{x^3} \\ &= \dfrac{2(x-2)(x+2)(x^2+4)}{x^3} \end{align*}$$

   For ~x>0~, ~f'(x)~ has the sign of ~x-2~: ~f~ is decreasing on $]0\,;2]$, then increasing on $[2\,;+\infty[$. Its minimum is $f(2)=4+17+4=25$.

   **You should stand ~2~ m from the wall.** Then $\sin^2\theta=\dfrac{9}{25}$, and $\sin\theta>0$, so **$\sin\theta=\dfrac{3}{5}$**. The calculator gives **$\theta\approx36.9^\circ$**.

3. The same calculation, with $OA=\sqrt{x^2+a^2}$, $OB=\sqrt{x^2+b^2}$ and ~AB=b-a~, gives:

   $$\begin{align*} \sin^2\theta &= \dfrac{(b-a)^2x^2}{(x^2+a^2)(x^2+b^2)} \\ &= \dfrac{(b-a)^2}{x^2+a^2+b^2+\frac{a^2b^2}{x^2}} \end{align*}$$

   Let $F(x)$ be the denominator:

   $$F'(x)=2x-\dfrac{2a^2b^2}{x^3}=\dfrac{2(x^2-ab)(x^2+ab)}{x^3}$$

   For ~x>0~, $F'(x)$ has the sign of ~x^2-ab~: negative before $\sqrt{ab}$, positive after it. **So the best distance is $\sqrt{ab}$.** The minimum of ~F~ is:

   $$F(\sqrt{ab})=ab+a^2+b^2+ab=(a+b)^2$$

   So $\sin^2\theta=\dfrac{(b-a)^2}{(b+a)^2}$. Since $\sin\theta>0$ and ~b>a~, we get **$\sin\theta=\dfrac{b-a}{b+a}$**.

4. Seen from above, the situation is the same: the line of the posts plays the part of the wall, and the try that of the point ~H~. We take ~a=10~ and ~b=10+5.6=15.6~:

   $$\sqrt{10\times15.6}=\sqrt{156}\approx12.5$$

   **The kicker should move back about ~12.5~ m.** Then:

   $$\sin\theta=\dfrac{15.6-10}{15.6+10}=\dfrac{5.6}{25.6}=0.21875$$

   **The angle is about $12.6^\circ$.** We are only looking for the largest angle here: the length of the kick and the height of the crossbar are not taken into account.
