The idea is that the speed of a train is the gradient of its line, and that a meeting is a point of intersection.

1. We read the points $(0\,;0)$, $(1\,;60)$, $(1.5\,;60)$ and $(3\,;240)$.

   - From 8 am to 9 am, the stopping train goes from A to B: ~60~ km in ~1~ h. **Its speed is ~60~ km/h.**
   - From 9 am to 9.30 am, its position does not change: **it stops for ~30~ min at station B**.
   - From 9.30 am to 11 am, it goes from B to E: ~180~ km in ~1.5~ h. **Its speed is ~180/1.5=120~ km/h.**

   In total, it travels ~240~ km in ~3~ h. **Its average speed is ~240/3=80~ km/h.**

2. **Train 1.** At time ~t~, it has travelled for ~t~ hours at ~80~ km/h: **~y=80t~**. It arrives at E when ~80t=240~, so for ~t=3~: at 11 am.

   **Train 2.** It travels towards A: its position decreases by ~120~ km per hour, and the gradient is ~-120~. The equation has the form ~y=-120t+k~. At 8.30 am, we have ~t=0.5~ and ~y=240~. Thus ~240=-60+k~, so ~k=300~: **~y=-120t+300~**. It arrives at A when ~-120t+300=0~, so for ~t=300/120=2.5~: at 10.30 am.

   Let $T_1$ and $T_2$ be the lines of trains 1 and 2.

   ```courbe
   x: 0 ; 3.2
   y: 0 ; 260
   grille: 0.5 ; 60
   axes: x = t (h) ; y = y (km)
   f(x) = 80*x sur [0 ; 3]   bleu   nom=T_1
   g(x) = -120*x+300 sur [0.5 ; 2.5]   orange   nom=T_2
   points: M(1.5 ; 120)
   taille: grande
   description: The line T1 of train 1 goes up from (0 ; 0) to (3 ; 240). The line T2 of train 2 goes down from (0.5 ; 240) to (2.5 ; 0). They meet at the point M (1.5 ; 120).
   ```

   **Where they pass.** The trains have the same position at the same instant:

   $$\begin{align*} 80t &= -120t+300 \\ 200t &= 300 \\ t &= 1.5 \end{align*}$$

   Then ~y=80*1.5=120~. **They pass each other at 9.30 am, at station C.** This is the point $M$ on the graph.

3. If train 3 leaves at 9 am, its gradient is ~180~ and its line passes through $(1\,;0)$. Its equation is ~y=180(t-1)~, that is ~y=180t-180~. We look for its intersection with the line of train 2:

   $$\begin{align*} 180t-180 &= -120t+300 \\ 300t &= 480 \\ t &= 1.6 \end{align*}$$

   Then ~y=180*1.6-180=108~. But ~0.6~ h is ~0.6*60=36~ min. Trains 2 and 3 would meet at 9.36 am, at km ~108~, between stations B and C. **This is not allowed: train 3 cannot leave at 9 am.**

   There is even a second problem. The equation ~180t-180=80t~ gives ~t=1.8~, then ~y=80*1.8=144~. Train 3 would catch up with train 1 at 9.48 am, at km ~144~, between stations C and D.

   Train 3 is drawn as a dotted line. The forbidden meetings are the points $K$ and $L$.

   ```courbe
   x: 0 ; 3.2
   y: 0 ; 260
   grille: 0.5 ; 60
   axes: x = t (h) ; y = y (km)
   f(x) = 80*x sur [0 ; 3]   bleu   nom=T_1
   g(x) = -120*x+300 sur [0.5 ; 2.5]   orange   nom=T_2
   h(x) = 180*x-180 sur [1 ; 7/3]   rouge pointillé   nom=T_3
   points: K(1.6 ; 108), L(1.8 ; 144)
   taille: grande
   description: The lines of trains 1 and 2, and dotted the line T3 of train 3 leaving at 9 am. T3 meets T2 at the point K (1.6 ; 108), then T1 at the point L (1.8 ; 144).
   ```

4. **The departure.** Train 3 leaves after train 1 and must not overtake it. So it cannot arrive at E before train 1, that is before 11 am. At the earliest, it arrives at 11 am: its line passes through $(3\,;240)$.

   With ~y=180t+k~, we have ~240=540+k~, so ~k=-300~. The equation is ~y=180t-300~. The train leaves A when ~180t-300=0~, so when $t=\dfrac{300}{180}=\dfrac{5}{3}$. This is $\dfrac{5}{3}\times60=100$ min, that is 1 h 40 min. **The earliest possible departure is 9.40 am, if passing train 2 is allowed.**

   **Passing train 2.**

   $$\begin{align*} 180t-300 &= -120t+300 \\ 300t &= 600 \\ t &= 2 \end{align*}$$

   Then ~y=180*2-300=60~. Trains 2 and 3 pass each other at 10 am, at station B: this is allowed.

   ```courbe
   x: 0 ; 3.2
   y: 0 ; 260
   grille: 0.5 ; 60
   axes: x = t (h) ; y = y (km)
   f(x) = 80*x sur [0 ; 3]   bleu   nom=T_1
   g(x) = -120*x+300 sur [0.5 ; 2.5]   orange   nom=T_2
   h(x) = 180*x-300 sur [5/3 ; 3]   rouge   nom=T_3
   points: M(1.5 ; 120), N(2 ; 60)
   taille: grande
   description: The timetable that works. The line T3 of train 3 starts on the horizontal axis at t = 5/3, meets T2 at the point N (2 ; 60) and joins T1 at the point (3 ; 240).
   ```

   **The whole timetable.** There are three meetings.

   - Trains 1 and 2 pass each other at station C, at 9.30 am.
   - Trains 2 and 3 pass each other at station B, at 10 am.
   - The lines of trains 1 and 3 have different gradients: they have exactly one common point, $(3\,;240)$. These trains are together only on arrival, at station E, at 11 am.

   **All the meetings take place in a station, two trains at a time. The timetable works: train 3 leaves at 9.40 am.**
