We go back from acceleration to speed, then from speed to distance: at each step, we look for an antiderivative, and an initial condition fixes the constant. Indeed, two antiderivatives of the same function on an interval differ by a constant.

1. We have $v'(t)=9.8$, so ~v(t)=9.8t+C~, where ~C~ is a real number. The stone is dropped from rest: ~v(0)=0~, so ~C=0~. **For all ~t>=0~, ~v(t)=9.8t~.**

   We have $d'(t)=9.8t$, so ~d(t)=4.9t^2+C~, where ~C~ is a real number. Now ~d(0)=0~, so ~C=0~. **For all ~t>=0~, ~d(t)=4.9t^2~.**

   A body moving at the constant speed $\dfrac{v(T)}{2}$ for the time ~T~ would travel:

   $$T\times\dfrac{v(T)}{2}=T\times4.9T=4.9T^2=d(T)$$

   **This is indeed the distance travelled by the stone.** For example, in ~3~ s, the stone reaches ~29.4~ m/s and travels $3\times14.7=44.1$ m.

2. The equation is of the form $y'=ay$, with ~a=k~. Its solutions are the functions $t\mapsto C e^{kt}$, where ~C~ is a real number, and ~f(0)=C~.

   If ~f(0)=0~, then ~C=0~ and ~f(t)=0~ for all ~t>=0~. **According to this law, a dropped stone would never fall.**

   If ~f(0)=0.01~ and ~k=2~, then $f(t)=0.01\,e^{2t}$. We solve ~f(t)=1~, then ~f(t)=100~:

   - $e^{2t}=100$ gives $t=\dfrac{\ln(100)}{2}$;
   - $e^{2t}=100^2$ gives $t=\ln(100)$.

   So, to go from ~1~ m to ~100~ m, it takes $\ln(100)-\dfrac{\ln(100)}{2}=\dfrac{\ln(100)}{2}$. **The two times are equal, to $\dfrac{\ln(100)}{2}\approx2.30$ s**, although the second distance is ~100~ times as long (~99~ m instead of ~0.99~ m).

   With the law of question 1), ~4.9t^2=1~ gives $t=\sqrt{\dfrac{1}{4.9}}\approx0.45$: the stone takes about ~0.45~ s to travel ~1~ m.

   **The false law must be rejected.** Without help, the stone would not fall, whereas any stone that is dropped falls. And if we help it, the times obtained are nothing like those of a real fall.

3.
   a. We have $w'(t)=-9.8$ and ~w(0)=24.5~, so ~w(t)=24.5-9.8t~. Since $z'(t)=w(t)$ and ~z(0)=29.4~, we obtain ~z(t)=-4.9t^2+24.5t+29.4~.

      Now ~w(t)>=0~ is equivalent to ~t<=2.5~: the height ~z~ is increasing until ~t=2.5~, then decreasing. Moreover:

      $$z(2.5)=-30.625+61.25+29.4=60.025$$

      **The maximum height is ~60.025~ m, reached after ~2.5~ s.**

      To find when the stone reaches the sea, we solve ~z(t)=0~:

      $$z(t)=-4.9\left(t^2-5t-6\right)$$

      The quadratic ~t^2-5t-6~ has discriminant ~49~ and roots ~-1~ and ~6~. Time is positive, so ~t=6~. Moreover, $w(6)=24.5-58.8=-34.3$. **The stone reaches the sea after ~6~ s, at ~34.3~ m/s**, about ~123~ km/h.

   b. The derivative of ~w^2~ is $2ww'$. So:

      $$\begin{align*} Q'(t) &= 2w(t)w'(t)+19.6\,z'(t) \\ &= 2w(t)\times(-9.8)+19.6\,w(t) \\ &= 0 \end{align*}$$

      **The derivative of ~Q~ is zero on an interval, so ~Q~ is constant.** We did not use the initial velocity: this is true in all cases.

      If we throw the stone downwards, ~w(0)=-24.5~. The constant is:

      $$\begin{align*} Q(0) &= (-24.5)^2+19.6\times29.4 \\ &= 600.25+576.24 \\ &= 1\,176.49 \end{align*}$$

      When the stone reaches the sea, ~z=0~, so ~w^2=1176.49~, and $\sqrt{1\,176.49}=34.3$. **The stone reaches the sea at ~34.3~ m/s, as if we had thrown it upwards**: the square of the initial velocity is the same in both cases.

      Here, ~w(t)=-24.5-9.8t~. The stone is going down, so we solve ~-24.5-9.8t=-34.3~, which gives ~t=1~. **This fall lasts ~1~ s, instead of ~6~ s.**

      ```courbe
      x: 0 ; 7
      y: 0 ; 70
      grille: 1 ; 10
      axes: x = Time (s) ; y = Height (m)
      f(x) = -4.9*x^2+24.5*x+29.4 sur [0 ; 6]   bleu
      g(x) = 29.4-24.5*x-4.9*x^2 sur [0 ; 1]   orange pointillé
      points: S(2.5 ; 60.025)
      taille: grande
      description: Two curves start from the point (0 ; 29.4). In blue, the stone thrown upwards rises to the point S(2.5 ; 60.025), then comes down and reaches the x-axis at time 6. In dotted orange, the stone thrown downwards reaches the x-axis at time 1.
      ```

