The idea is that the product pressure × volume is constant: so the pressure is the reciprocal of the volume, multiplied by a fixed number.

1. We multiply each volume by the pressure:

   - $60\times1\,002=60\,120$
   - $50\times1\,199=59\,950$
   - $40\times1\,502=60\,080$
   - $30\times1\,995=59\,850$
   - $24\times2\,504=60\,096$
   - $20\times3\,003=60\,060$

   The farthest from $60\,000$ is $59\,850$. The difference is $60\,000-59\,850=150$, and $\dfrac{150}{60\,000}=0.0025$, that is ~0.25~ %. **All the products are within ~0.3~ % of $60\,000$: the measurements agree with the law.**

2. Let ~a~ and ~b~ be two volumes such that ~20<=a<b<=60~. The reciprocal function is decreasing on $]0\,;+\infty[$, so $\dfrac{1}{a}>\dfrac{1}{b}$. We multiply by $60\,000$, which is positive: ~P(a)>P(b)~. **The function ~P~ is decreasing on $[20\,;60]$.**

   $P(v)=1\,500$ for $v=\dfrac{60\,000}{1\,500}=40$. Since ~P~ is decreasing, $P(v)\leqslant P(40)$ is equivalent to ~v>=40~. **The pressure is less than or equal to $1\,500$ hPa for the volumes in $[40\,;60]$.**

   $P(60)=1\,000$ and $P(50)=1\,200$: the increase is ~200~ hPa. $P(30)=2\,000$ and $P(20)=3\,000$: the increase is $1\,000$ hPa. **The air is harder and harder to compress.**

   ```courbe
   x: 0 ; 70
   y: 0 ; 3200
   grille: 10 ; 500
   axes: x = v (mL) ; y = P(v) (hPa)
   P(x) = 60000/x sur [20 ; 60]   bleu
   r(x) = 2000 sur [0 ; 30]   orange
   s(x) = 1000 sur [0 ; 60]   vert
   aire: r ; 0 ; 30
   aire: s ; 0 ; 60
   points: M(30 ; 2000), N(60 ; 1000)
   taille: moyenne
   description: Decreasing graph of the function P on the interval [20 ; 60], with two rectangles that have the origin as a vertex. The opposite vertex is M(30 ; 2000) for one, N(60 ; 1000) for the other.
   ```

   For the point with x-coordinate ~v~, the rectangle has width ~v~ and height ~P(v)~. Its area is $v\times\dfrac{60\,000}{v}$, that is $60\,000$. **All these rectangles have the same area.** This is the law, read on the graph. It is drawn for ~M~ and ~N~: $30\times2\,000=60\,000$ and $60\times1\,000=60\,000$.

3. At the surface, the pressure is ~1~ bar and the product is ~1*6=6~. At ~x~ metres, it is still ~6~, so $\left(1+\dfrac{x}{10}\right)\times B(x)=6$. Then:

   $$B(x)=\dfrac{6}{1+\dfrac{x}{10}}$$

   We multiply the numerator and the denominator by ~10~: **$B(x)=\dfrac{60}{10+x}$**.

   Let ~0<=a<b<=40~. Then ~0<10+a<10+b~. The reciprocal function is decreasing on $]0\,;+\infty[$, so $\dfrac{1}{10+a}>\dfrac{1}{10+b}$. We multiply by ~60~, which is positive: ~B(a)>B(b)~. **The function ~B~ is decreasing on $[0\,;40]$.**

   $\dfrac{60}{10+x}=4$ is equivalent to ~60=4(10+x)~, so ~10+x=15~ and ~x=5~. **The volume is ~4~ L at a depth of ~5~ m.**

   ~B(0)=6~, ~B(10)=3~, ~B(30)=1.5~ and ~B(40)=1.2~. **The balloon loses ~3~ L over the first ten metres, and only ~0.3~ L between ~30~ and ~40~ m.**

4. At ~10~ m, the pressure is ~1+10/10=2~ bars. The product is ~2*5=10~. For a volume of ~6~ L at ~x~ metres:

   $$6\left(1+\dfrac{x}{10}\right)=10$$

   We multiply by ~10~: ~6(10+x)=100~, so ~60+6x=100~ and $x=\dfrac{40}{6}=\dfrac{20}{3}$. The volume of ~6~ L is reached at a depth of about ~6.7~ m. The diver started at ~10~ m, and $10-\dfrac{20}{3}=\dfrac{10}{3}$. **The danger starts after coming up about ~3.3~ m.** At the surface, the air would take up ~10~ L.

   **A diver must never hold their breath: they breathe out while coming up.**
