The idea: an average speed is worked out from the total distance and the total time, never directly from the speeds.

1.
   a. The way there takes ~120/60=2~ h, and the way back ~120/40=3~ h. The driver covers ~240~ km in ~5~ h, and ~240/5=48~: **the average speed is ~48~ km/h**.
   b. The way there is ~d~ km long, with ~d>0~. The total time, in hours, is:

      $$\begin{align*} \dfrac{d}{a}+\dfrac{d}{b} &= \dfrac{db}{ab}+\dfrac{da}{ab} \\ &= \dfrac{d(a+b)}{ab} \end{align*}$$

      We divide the total distance ~2d~ by this time:

      $$\begin{align*} V &= 2d\times\dfrac{ab}{d(a+b)} \\ &= \dfrac{2ab}{a+b} \end{align*}$$

      The number ~d~ has disappeared: **the average speed does not depend on the length of the way there**.

2. Let ~x~ be the speed on the way back, in km/h, with ~x>0~. With ~a=60~ and ~b=x~, we have:

   $$V=\dfrac{120x}{60+x}$$

   **For ~V=50~.** The denominator ~60+x~ is not zero, so we can multiply by ~60+x~:

   $$\begin{align*} \dfrac{120x}{60+x} &= 50 \\ 120x &= 50(60+x) \\ 120x &= 3000+50x \\ 70x &= 3000 \\ x &= \dfrac{300}{7} \end{align*}$$

   This number is indeed positive. **The speed on the way back must be $\dfrac{300}{7}$ km/h**, that is about ~42.9~ km/h.

   **For ~V>=72~.** Since ~60+x>0~, we can multiply the inequality by ~60+x~ without changing its direction:

   $$\begin{align*} \dfrac{120x}{60+x} &\geqslant 72 \\ 120x &\geqslant 72(60+x) \\ 120x &\geqslant 4320+72x \\ 48x &\geqslant 4320 \\ x &\geqslant 90 \end{align*}$$

   **The speed on the way back must be ~90~ km/h or more.**

3. **The case ~V=80~.** Let ~x~ be the speed on the way back, in km/h, with ~x>0~. The denominator ~40+x~ is not zero:

   $$\begin{align*} \dfrac{80x}{40+x} &= 80 \\ 80x &= 80(40+x) \\ 80x &= 3200+80x \\ 0 &= 3200 \end{align*}$$

   This last equality is false. **The equation has no solution: it is impossible.** If the way there is ~120~ km long, the ~240~ km would have to be covered in ~240/80=3~ h. But the way there already takes ~120/40=3~ h.

   **The general case.** Since ~a+b>0~, we can multiply by ~a+b~ without changing the direction. Since ~2a>0~, we can then divide by ~2a~ without changing the direction. So the following inequalities are equivalent:

   $$\begin{align*} \dfrac{2ab}{a+b} &< 2a \\ 2ab &< 2a(a+b) \\ b &< a+b \\ 0 &< a \end{align*}$$

   The last one is true, so the first one is true too: **we always have ~V<2a~**.

4. We work out the difference, writing the two numbers over the denominator ~2(a+b)~:

   $$\begin{align*} \dfrac{a+b}{2}-\dfrac{2ab}{a+b} &= \dfrac{(a+b)^2-4ab}{2(a+b)} \\ &= \dfrac{a^2+2ab+b^2-4ab}{2(a+b)} \\ &= \dfrac{a^2-2ab+b^2}{2(a+b)} \\ &= \dfrac{(a-b)^2}{2(a+b)} \end{align*}$$

   A square is positive or zero, and ~2(a+b)>0~. So the difference is positive or zero: **$V\leqslant\dfrac{a+b}{2}$**.

   It is zero if and only if ~(a-b)^2=0~, that is ~a=b~. **They are equal if and only if the two speeds are equal.** In question 1) a), we do find ~48~, which is less than the mean ~50~: more time is spent at the slower speed.
