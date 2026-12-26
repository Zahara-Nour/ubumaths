The sign of the difference between two consecutive terms tells us when each population increases; the program then shows what becomes of the cycle.

1. **The role of the terms.** Each month, the hares increase by ~5~% thanks to births (term $0.05u_n$), and the lynx decrease by ~5~% when they have nothing to eat (term $-0.05v_n$). The product $u_n\times v_n$ measures encounters: the more hares and lynx there are, the more encounters there are. They reduce the number of hares (term $-0.005u_n\times v_n$) and feed the lynx, which have more young (term $+0.001u_n\times v_n$).

   **Without lynx**, $u_{n+1}=1.05u_n$: the sequence is geometric and $u_n=40\times1.05^n$. Since $1.05>1$, there would be more and more hares, without limit. Now $1.05^{14}\approx1.98$ and $1.05^{15}\approx2.08$. **They would have doubled after ~15~ months.**

   **Without hares**, $v_{n+1}=0.95v_n$: the sequence is geometric and $v_n=10\times0.95^n$. Since $0<0.95<1$, it tends to ~0~: the lynx would die out. Now $0.95^{13}\approx0.513$ and $0.95^{14}\approx0.488$. **Half of them would have disappeared after ~14~ months.**

2. We factorise the two differences:

   $$\begin{align*} u_{n+1}-u_n &= 0.05u_n-0.005u_n\times v_n \\ &= 0.005u_n(10-v_n) \end{align*}$$

   $$\begin{align*} v_{n+1}-v_n &= -0.05v_n+0.001u_n\times v_n \\ &= 0.001v_n(u_n-50) \end{align*}$$

   Since ~u_n~ and ~v_n~ are strictly positive, **the hares increase when $v_n<10$, and the lynx increase when $u_n>50$**. The populations stay constant if both differences are zero: **the equilibrium is ~u_0=50~ and ~v_0=10~**, that is ~50000~ hares and ~1000~ lynx.

   **The cycle.** Let us start from a moment when there are few lynx and many hares.

   - Both populations increase, until the lynx rise above ~10~.
   - The hares then decrease. As long as there are more than ~50~, the lynx still increase.
   - The hares fall below ~50~: the lynx decrease too.
   - The lynx fall below ~10~: the hares increase again, and the cycle starts again.

   **The delay.** The hares are at their maximum when the lynx reach ~10~. There are then still more than ~50~ thousand hares: the lynx, being well fed, keep increasing. **Their maximum comes later, when the hares have fallen back to ~50~.**

3. We calculate the two new terms before replacing the old ones: $v_{n+1}$ depends on ~u_n~, not on $u_{n+1}$.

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

   Between two hare peaks, ~193-67=126~ months go by, then ~320-193=127~ months; we find the same lengths for the lynx. **A cycle lasts about ~126~ months, that is ten and a half years**, which is close to the cycle of about ten years in the records.

   We have ~95-67=28~, ~221-193=28~ and ~348-320=28~: **the lynx are ~28~ months behind the hares**.

   The peaks rise from cycle to cycle and move away from the equilibrium (~50~ for the hares, ~10~ for the lynx). **Over these ~360~ months, the populations do not approach the equilibrium: the oscillations grow.** The graph shows this, with one point every ~15~ months.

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

4. We factorise the new difference:

   $$\begin{align*} u_{n+1}-u_n &= 0.05u_n\left(1-\dfrac{u_n}{100}\right)-0.005u_n\times v_n \\ &= 0.005u_n(10-0.1u_n-v_n) \end{align*}$$

   The relation for the lynx has not changed: at equilibrium, ~u_n=50~. The first difference is zero if ~v_n=10-0.1*50=5~. **The new equilibrium is ~50~ thousand hares and ~5~ hundred lynx.**

   The hare peaks, ~57.7~, ~50.8~ and ~50.1~, get closer to ~50~. **We conjecture that the oscillations die down and that the populations approach the equilibrium.** The following program gives the peaks in the table.

   ```python
   u = 40
   v = 10
   U = [u]
   V = [v]
   for n in range(600):
       a = u + 0.05*u*(1 - u/100)
       a = a - 0.005*u*v
       b = v - 0.05*v + 0.001*u*v
       u, v = a, b
       U.append(u)
       V.append(v)
   for n in range(1, 600):
       if U[n] > U[n-1] and U[n] > U[n+1]:
           print(n, round(U[n], 1))
   ```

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

   **Food supply doubled.** With ~200~, the difference becomes $0.005u_n(10-0.05u_n-v_n)$. At equilibrium, we still have ~u_n=50~, so ~v_n=10-0.05*50=7.5~. There are still ~50000~ hares, but ~750~ lynx instead of ~500~. **It is the lynx that benefit from the food given to the hares**, not the hares.
