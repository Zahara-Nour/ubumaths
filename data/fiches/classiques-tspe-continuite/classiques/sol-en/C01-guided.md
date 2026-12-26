Saying that the hiker is at the same place at the same time means that the difference between the two distances is zero: we apply the intermediate value theorem to this difference.

1.
   a. On Saturday, he is at the bottom at 8 a.m. and at the hut at 6 p.m.: **~m(0)=0~ and ~m(10)=15~**. On Sunday, he is at the hut at 8 a.m., then at the bottom from 2 p.m. onwards: **~d(0)=15~ and ~d(10)=0~**.
   b. Between two moments that are very close, the hiker moves only a very short distance: his position does not jump. **So it is reasonable to assume that ~m~ and ~d~ are continuous.**

2.
   a. The equality ~h(t)=0~ means ~m(t)=d(t)~: **at time ~t~, he is at the same distance from the bottom on both days**, so at the same place on the path. We calculate ~h(0)=0-15=-15~ and ~h(10)=15-0=15~.
   b. The function ~h~ is continuous on $[0\,;10]$, as the difference of two continuous functions. Moreover, ~h(0)=-15~ and ~h(10)=15~, so ~0~ lies between ~h(0)~ and ~h(10)~. By the intermediate value theorem, there is a real number $t_0$ in $[0\,;10]$ such that $h(t_0)=0$, that is, $m(t_0)=d(t_0)$.

      **At time $t_0$, the hiker is at the same place on the path on both days.**

   c. Imagine that Saturday's walk and Sunday's walk are done on the same day by two hikers. At 8 a.m., one leaves the bottom and the other leaves the hut, on the same path. The first goes from the bottom to the hut, the second from the hut to the bottom: **they are bound to meet**. The place where they meet is the place we are looking for.
   d. **Several moments.** On Saturday, he takes a break from 11 a.m. to 12 noon beside a lake. On Sunday, he takes a break at the same place from 11:30 a.m. to 12:30 p.m. All the moments between 11:30 a.m. and 12 noon are suitable. The place, however, is the same.

      **Several places.** It is enough for him to retrace his steps. On Saturday, he is ~6~ km from the bottom at 11 a.m., he goes back down to fetch his hat ~3~ km from the bottom, where he is at 12 noon, then he climbs up to the hut. On Sunday, he walks down without ever stopping; he is ~5.5~ km from the bottom at 11 a.m. and ~4~ km from the bottom at 12 noon.

      | Time | $8$ a.m. | $11$ a.m. | $12$ noon | $6$ p.m. |
      | --- | --- | --- | --- | --- |
      | Sat. (km) | $0$ | $6$ | $3$ | $15$ |
      | Sun. (km) | $15$ | $5.5$ | $4$ | $0$ |
      | Sign of $h$ | $-$ | $+$ | $-$ | $+$ |

      The function ~h~ is continuous and changes sign three times: it is zero at least three times. Since he walks down without stopping on Sunday, he is at three different places at these three moments: **at least three places are suitable**.

