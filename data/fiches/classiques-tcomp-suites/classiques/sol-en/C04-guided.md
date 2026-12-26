The sign of the difference between two consecutive terms tells us when each population increases; the program then shows what becomes of the cycle.

1.
   a. Without lynx, $u_{n+1}=u_n+0.05u_n=1.05u_n$. **The sequence ~(u_n)~ is geometric with common ratio ~1.05~**, so $u_n=40\times1.05^n$. The number of hares has doubled when $1.05^n\geqslant2$. Now $1.05^{14}\approx1.98$ and $1.05^{15}\approx2.08$. **It has doubled after ~15~ months.**
   b. Without hares, $v_{n+1}=v_n-0.05v_n=0.95v_n$. **The sequence ~(v_n)~ is geometric with common ratio ~0.95~**, so $v_n=10\times0.95^n$. Since $0<0.95<1$, **$\lim\limits_{n \to +\infty} v_n=0$**: the lynx die out. Half of them have disappeared when $0.95^n\leqslant0.5$. Now $0.95^{13}\approx0.513$ and $0.95^{14}\approx0.488$. **This is the case after ~14~ months.**
   c. A lynx eats a hare when it meets one. The more hares and the more lynx there are, the more encounters there are: if one of the two populations doubles, the number of encounters doubles too. **The product $u_n\times v_n$ measures these encounters.** They reduce the number of hares ($-$ sign) and feed the lynx, which have more young ($+$ sign).

2.
   a. We use the two relations, first with ~u_0=40~ and ~v_0=10~:

      $$\begin{align*} u_1 &= 40+2-2=40 \\ v_1 &= 10-0.5+0.4=9.9 \end{align*}$$

      Then with ~u_1=40~ and ~v_1=9.9~:

      $$\begin{align*} u_2 &= 40+2-1.98=40.02 \\ v_2 &= 9.9-0.495+0.396=9.801 \end{align*}$$

   b. We factorise each difference:

      $$\begin{align*} u_{n+1}-u_n &= 0.05u_n-0.005u_n\times v_n \\ &= 0.005u_n(10-v_n) \end{align*}$$

      $$\begin{align*} v_{n+1}-v_n &= -0.05v_n+0.001u_n\times v_n \\ &= 0.001v_n(u_n-50) \end{align*}$$

   c. Since ~u_n>0~, the first difference has the same sign as ~10-v_n~. **The hares increase when $v_n<10$**, that is when there are fewer than ~1000~ lynx. Since ~v_n>0~, the second difference has the same sign as ~u_n-50~. **The lynx increase when $u_n>50$**, that is when there are more than ~50000~ hares.
   d. Both sequences are constant if all the differences are zero. As the populations are non-zero, we need ~10-v_n=0~ and ~u_n-50=0~. **The equilibrium is ~u_0=50~ and ~v_0=10~**: ~50000~ hares and ~1000~ lynx. Conversely, with these values, both differences are zero at every step.

3. We follow the signs found in question 2) c).

   - There are few lynx and many hares: both populations increase.
   - The lynx rise above ~10~: the hares decrease. As long as there are more than ~50~ thousand hares left, the lynx still increase.
   - The hares fall below ~50~: the lynx run short of food and decrease too.
   - The lynx fall below ~10~: the hares increase again. When they rise above ~50~, the cycle starts again.

   **The delay.** The hares are at their maximum when the lynx reach ~10~. At that moment, there are still more than ~50~ thousand hares: the lynx are well fed and keep increasing. **The lynx only reach their maximum later, when the hares have fallen back to ~50~.**