4. We have $u'(t)=-7$ and ~u(0)=u_0~, so ~u(t)=u_0-7t~. Since $p'(t)=u(t)$ and ~p(0)=0~, we obtain ~p(t)=u_0 t-3.5t^2~. The car stops when ~u(t)=0~, so at time $\dfrac{u_0}{7}$:

   $$\begin{align*} p\left(\dfrac{u_0}{7}\right) &= \dfrac{u_0^2}{7}-3.5\times\dfrac{u_0^2}{49} \\ &= \dfrac{u_0^2}{7}-\dfrac{u_0^2}{14} \\ &= \dfrac{u_0^2}{14} \end{align*}$$

   **The braking distance is $\dfrac{u_0^2}{14}$ metres.** It is proportional to the square of the speed: **when the speed doubles, it is multiplied by ~4~**.

   We differentiate $u(t)^2+14\,p(t)$:

   $$\begin{align*} 2u(t)u'(t)+14\,p'(t) &= 2u(t)\times(-7)+14\,u(t) \\ &= 0 \end{align*}$$

   The derivative is zero on an interval: **$u(t)^2+14\,p(t)$ is constant, equal to its value ~u_0^2~ at time ~0~**.

   The first car stops after $\dfrac{14^2}{14}=14$ m. When the second one has travelled ~14~ m, its speed ~u~ satisfies:

   $$\begin{align*} u^2+14\times14 &= 20^2 \\ u^2 &= 204 \end{align*}$$

   So $u=\sqrt{204}\approx14.3$ m/s, and $\sqrt{204}\times3.6\approx51.4$. **The second car is still moving at about ~51~ km/h**, slightly faster than the first one before braking (~50.4~ km/h).

5. An antiderivative of $t\mapsto6\,e^{-0.2t}$ is $t\mapsto-30\,e^{-0.2t}$, so $g(t)=-30\,e^{-0.2t}+C$, where ~C~ is a real number. Now ~g(0)=0~, so ~C=30~. **For all ~t>=0~, $g(t)=30-30\,e^{-0.2t}$.**

   We look for an antiderivative of ~g~: $h(t)=30t+150\,e^{-0.2t}+C$, where ~C~ is a real number. Now ~h(0)=0~, so ~C=-150~. **For all ~t>=0~, $h(t)=30t+150\,e^{-0.2t}-150$.**

   When ~t~ tends to $+\infty$, $e^{-0.2t}$ tends to ~0~, so ~g(t)~ tends to ~30~. **The limiting speed is ~30~ m/s, that is ~108~ km/h.** Since $30\,e^{-0.2t}>0$, it is never reached.

   ```courbe
   x: 0 ; 30
   y: 0 ; 35
   grille: 5 ; 5
   axes: x = Time (s) ; y = Speed (m/s)
   f(x) = 30   gris pointillé
   g(x) = 30-30*e^(-0.2*x) sur [0 ; 30]   bleu nom=g
   taille: grande
   description: The curve of the speed g, in blue, starts from the point (0 ; 0). It rises quickly, then more and more slowly, and gets closer from below to the horizontal line with equation y = 30, in dotted grey.
   ```

   We solve $g(t)=0.9\times30$:

   $$\begin{align*} 30-30\,e^{-0.2t} &= 27 \\ e^{-0.2t} &= 0.1 \\ t &= 5\ln(10) \end{align*}$$

   **The car reaches ~90~% of the limiting speed after $5\ln(10)\approx11.5$ s.**

   We have $h(10)=300+150\,e^{-2}-150\approx170.3$. **After ~10~ s, the car has travelled about ~170~ m.**

   Finally, we calculate the right-hand side of the equation with ~y=g~:

   $$\begin{align*} -0.2\,g(t)+6 &= -0.2\left(30-30\,e^{-0.2t}\right)+6 \\ &= 6\,e^{-0.2t} \\ &= g'(t) \end{align*}$$

   **So the function ~g~ is a solution of $y'=-0.2y+6$.** The constant solution of this equation satisfies ~-0.2y+6=0~, so ~y=30~: **we find the limiting speed again**. The faster the car goes, the smaller its acceleration; at ~30~ m/s, it would be zero.
