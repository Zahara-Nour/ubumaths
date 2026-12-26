We go back from acceleration to speed, then from speed to distance: at each step, we look for an antiderivative, and an initial condition fixes the constant.

1.
   a. Acceleration is the derivative of speed, so **$v'(t)=9.8$**. The antiderivatives of this constant function are the functions $t\mapsto9.8t+C$, where ~C~ is a real number. Now ~v(0)=0~, so ~C=0~. **For all ~t>=0~, ~v(t)=9.8t~.** The speed increases by ~9.8~ m/s every second: this is indeed Galileo's law.
   b. Speed is the derivative of distance, so $d'(t)=9.8t$. An antiderivative of $t\mapsto t$ is $t\mapsto\dfrac{t^2}{2}$, so ~d(t)=4.9t^2+C~, where ~C~ is a real number. Now ~d(0)=0~, so ~C=0~. **For all ~t>=0~, ~d(t)=4.9t^2~.**
   c. **Two antiderivatives of the same function on an interval differ by a constant.** So there is only one number left to find, the constant ~C~. A single known value of the function is enough for that.
   d. For ~T>0~, we have ~v(T)=9.8T~, so:

      $$T\times\dfrac{v(T)}{2}=T\times4.9T=4.9T^2=d(T)$$

      **So $d(T)=T\times\dfrac{v(T)}{2}$.** The stone travels the same distance as a body that moves, for the whole time ~T~, at half the final speed of the stone.

      For ~T=3~, **$v(3)=9.8\times3=29.4$ m/s** and **$d(3)=3\times\dfrac{29.4}{2}=44.1$ m**.

2.
   a. The equation is of the form $y'=ay$, with ~a=k~. **Its solutions are the functions $f:t\mapsto C e^{kt}$, where ~C~ is a real number.**
   b. We have $f(0)=C e^0=C$, so ~C=0~. **For all ~t>=0~, ~f(t)=0~: dropped from rest, the stone would never fall.** At zero distance, the speed is zero, so the stone would stay where it is.
   c. This time, ~C=0.01~ and ~k=2~, so $f(t)=0.01\,e^{2t}$. We solve ~f(t)=1~:

      $$\begin{align*} 0.01\,e^{2t} &= 1 \\ e^{2t} &= 100 \\ t &= \dfrac{\ln(100)}{2} \end{align*}$$

      **The stone has travelled ~1~ m after $\dfrac{\ln(100)}{2}\approx2.30$ s.** We solve ~f(t)=100~ in the same way:

      $$\begin{align*} e^{2t} &= 10\,000 \\ t &= \dfrac{\ln(100^2)}{2} \\ t &= \ln(100) \end{align*}$$

      To go from ~1~ m to ~100~ m, it takes $\ln(100)-\dfrac{\ln(100)}{2}=\dfrac{\ln(100)}{2}$. **It takes about another ~2.30~ s.** The stone would take as long to go from ~1~ cm to ~1~ m as from ~1~ m to ~100~ m.

   d. We solve ~4.9t^2=1~ with ~t>=0~: $t=\sqrt{\dfrac{1}{4.9}}\approx0.45$. **A dropped stone takes about ~0.45~ s to travel ~1~ m.**

      **The false law must be rejected.** Without help, the stone would not fall, whereas any stone that is dropped falls. And if we help it, the times obtained are nothing like those of a real fall. Galileo was right to give it up.