4.
   a. We calculate the two new terms before replacing the old ones. If we first wrote `u = ...`, then `v = ...`, the calculation of `v` would use the new `u`.

      ```python
      u = 40
      v = 10
      U = [u]
      V = [v]
      for n in range(360):
          a = u + 0.05*u - 0.005*u*v
          b = v - 0.05*v + 0.001*u*v
          u, v = a, b
          U.append(u)
          V.append(v)
      for n in range(1, 360):
          if U[n] > U[n-1] and U[n] > U[n+1]:
              print(n, round(U[n], 1))
      ```

      The program prints the ranks `67`, `193` and `320`, with the values `62.5`, `64.9` and `67.7`. Replacing `U` with `V` in the last three lines gives the lynx peaks.

   b. Between two hare peaks, ~193-67=126~ months go by, then ~320-193=127~ months. For the lynx, we also find ~126~ and ~127~ months. **A cycle lasts about ~126~ months, that is ten and a half years**, which is close to the cycle of about ten years in the records.

      For the delay, ~95-67=28~, ~221-193=28~ and ~348-320=28~. **The lynx peak ~28~ months after the hares.**

   c. The peaks rise from cycle to cycle: ~62.5~, ~64.9~, then ~67.7~ for the hares, whereas the equilibrium is ~50~. Similarly, the lynx peaks move away from ~10~. **Over these ~360~ months, the populations do not approach the equilibrium: the oscillations grow.** This can be seen on the graph, where one point has been plotted every ~15~ months.

      ```courbe
      x: 0 ; 360
      y: 0 ; 80
      droite: 0 ; 16
      grille: 60 ; 10
      axes: x = Month ; y = Hares (thousands) ; droite = Lynx (hundreds)
      taille: moyenne
      données: (0 ; 40) ; (15 ; 42.0) ; (30 ; 47.7) ; (45 ; 55.5) ; (60 ; 61.7) ; (75 ; 61.2) ; (90 ; 53.1) ; (105 ; 43.9) ; (120 ; 38.9) ; (135 ; 39.2) ; (150 ; 44.1) ; (165 ; 52.3) ; (180 ; 61.2) ; (195 ; 64.8) ; (210 ; 58.5) ; (225 ; 46.9) ; (240 ; 38.8) ; (255 ; 36.7) ; (270 ; 40.1) ; (285 ; 47.9) ; (300 ; 58.5) ; (315 ; 66.8) ; (330 ; 64.9) ; (345 ; 52.3) ; (360 ; 40.1)   bleu
      données droite: (0 ; 10) ; (15 ; 8.7) ; (30 ; 8.0) ; (45 ; 8.1) ; (60 ; 9.3) ; (75 ; 11.1) ; (90 ; 12.5) ; (105 ; 12.2) ; (120 ; 10.7) ; (135 ; 9.0) ; (150 ; 7.9) ; (165 ; 7.6) ; (180 ; 8.4) ; (195 ; 10.3) ; (210 ; 12.5) ; (225 ; 13.0) ; (240 ; 11.7) ; (255 ; 9.6) ; (270 ; 8.0) ; (285 ; 7.3) ; (300 ; 7.6) ; (315 ; 9.2) ; (330 ; 11.8) ; (345 ; 13.6) ; (360 ; 12.9)   orange
      description: Hares and lynx over 360 months, first model. The two curves oscillate; each lynx peak comes after a hare peak, and the oscillations grow from cycle to cycle.
      ```

5.
   a. We factorise the difference:

      $$\begin{align*} u_{n+1}-u_n &= 0.05u_n\left(1-\dfrac{u_n}{100}\right)-0.005u_n\times v_n \\ &= 0.005u_n\left(10-\dfrac{10u_n}{100}-v_n\right) \\ &= 0.005u_n(10-0.1u_n-v_n) \end{align*}$$

      The relation for the lynx has not changed: at equilibrium, we still have ~u_n=50~. The first difference is zero if ~10-0.1*50-v_n=0~, so ~v_n=5~. **The new equilibrium is ~50~ thousand hares and ~5~ hundred lynx.**

   b. The peaks go down: ~57.7~, ~50.8~, then ~50.1~. They get closer to ~50~. **We conjecture that the oscillations die down and that the populations approach the equilibrium.**

      If we continue the calculation up to month ~1200~, we observe that from month ~303~ onwards, the number of hares stays within ~1~ of ~50~ and the number of lynx within ~0.1~ of ~5~. **This is not a proof**: we have calculated only a finite number of terms, and for a single starting point.

      ```courbe
      x: 0 ; 600
      y: 0 ; 80
      droite: 0 ; 16
      grille: 100 ; 10
      axes: x = Month ; y = Hares (thousands) ; droite = Lynx (hundreds)
      taille: moyenne
      données: (0 ; 40) ; (25 ; 31.5) ; (50 ; 36.6) ; (75 ; 46.8) ; (100 ; 55.3) ; (125 ; 57.7) ; (150 ; 54.8) ; (175 ; 50.7) ; (200 ; 48.1) ; (225 ; 47.8) ; (250 ; 48.9) ; (275 ; 50.1) ; (300 ; 50.7) ; (325 ; 50.7) ; (350 ; 50.3) ; (375 ; 49.9) ; (400 ; 49.8) ; (425 ; 49.8) ; (450 ; 49.9) ; (475 ; 50.0) ; (500 ; 50.1) ; (525 ; 50.1) ; (550 ; 50.0) ; (575 ; 50.0) ; (600 ; 50.0)   bleu
      données droite: (0 ; 10) ; (25 ; 6.7) ; (50 ; 4.4) ; (75 ; 3.5) ; (100 ; 3.7) ; (125 ; 4.4) ; (150 ; 5.1) ; (175 ; 5.5) ; (200 ; 5.4) ; (225 ; 5.1) ; (250 ; 4.9) ; (275 ; 4.8) ; (300 ; 4.9) ; (325 ; 5.0) ; (350 ; 5.0) ; (375 ; 5.1) ; (400 ; 5.0) ; (425 ; 5.0) ; (450 ; 5.0) ; (475 ; 5.0) ; (500 ; 5.0) ; (525 ; 5.0) ; (550 ; 5.0) ; (575 ; 5.0) ; (600 ; 5.0)   orange
      description: Hares and lynx over 600 months, second model. The two curves oscillate less and less; at the end, there are about 50 thousand hares and 5 hundred lynx.
      ```

   c. With ~200~, the same calculation gives:

      $$u_{n+1}-u_n=0.005u_n(10-0.05u_n-v_n)$$

      At equilibrium, we still have ~u_n=50~, so ~v_n=10-0.05*50=7.5~. **The equilibrium is ~50~ thousand hares and ~7.5~ hundred lynx.** There are still ~50000~ hares, but ~750~ lynx instead of ~500~. **It is the lynx that benefit from the food given to the hares**, not the hares.
