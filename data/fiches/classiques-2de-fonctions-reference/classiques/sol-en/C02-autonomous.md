The idea is to use Pythagoras' theorem, then to simplify the formula: the distance to the horizon depends on the square root of the height.

1. The triangle $OHM$ is right-angled at ~H~, with $OH=6\,371$ and $OM=6\,371+h$. By Pythagoras' theorem:

   $$\begin{align*} MH^2 &= (6\,371+h)^2-6\,371^2 \\ &= 2\times6\,371\times h+h^2 \\ &= 12\,742h+h^2 \end{align*}$$

   **$MH^2=12\,742h+h^2$, with ~h~ in kilometres.**

   For an eye at ~2~ m, ~h=0.002~ and $MH^2=25.484+0.000004$. So $MH=\sqrt{25.484004}$. **The horizon is about ~5.05~ km away.** The term ~h^2~ is tiny compared with $12\,742h$: **we can ignore ~h^2~**.

   We keep $MH^2\approx12\,742h$. With ~x~ in metres, $h=\dfrac{x}{1\,000}$, so $MH^2\approx12.742x$. Since $MH$ is positive:

   $$\begin{align*} MH &\approx \sqrt{12.742x} \\ &\approx \sqrt{12.742}\times\sqrt{x} \end{align*}$$

   Now $\sqrt{12.742}\approx3.57$. **The distance to the horizon is close to $D(x)=3.57\sqrt{x}$.**

2. We work out a few values, then draw the graph.

   | $x$ | $1$ | $4$ | $9$ | $25$ | $100$ |
   | --- | --- | --- | --- | --- | --- |
   | $D(x)$ | $3.57$ | $7.14$ | $10.71$ | $17.85$ | $35.7$ |

   ```courbe
   x: 0 ; 105
   y: 0 ; 40
   grille: 10 ; 5
   axes: x = x (m) ; y = D(x) (km)
   D(x) = 3.57*sqrt(x) sur [0 ; 100]   bleu
   taille: moyenne
   description: Graph of the function D on the interval [0 ; 100]. It starts at the origin, goes up quickly at first, then more and more slowly.
   ```

   ~D(x)=50~ is equivalent to $\sqrt{x}=\dfrac{50}{3.57}$, so $x=\left(\dfrac{50}{3.57}\right)^2$, that is $x\approx196$. **You must climb to about ~196~ m for the horizon to be ~50~ km away.**

   ~D(x)>=20~ is equivalent to $\sqrt{x}\geqslant\dfrac{20}{3.57}$. Both sides are positive and the square function is increasing on $[0\,;+\infty[$. So the inequality is equivalent to $x\geqslant\left(\dfrac{20}{3.57}\right)^2$, and $\left(\dfrac{20}{3.57}\right)^2\approx31.4$. **The horizon is at least ~20~ km away when the eye is at least about ~31.4~ m high.**

   Finally, $\sqrt{4x}=2\sqrt{x}$, so ~D(4x)=2D(x)~. **To see twice as far, you must climb four times as high.**

3. Let ~L~ be the lamp, ~M~ the sailor's eye and ~H~ the point where $[LM]$ touches the sea. The diagram is not to scale.

   ```figure
   fenetre: -5.2 ; 3.6 ; 3.2 ; 5.8
   taille: moyenne
   description: An arc of a circle represents the sea. The lamp L is above the sea on the left, the eye M is above the sea on the right. The segment [LM] touches the arc at a single point, H, between L and M.
   ---
   O = point(0, 0, visible=faux)
   arc(O, rayon=5, debut=55, fin=138, couleur="bleu", epaisseur=2)
   L = point(-4, 5, etiquette="haut")
   M = point(2, 5, etiquette="haut")
   H = point(0, 5, etiquette="haut")
   segment(L, M, couleur="orange", epaisseur=2)
   segment(L, point(-3.123, 3.904, visible=faux), couleur="gris", epaisseur=3)
   segment(M, point(1.857, 4.642, visible=faux), couleur="gris", epaisseur=3)
   texte(-4.3, 4.1, "64 m")
   texte(2.75, 4.95, "4 m")
   ```

   Seen from the lamp, the point ~H~ is on the horizon. Seen by the sailor too. So:

   $$\begin{align*} LM &= LH+HM \\ &= D(64)+D(4) \\ &= 3.57\times8+3.57\times2 \\ &= 35.7 \end{align*}$$

   **The lamp can be seen from up to about ~35.7~ km away.**

   $D(68)=3.57\sqrt{68}$, that is $D(68)\approx29.4$. **This person is wrong**: $\sqrt{64}+\sqrt{4}=10$, whereas $\sqrt{64+4}\approx8.2$. In general, $\sqrt{a}+\sqrt{b}$ is not equal to $\sqrt{a+b}$.

4. The plane is at $10\,000$ m and the station at $400\,000$ m.

   - Plane, model: $3.57\sqrt{10\,000}=357$.
   - Plane, exact value: $MH^2=127\,420+100$, so $MH=\sqrt{127\,520}$ and $MH\approx357$.
   - Station, model: $3.57\sqrt{400\,000}\approx2\,258$.
   - Station, exact value: $MH^2=5\,096\,800+160\,000$, so $MH=\sqrt{5\,256\,800}$ and $MH\approx2\,293$.

   For the plane, we find ~357~ km in both cases. For the station, the error is $2\,293-2\,258=35$ km. Since $\dfrac{35}{2\,293}\approx0.015$, this is about ~1.5~ % of the exact value. **The model is good as long as the height is small compared with the radius of the Earth.** Even for the station, the error is still small.
