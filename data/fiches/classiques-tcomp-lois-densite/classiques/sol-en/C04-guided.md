Two random times make one random point in a square: the probability becomes an area.

1.
   a. They meet if their arrivals are at most ~15~ minutes apart. So Basile must arrive **between 12:05 and 12:35**. This interval lasts ~30~ minutes, so the probability is $\dfrac{30}{60}=\dfrac{1}{2}$.
   b. The meeting time starts at 12:00. So Basile must arrive **between 12:00 and 12:20**, and the probability is $\dfrac{20}{60}=\dfrac{1}{3}$. **Arriving too early reduces the chances of meeting.**

2.
   a. If Ada arrives first, she waits for ~15~ minutes: they meet if $Y\leqslant X+15$. If Basile arrives first, they meet if $X\leqslant Y+15$, that is $X-15\leqslant Y$. In the first case, the inequality $X-15\leqslant Y$ is also true, because $X\leqslant Y$. In the second, $Y\leqslant X+15$ is also true, because $Y\leqslant X$. **So they meet if and only if $X-15\leqslant Y\leqslant X+15$.**

   b. We draw the lines with equations $y=x+15$ and $y=x-15$. The point ~M~ must be between them, in the coloured strip.

      ```figure
      fenetre: -9 ; 68 ; -11 ; 68
      taille: moyenne
      description: The square of side 60. The strip between the lines with equations y = x − 15 and y = x + 15 is coloured blue. Two white isosceles right-angled triangles remain, at the top left and at the bottom right, whose perpendicular sides measure 45.
      ---
      polygone(point(0, 0, visible=faux), point(15, 0, visible=faux), point(60, 45, visible=faux), point(60, 60, visible=faux), point(45, 60, visible=faux), point(0, 15, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.3)
      polygone(point(0, 0, visible=faux), point(60, 0, visible=faux), point(60, 60, visible=faux), point(0, 60, visible=faux), couleur="noir", epaisseur=2)
      texte(0, -3.5, "0", couleur="noir")
      texte(15, -3.5, "15", couleur="noir")
      texte(60, -3.5, "60", couleur="noir")
      texte(-4, 15, "15", couleur="noir")
      texte(-4, 60, "60", couleur="noir")
      texte(37.5, 4, "45", couleur="orange")
      texte(55.5, 22.5, "45", couleur="orange")
      texte(4.5, 37.5, "45", couleur="orange")
      texte(22.5, 56, "45", couleur="orange")
      texte(30, 30, "they meet", couleur="bleu")
      texte(30, -8.5, "X: Ada's arrival", couleur="noir")
      texte(17, 64.5, "Y: Basile's arrival", couleur="noir")
      ```

3.
   a. The region that is not coloured is made up of two isosceles right-angled triangles. The perpendicular sides measure ~60-15=45~. The total area is:

      $$2\times\dfrac{45\times 45}{2}=45^2=2025$$

   b. The area of the square is $60^2=3600$. The probability of not meeting is $\dfrac{2025}{3600}=\dfrac{9}{16}$, so the probability of meeting is:

      $$1-\dfrac{9}{16}=\dfrac{7}{16}=0.4375$$

      **The two friends meet with probability $\dfrac{7}{16}$: this is less than one chance in two.**

4.
   a. We use the same reasoning with ~a~ instead of ~15~. The two triangles to remove are isosceles right-angled triangles, of side ~60-a~, and their total area is $(60-a)^2$. So:

      $$\begin{align*} p(a) &= 1-\dfrac{(60-a)^2}{60^2} \\ &= 1-\left(\dfrac{60-a}{60}\right)^2 \\ &= 1-\left(1-\dfrac{a}{60}\right)^2 \end{align*}$$

      **The formula is proved.** For ~a=15~, we find $1-0.75^2=0.4375$ again.

   b. We solve $p(a)=0.5$. Since $a\leqslant 60$, the number $1-\dfrac{a}{60}$ is not negative:

      $$\begin{align*} \left(1-\dfrac{a}{60}\right)^2 &= 0.5 \\ 1-\dfrac{a}{60} &= \sqrt{0.5} \\ a &= 60\left(1-\sqrt{0.5}\right) \\ a &\approx 17.6 \end{align*}$$

      In the same way, $p(a)=0.9$ gives $\left(1-\dfrac{a}{60}\right)^2=0.1$, so:

      $$a=60\left(1-\sqrt{0.1}\right)\approx 41.0$$

      **They must wait for about ~17.6~ minutes to have one chance in two, and about ~41~ minutes for a ~90~% chance.**

