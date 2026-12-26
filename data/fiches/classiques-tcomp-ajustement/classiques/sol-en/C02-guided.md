On average, the further away a galaxy is, the faster it moves away. If this law is one of proportionality, it gives the Universe an age. But the distances must be right.

1.
   a. The scatter plot goes up: the velocity tends to increase with the distance. But the points are scattered. **Five galaxies are coming closer to us** (negative velocity). **They are all fairly near**, at less than ~1~ Mpc.
   b. We calculate the mean of the ~24~ distances, then the mean of the ~24~ velocities. **The mean point has coordinates $(0.911\,;373)$ approximately.** On average, these galaxies are ~0.911~ Mpc away and move away at ~373~ km/s.

2.
   a. The calculator gives **$v=454.2d-40.8$** and **$r\approx0.790$**. Below the figure, ~x~ and ~y~ replace ~d~ and ~v~.

      ```nuage
      titre: The scatter plot and the least squares line
      nom x: d (Mpc)
      nom y: v (km/s)
      x: 0.032 ; 0.034 ; 0.214 ; 0.263 ; 0.275 ; 0.275 ; 0.45 ; 0.5 ; 0.5 ; 0.63 ; 0.8 ; 0.9 ; 0.9 ; 0.9 ; 0.9 ; 1 ; 1.1 ; 1.1 ; 1.4 ; 1.7 ; 2 ; 2 ; 2 ; 2
      y: 170 ; 290 ; -130 ; -70 ; -185 ; -220 ; 200 ; 290 ; 270 ; 200 ; 300 ; -30 ; 650 ; 150 ; 500 ; 920 ; 450 ; 500 ; 500 ; 960 ; 500 ; 850 ; 800 ; 1090
      ajustement: affine
      arrondi: 1
      description: The line is increasing. The points are scattered around it.
      ```

   b. We replace ~d~ with ~1.5~:

      $$454.2\times1.5-40.8=640.5$$

      **The galaxy moves away at about ~640~ km/s.** This is an **interpolation**: ~1.5~ lies between the smallest and the largest of the measured distances. The estimate is still imprecise, because the points are scattered.
   c. For ~d=0~, we obtain **~-40.8~ km/s**. A galaxy at zero distance would be right here: its velocity relative to us should be zero. **The model is not satisfactory near ~0~.**

3.
   a. We expand each square. For the first one:

      $$(v_1-Hd_1)^2=v_1^2-2H\times d_1\times v_1+H^2\times d_1^2$$

      We add the ~24~ results, collecting the terms in $H^2$, then in ~H~:

      $$\begin{align*} S(H) &\approx 29.518H^2-2\times12\,513.7H \\ &\ \ +6\,511\,425 \end{align*}$$

      Now $2\times12\,513.7=25\,027.4$. **We obtain $S(H)\approx29.518H^2-25\,027.4H+6\,511\,425$.**
   b. This is a quadratic in ~H~, and $29.518>0$: it has a minimum, reached at

      $$H=\dfrac{25\,027.4}{2\times29.518}\approx424$$

      **The best line through the origin is approximately $v=424d$.** A galaxy that is ~1~ Mpc further away moves away faster by ~424~ km/s.

4.
   a. Since $v=Hd$:

      $$\dfrac{d}{v}=\dfrac{d}{Hd}=\dfrac{1}{H}$$

      **This time does not depend on ~d~: it is the same for all the galaxies.** A galaxy twice as far away moves twice as fast. So they would all have started at the same time.
   b. A galaxy at ~1~ Mpc must travel $3.09\times10^{19}$ km, at a velocity of ~H~ km/s. So the time is $\dfrac{3.09\times10^{19}}{H}$ seconds. We divide by the number of seconds in a year:

      $$\dfrac{3.09\times10^{19}}{3.16\times10^7}\approx9.78\times10^{11}$$

      **The time is about $\dfrac{9.78\times10^{11}}{H}$ years.**
   c. For ~H=424~, then for ~H=500~:

      $$\dfrac{9.78\times10^{11}}{424}\approx2.3\times10^9$$

      $$\dfrac{9.78\times10^{11}}{500}\approx1.96\times10^9$$

      **The Universe would be about ~2.3~ billion years old, or ~1.96~ billion. It would be younger than the Earth: this is a contradiction.**

5.
   a. We had $H\approx\dfrac{12\,513.7}{29.518}$. Each product $d_1\times v_1$ becomes $k\times d_1\times v_1$: the sum in the numerator is multiplied by ~k~. Each square $d_1^2$ becomes $k^2\times d_1^2$: the sum in the denominator is multiplied by $k^2$. Now $\dfrac{k}{k^2}=\dfrac{1}{k}$. **So ~H~ is divided by ~k~.**
   b. We look for ~k~ such that $\dfrac{500}{k}=70$:

      $$k=\dfrac{500}{70}\approx7$$

      **Hubble's distances were about seven times too small.** The coefficient ~r~ could not show this, since it is the same with the right distances. **A good alignment does not guarantee that the measurements are right.**
   c. With ~H=70~:

      $$\dfrac{9.78\times10^{11}}{70}\approx1.40\times10^{10}$$

      **We find about ~14.0~ billion years, close to the ~13.8~ billion accepted today.** The contradiction disappears. We must remain cautious: this calculation goes back to the beginning of the Universe and assumes that the velocity has stayed constant. It is an extrapolation.