3.
   a. An antiderivative of the constant function ~-9.8~ is $t\mapsto-9.8t$, so ~w(t)=-9.8t+C~, where ~C~ is a real number. Now ~w(0)=24.5~. **So ~w(t)=24.5-9.8t~.**

      Since $z'(t)=24.5-9.8t$, we have ~z(t)=24.5t-4.9t^2+C~, where ~C~ is a real number. Now ~z(0)=29.4~. **So ~z(t)=-4.9t^2+24.5t+29.4~.**

   b. We have $z'(t)=w(t)$. Now ~24.5-9.8t>=0~ is equivalent to $t\leqslant\dfrac{24.5}{9.8}$, that is ~t<=2.5~. So the height ~z~ is increasing until ~t=2.5~, then decreasing. Its maximum is:

      $$\begin{align*} z(2.5) &= -4.9\times6.25+24.5\times2.5+29.4 \\ &= -30.625+61.25+29.4 \\ &= 60.025 \end{align*}$$

      **The stone is at its highest after ~2.5~ s, ~60.025~ m above the sea.** At that moment, its velocity is zero.

   c. We solve ~z(t)=0~. Since $24.5=4.9\times5$ and $29.4=4.9\times6$:

      $$z(t)=-4.9\left(t^2-5t-6\right)$$

      The quadratic ~t^2-5t-6~ has discriminant ~25+24=49~. Its roots are $\dfrac{5-7}{2}=-1$ and $\dfrac{5+7}{2}=6$. Only the second one is positive. **The stone reaches the sea after ~6~ s.**

      Its velocity is then $w(6)=24.5-9.8\times6=-34.3$. The minus sign shows that it is going down. Now $34.3\times3.6=123.48$. **The stone reaches the sea at ~34.3~ m/s, about ~123~ km/h.**

   d. The derivative of ~w^2~ is $2ww'$. So:

      $$\begin{align*} Q'(t) &= 2w(t)w'(t)+19.6\,z'(t) \\ &= 2w(t)\times(-9.8)+19.6\,w(t) \\ &= 0 \end{align*}$$

      **The derivative of ~Q~ is zero on an interval, so ~Q~ is constant.** Its value is the one at time ~0~:

      $$\begin{align*} Q(0) &= 24.5^2+19.6\times29.4 \\ &= 600.25+576.24 \\ &= 1\,176.49 \end{align*}$$

      When the stone reaches the sea, ~z=0~, so ~w^2=1176.49~. Now $\sqrt{1\,176.49}=34.3$. **We find the speed of ~34.3~ m/s again**, without using the time at which the stone reaches the sea.

   e. We still have $w'(t)=-9.8$ and $z'(t)=w(t)$, so ~Q~ is constant again. Moreover, ~(-24.5)^2=24.5^2~: the constant is the same, $1\,176.49$. **So the stone also reaches the sea at ~34.3~ m/s.** Throwing it upwards or downwards does not change the final speed.

      This time, ~w(t)=-24.5-9.8t~. The stone is going down, so when it reaches the sea ~w(t)=-34.3~:

      $$\begin{align*} -24.5-9.8t &= -34.3 \\ 9.8t &= 9.8 \\ t &= 1 \end{align*}$$

      **The fall lasts ~1~ s, instead of ~6~ s.**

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

      When thrown upwards, the stone passes the height of the cliff again after ~5~ s. It is then going down at ~24.5~ m/s, as if it had just been thrown downwards. It has ~1~ s left to fall.

4.
   a. We have $u'(t)=-7$ and ~u(0)=u_0~, so **~u(t)=u_0-7t~**. Since $p'(t)=u_0-7t$ and ~p(0)=0~, we obtain **~p(t)=u_0 t-3.5t^2~**.
   b. The car stops when ~u(t)=0~, that is ~7t=u_0~. **The braking time is $\dfrac{u_0}{7}$ seconds.** The braking distance is:

      $$\begin{align*} p\left(\dfrac{u_0}{7}\right) &= \dfrac{u_0^2}{7}-3.5\times\dfrac{u_0^2}{49} \\ &= \dfrac{u_0^2}{7}-\dfrac{u_0^2}{14} \\ &= \dfrac{u_0^2}{14} \end{align*}$$

      **The braking distance is $\dfrac{u_0^2}{14}$ metres.**

      | Initial speed | Time | Distance |
      | --- | --- | --- |
      | $14$ m/s ($50.4$ km/h) | $2$ s | $14$ m |
      | $28$ m/s ($100.8$ km/h) | $4$ s | $56$ m |

      **When the speed doubles, the braking distance is multiplied by ~4~**, because it is proportional to the square of the speed.

   c. We differentiate, with $u'(t)=-7$ and $p'(t)=u(t)$:

      $$\begin{align*} 2u(t)u'(t)+14\,p'(t) &= 2u(t)\times(-7)+14\,u(t) \\ &= 0 \end{align*}$$

      The derivative is zero on an interval, so $u(t)^2+14\,p(t)$ is constant. At ~t=0~, we have ~u(0)=u_0~ and ~p(0)=0~. **The constant is ~u_0^2~.**

   d. The first car stops after ~14~ m, by question 4) b). For the second one, the constant is ~20^2=400~. When it has travelled ~14~ m, its speed ~u~ satisfies:

      $$\begin{align*} u^2+14\times14 &= 400 \\ u^2 &= 204 \end{align*}$$

      So $u=\sqrt{204}\approx14.3$ m/s, and $\sqrt{204}\times3.6\approx51.4$. **The second car is still moving at about ~51~ km/h.**

      It was moving at ~72~ km/h and the first one at ~50.4~ km/h. **Where the first car has stopped, the second one is still going slightly faster than the first one was before braking.** A little extra speed makes all the difference in front of an obstacle.

