The idea of the short cut: to find the distance covered by the fly, we only need to know **how long** it flies. Its turns do not matter.

1.
   a. In ~t~ hours, with ~t>0~, each train covers ~50t~ km. When they meet, the two trains have covered the ~100~ km together:

      $$\begin{align*} 50t+50t &= 100 \\ 100t &= 100 \\ t &= 1 \end{align*}$$

      **The trains meet after one hour.**

   b. The fly travels for ~1~ h at ~75~ km/h. **It covers ~75~ km.**

2.
   a. Let ~t~ be the duration of the first flight, in hours. The fly covers ~75t~ km and the second train ~50t~ km. Between them, they cover ~100~ km:

      $$\begin{align*} 75t+50t &= 100 \\ 125t &= 100 \\ t &= 0.8 \end{align*}$$

      They meet after **~0.8~ h**, that is ~48~ min, because ~0.8*60=48~. The fly has covered ~75*0.8=60~: **the first flight is ~60~ km long**.

   b. In ~0.8~ h, each train has covered ~50*0.8=40~ km. This leaves ~100-40-40=20~: **the trains are ~20~ km apart**. Since ~100/20=5~, **the distance has been divided by ~5~**.
   c. The speeds have not changed, and the starting distance is ~5~ times smaller. So the next flight is ~5~ times shorter. The length of the second flight is ~60/5=12~: **~12~ km**. The length of the third one is ~12/5=2.4~: **~2.4~ km**.

3.
   a. The rest of the journey starts with trains ~20~ km apart instead of ~100~ km. It is the same problem, with all distances divided by ~5~. So its length is $\dfrac{L}{5}$.
   b. The total length is the length of the first flight, plus the length of the rest:

      $$\begin{align*} L &= 60+\dfrac{L}{5} \\ \dfrac{4}{5}L &= 60 \\ L &= 60\times\dfrac{5}{4} \\ L &= 75 \end{align*}$$

      **We find ~75~ km again**, as with the short cut.

4.
   a. Let ~t~ be the time before the trains meet, in hours:

      $$\begin{align*} 60t+40t &= 150 \\ 100t &= 150 \\ t &= 1.5 \end{align*}$$

      The fly travels for ~1.5~ h at ~90~ km/h, and ~90*1.5=135~. **It covers ~135~ km.**

   b. Let ~t~ be the time before the trains meet, in hours. Since ~a+b>0~, we can divide by ~a+b~:

      $$\begin{align*} at+bt &= D \\ (a+b)t &= D \\ t &= \dfrac{D}{a+b} \end{align*}$$

      **The time is $\dfrac{D}{a+b}$ hours.** The fly travels for this time at ~v~ km/h: **it covers $\dfrac{vD}{a+b}$ km**.

   c. The time is still ~1.5~ h. We look for the speed ~v~ of the fly, with ~v>0~:

      $$\begin{align*} 1.5v &= 180 \\ v &= 120 \end{align*}$$

      **The fly must travel at ~120~ km/h.**

5.
   a. When they meet, the first train has travelled for ~t~ hours. The second one left half an hour later: it has travelled for ~t-0.5~ hours, with ~t>=0.5~. Together, they have covered ~150~ km:

      $$\begin{align*} 60t+40(t-0.5) &= 150 \\ 100t-20 &= 150 \\ 100t &= 170 \\ t &= 1.7 \end{align*}$$

      This number is indeed greater than ~0.5~. Since ~0.7*60=42~, a time of ~1.7~ h is equal to ~1~ h ~42~ min. **The trains meet at 9:42.**

      The first train has covered ~60*1.7=102~: **they meet ~102~ km from its starting point**. Check: the second train has covered ~40*1.2=48~ km, and ~102+48=150~.

   b. The trains meet after ~1.5~ h, by question 4) a). So before they meet, we have ~0<=t<=1.5~, and the distance between the trains is ~150-100t~. We want it to be less than or equal to ~30~:

      $$\begin{align*} 150-100t &\leqslant 30 \\ 120 &\leqslant 100t \\ t &\geqslant 1.2 \end{align*}$$

      So ~t~ lies in the interval $[1.2\,;1.5]$. Now ~1.2~ h is equal to ~1~ h ~12~ min, and ~1.5~ h to ~1~ h ~30~ min. **The trains are ~30~ km apart or less from 9:12 to 9:30.**

6.
   a. The fly and the train it is flying to get closer by ~75+50=125~ km per hour: the duration of a flight is `ecart / 125`. During this flight, the fly covers `75 * t` km. The two trains get closer by `100 * t` km.

      ```python
      ecart = 100
      vols = 0
      total = 0
      while ecart > 0.001:
          t = ecart / 125
          total = total + 75 * t
          ecart = ecart - 100 * t
          vols = vols + 1
      print(vols, total)
      ```

   b. The program counts **~8~ flights**. The variable `total` is about ~74.9998~: **it is very close to ~75~**, the distance found in questions 1) and 3).
   c. During each flight, the distance between the trains is divided by ~5~. When we divide a non-zero number by ~5~, we get a non-zero number. **So the distance is never zero at the end of a flight**: there is always another flight.

      In this model, **the fly turns round infinitely many times**. Yet it covers a finite distance, ~75~ km, in one hour.