5.
   a. If they waited for ~t~ minutes, they would meet when their arrivals are at most ~t~ minutes apart, that is when $D\leqslant t$. **So $P(D\leqslant t)=p(t)$** for all ~t~ in $[0\,;60]$. We expand to make differentiation easier:

      $$\begin{align*} p(t) &= 1-\left(1-\dfrac{t}{30}+\dfrac{t^2}{3600}\right) \\ &= \dfrac{t}{30}-\dfrac{t^2}{3600} \end{align*}$$

      A density is the derivative of the cumulative distribution function:

      $$\begin{align*} f(t) &= \dfrac{1}{30}-\dfrac{2t}{3600} \\ &= \dfrac{1}{30}\left(1-\dfrac{t}{60}\right) \end{align*}$$

      **This is the density given.** It is positive on $[0\,;60]$ and decreasing: small differences are the most likely.

   b. We integrate $t\times f(t)=\dfrac{t}{30}-\dfrac{t^2}{1800}$:

      $$\begin{align*} E(D) &= \displaystyle\int_0^{60}\left(\dfrac{t}{30}-\dfrac{t^2}{1800}\right)\,\mathrm{d}t \\ &= \left[\dfrac{t^2}{60}-\dfrac{t^3}{5400}\right]_0^{60} \\ &= 60-40=20 \end{align*}$$

      **The two arrivals are ~20~ minutes apart on average**, a third of the hour. This is more than the ~15~ minutes of waiting.

6.
   a. When Ada arrives at time ~x~, Basile must arrive between ~x-15~ and ~x+15~, while staying between ~0~ and ~60~. We divide the length of the interval obtained by ~60~.

      - On $[0\,;15]$, Basile arrives between ~0~ and ~x+15~: **$g(x)=\dfrac{x+15}{60}$**.
      - On $[15\,;45]$, the whole interval is suitable, with length ~30~: **$g(x)=\dfrac{1}{2}$**.
      - On $[45\,;60]$, Basile arrives between ~x-15~ and ~60~, a length of ~75-x~: **$g(x)=\dfrac{75-x}{60}$**.

   b. We calculate the three integrals, then add them together:

      $$\begin{align*} \displaystyle\int_0^{15}\dfrac{x+15}{60}\,\mathrm{d}x &= \left[\dfrac{x^2}{120}+\dfrac{x}{4}\right]_0^{15} \\ &= 1.875+3.75=5.625 \end{align*}$$

      $$\displaystyle\int_{15}^{45}\dfrac{1}{2}\,\mathrm{d}x=\dfrac{1}{2}\times 30=15$$

      $$\begin{align*} \displaystyle\int_{45}^{60}\dfrac{75-x}{60}\,\mathrm{d}x &= \left[\dfrac{5x}{4}-\dfrac{x^2}{120}\right]_{45}^{60} \\ &= (75-30)-(56.25-16.875) \\ &= 45-39.375=5.625 \end{align*}$$

      The first and the last are equal: arriving at the start or at the end of the hour is the same situation. The mean value of ~g~ is:

      $$\dfrac{5.625+15+5.625}{60}=\dfrac{26.25}{60}=0.4375=\dfrac{7}{16}$$

      **We find the probability $\dfrac{7}{16}$ of question 3) b) again.**