5.
   a. An antiderivative of $t\mapsto e^{-0.2t}$ is $t\mapsto\dfrac{e^{-0.2t}}{-0.2}=-5\,e^{-0.2t}$. So $g(t)=-30\,e^{-0.2t}+C$, where ~C~ is a real number. The car is stationary at ~t=0~, so ~g(0)=0~ and ~C=30~. **For all ~t>=0~, $g(t)=30-30\,e^{-0.2t}$.**

      We look for an antiderivative of ~g~. An antiderivative of $t\mapsto-30\,e^{-0.2t}$ is $t\mapsto150\,e^{-0.2t}$, so $h(t)=30t+150\,e^{-0.2t}+C$, where ~C~ is a real number. Now ~h(0)=0~, so ~150+C=0~ and ~C=-150~. **For all ~t>=0~, $h(t)=30t+150\,e^{-0.2t}-150$.**

   b. We have $g'(t)=6\,e^{-0.2t}>0$: **~g~ is strictly increasing**. When ~t~ tends to $+\infty$, $e^{-0.2t}$ tends to ~0~. **The limit of ~g~ at $+\infty$ is ~30~.**

      The car goes faster and faster and its speed gets closer to ~30~ m/s, that is ~108~ km/h. Since $30\,e^{-0.2t}>0$, we always have ~g(t)<30~. **The limiting speed is never reached.**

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

   c. We calculate:

      $$\begin{align*} g(10) &= 30-30\,e^{-2}\approx25.9 \\ h(10) &= 150+150\,e^{-2}\approx170.3 \end{align*}$$

      **After ~10~ s, the car is moving at about ~25.9~ m/s and has travelled about ~170~ m.**

      With a constant acceleration of ~6~ m/s², the speed would be ~6t~ and the distance ~3t^2~. **After ~10~ s, we would have ~60~ m/s and ~300~ m.** A speed of ~60~ m/s, that is ~216~ km/h, is not realistic here.

   d. We look for ~t~ such that $g(t)=0.9\times30$:

      $$\begin{align*} 30-30\,e^{-0.2t} &= 27 \\ e^{-0.2t} &= 0.1 \\ -0.2t &= -\ln(10) \\ t &= 5\ln(10) \end{align*}$$

      **The car reaches ~90~% of its limiting speed after $5\ln(10)\approx11.5$ s.**

   e. We calculate the right-hand side with ~y=g~:

      $$\begin{align*} -0.2\,g(t)+6 &= -0.2\left(30-30\,e^{-0.2t}\right)+6 \\ &= -6+6\,e^{-0.2t}+6 \\ &= 6\,e^{-0.2t} \end{align*}$$

      This is $g'(t)$. **So the function ~g~ is a solution of $y'=-0.2y+6$.**

      The derivative of a constant function is zero. We solve ~-0.2y+6=0~: ~y=30~. **The constant solution is ~30~: it is the limiting speed of the car.** At this speed, the acceleration would be zero.

      The equation says that the acceleration is ~6~ minus ~0.2~ times the speed. **The faster the car goes, the smaller its acceleration.**