3.
   a. ~m(0)=0~ and ~m(10)=45-30=15~: he leaves the bottom at 8 a.m. and reaches the hut at 6 p.m. ~d(0)=15~ and ~d(6)=15-15=0~: he leaves the hut at 8 a.m. and reaches the bottom at 2 p.m. The two expressions for ~d~ both give ~0~ when ~t=6~, so ~d~ is indeed continuous.

      The function ~m~ is a polynomial, so it is differentiable on $[0\,;10]$, and:

      $$m'(t)=0.9t-0.09t^2=0.09t(10-t)$$

      For every ~t~ in $]0\,;10[$, ~t>0~ and ~10-t>0~, so $m'(t)>0$. **The function ~m~ is strictly increasing on $[0\,;10]$.**

   b. **On $[0\,;6]$.** We have $h(t)=m(t)+2.5t-15$. The functions ~m~ and $t\mapsto2.5t-15$ are strictly increasing, so their sum ~h~ is strictly increasing. It is also continuous. Moreover, ~h(0)=-15~ and:

      $$h(6)=16.2-6.48-0=9.72$$

      Since ~0~ lies between ~-15~ and ~9.72~, the intermediate value theorem, in the strictly monotonic case, gives a unique solution $\alpha$ in $[0\,;6]$.

      **On $]6\,;10]$.** We have ~d(t)=0~, so ~h(t)=m(t)~. Since ~m~ is strictly increasing, ~m(t)>m(0)=0~: the equation has no solution in this interval.

      **So the equation ~h(t)=0~ has a unique solution $\alpha$ in $[0\,;10]$.**

   c. The calculator gives $h(3.93)\approx-0.046$ and $h(3.94)\approx0.0007$. The function ~h~ is continuous and changes sign between ~3.93~ and ~3.94~, so $3.93<\alpha<3.94$.

      **The time.** Since $0.93\times60=55.8$ and $0.94\times60=56.4$, the moment $\alpha$ is between ~3~ h ~55.8~ min and ~3~ h ~56.4~ min after 8 a.m.: **it is about 11:56 a.m.**

      **The place.** The function ~d~ is decreasing, so $d(3.94)<d(\alpha)<d(3.93)$, that is, $5.15<d(\alpha)<5.175$: the place is **about ~5.2~ km from the bottom**.

      ```courbe
      x: 0 ; 10.5
      y: -1 ; 16
      grille: 1 ; 3
      m(x) = 0.45*x^2-0.03*x^3 sur [0 ; 10]   bleu   nom=m
      d(x) = 15-2.5*x sur [0 ; 6]   orange   nom=d
      k(x) = 0 sur [6 ; 10]   orange
      points: A(3.94 ; 5.15)
      axes: x = Time t (h) ; y = Distance from the bottom (km)
      taille: moyenne
      description: The curve of m (blue) rises from 0 to 15 between t = 0 and t = 10. The curve of d (orange) falls from 15 to 0 between t = 0 and t = 6, then stays at 0. They meet at a single point A, with x-coordinate about 3.94 and y-coordinate about 5.15.
      ```

      The common point ~A~ of the two curves gives the moment and the place.

4.
   a. **No.** On Saturday, the hiker is on the path between 8 a.m. and 6 p.m. On Sunday, he is on it after 7 p.m. The two walks have no time in common: we can no longer compare the two positions at the same time on the path, and the reasoning no longer applies. (At 6:30 p.m., for example, he is at the hut on both days, but he is not walking.)
   b. **Yes.** We study ~h=m-d~ between 10 a.m. and 4 p.m., that is, on the interval $[2\,;8]$, where it is still continuous.

      At 10 a.m. on Sunday, he is at the hut: ~d(2)=15~. At 10 a.m. on Saturday, he has not reached the hut yet: ~m(2)<15~. So ~h(2)<0~.

      At 4 p.m. on Sunday, he is at the bottom: ~d(8)=0~. At 4 p.m. on Saturday, he has left the bottom and has not come back to it: ~m(8)>0~. So ~h(8)>0~.

      So ~0~ lies between ~h(2)~ and ~h(8)~. By the intermediate value theorem, ~h~ is zero somewhere on $[2\,;8]$: **there is still a place that he passes at the same time on both days**.

5.
   a. The number ~k(t)~ is the increase, in kilometres, of the distance from the bottom between times ~t~ and ~t+5~. If ~t~ is in $[0\,;5]$, then ~t+5~ is in $[5\,;10]$: ~k(t)~ exists. The function $t\mapsto m(t+5)$ is continuous, as a composite of continuous functions, so **~k~ is continuous on $[0\,;5]$**, as a difference of continuous functions.
   b. We calculate:

      $$\begin{align*} k(0)+k(5) &= m(5)-m(0)+m(10)-m(5) \\ &= m(10)-m(0) \\ &= 15 \end{align*}$$

      If ~k(0)~ and ~k(5)~ were both strictly less than ~7.5~, their sum would be strictly less than ~15~. If they were both strictly greater than ~7.5~, it would be strictly greater than ~15~. Both cases are impossible, so **~7.5~ lies between ~k(0)~ and ~k(5)~**.

   c. The function ~k~ is continuous on $[0\,;5]$ and ~7.5~ lies between ~k(0)~ and ~k(5)~. By the intermediate value theorem, there is a real number $t_1$ in $[0\,;5]$ such that $k(t_1)=7.5$.

      **Between times $t_1$ and $t_1+5$, the distance from the bottom increases by exactly ~7.5~ km.** This result is true for any continuous walk, whatever the pace and the breaks.
