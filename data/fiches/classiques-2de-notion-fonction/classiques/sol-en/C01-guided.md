The idea is to keep track of the water: each second brings in the same volume, and the height gained depends on how wide the vase is at that level.

1.
   a. The volume is ~50*20=1000~, that is **~1000~ cm³**. Water flows in at ~20~ cm³ per second, and ~1000/20=50~. **The vase is full after ~50~ seconds.**
   b. After ~t~ seconds, ~20t~ cm³ of water have flowed in. This water forms a cylinder with base ~50~ cm² and height ~h(t)~, so ~50h(t)=20t~. Therefore **~h(t)=0.4t~**. The domain of ~h~ is $[0\,;50]$, because the vase is full after ~50~ seconds. The height is proportional to the time: **the graph is a line segment**, from the origin to the point with coordinates $(50\,;20)$.
   c. With a base of ~100~ cm², we have ~100h(t)=20t~, so ~h(t)=0.2t~. The water was rising by ~0.4~ cm per second; it now rises by ~0.2~ cm per second. **It rises half as fast**: the same volume spreads over an area twice as large.

2.
   a. The volume of the bottom cylinder is ~100*10=1000~ cm³. Since ~1000/50=20~, **it is full after ~20~ seconds**. The volume of the top cylinder is ~25*10=250~ cm³. Since ~250/50=5~, it takes ~5~ seconds to fill. **The vase is full after ~25~ seconds.**
   b. On $[0\,;20]$, the water is in the bottom cylinder: ~100h(t)=50t~, so **~h(t)=0.5t~**.

      On $[20\,;25]$, the bottom cylinder is full: the height is already ~10~ cm. Since time ~20~, ~50(t-20)~ cm³ have flowed into the top cylinder, whose base is ~25~ cm². The water has risen by ~2(t-20)~ cm there. So:

      $$\begin{align*} h(t) &= 10+2(t-20) \\ &= 10+2t-40 \\ &= 2t-30 \end{align*}$$

      For ~t=20~, we find ~0.5*20=10~ and ~2*20-30=10~. **Both expressions do give ~10~ cm.**

   c. The graph is made of two line segments. The second one is steeper: the water rises faster in the narrow part.

      ```courbe
      x: 0 ; 26
      y: 0 ; 22
      grille: 2 ; 2
      axes: x = t (s) ; y = h(t) (cm)
      données: (0 ; 0) ; (20 ; 10) ; (25 ; 20)
      taille: moyenne
      description: Graph made of two line segments joining the points (0 ; 0), (20 ; 10) and (25 ; 20).
      ```

   d. On $[0\,;20]$, the height is at most ~10~ cm, so the value we want is in $[20\,;25]$. We solve ~2t-30=14~: ~2t=44~, so ~t=22~. **The value whose image is ~14~ is ~22~**: the height of the water is ~14~ cm after ~22~ seconds.
   e. The vase is ~20~ cm high, so half its height is ~10~ cm. This height is reached **after ~20~ seconds**. Since ~20/25=0.8~, this is **~80~ % of the total time**.

3.
   a. Where the vase is wide, the volume that flows in during one second spreads over a large area: the water rises slowly. **Where the vase is narrow, the water rises fast.** On the graph, a slow rise gives a gentle slope and a fast rise gives a steep slope.
   b. We compare the slope at the beginning, in the middle and at the end.

      - **Graph ~1~: vase B.** The slope is gentle at first, then steeper and steeper. The vase is wide at the bottom and narrow at the top.
      - **Graph ~2~: vase D.** The slope is steep at the beginning and at the end, and gentler in the middle. The vase is narrow at the bottom, wide in the middle, narrow at the top.
      - **Graph ~3~: vase A.** The slope is very steep at first, then gentler and gentler. The vase is narrow at the bottom and wide at the top.
      - **Graph ~4~: vase C.** The slope is gentle at the beginning and at the end, and very steep in the middle. The vase is wide at the bottom, narrow in the middle, wide at the top.

   c. Half the height is ~6~ cm. We read that graphs ~2~ and ~4~ pass through the point with coordinates $(6\,;6)$: these are **vases C and D**.

      In both of these vases, the top half is the image of the bottom half in a horizontal mirror. So the two halves have the same volume. As the flow rate is constant, each half takes ~6~ seconds to fill.

4.
   a. The cross-section of the glass is a triangle with its tip at the bottom. Let ~S~ be the tip, ~O~ the centre of the rim and ~P~ a point on the rim: ~SO=10~ and ~OP=5~. The segment $[SO]$ meets the surface of the water at ~M~ and the segment $[SP]$ meets it at ~N~, with ~SM=x~. The lines $(MN)$ and $(OP)$ are horizontal, so they are parallel. The triangles ~SMN~ and ~SOP~ are therefore similar:

      $$\dfrac{SM}{SO}=\dfrac{MN}{OP} \text{ so } \dfrac{x}{10}=\dfrac{MN}{5}$$

      We get $MN=\dfrac{5x}{10}=\dfrac{x}{2}$: **the surface of the water is a disc of radius $\dfrac{x}{2}$.**

   b. The water forms a cone of height ~x~ and radius $\dfrac{x}{2}$. Its volume is one third of the area of the base times the height:

      $$\begin{align*} V(x) &= \dfrac{1}{3}\times\pi\times\left(\dfrac{x}{2}\right)^2\times x \\ &= \dfrac{1}{3}\times\dfrac{\pi x^2}{4}\times x \\ &= \dfrac{\pi x^3}{12} \end{align*}$$

      The height of the water goes from ~0~ to ~10~ cm: the domain of ~V~ is $[0\,;10]$. To one decimal place, we get:

      | $x$ | $2$ | $4$ | $6$ | $8$ | $10$ |
      | --- | --- | --- | --- | --- | --- |
      | $V(x)$ | $2.1$ | $16.8$ | $56.5$ | $134.0$ | $261.8$ |

   c. We have $V(5)=\dfrac{125\pi}{12}$ and $V(10)=\dfrac{1000\pi}{12}$. Since ~1000=8*125~, we get $V(5)=\dfrac{V(10)}{8}$. **A glass filled to half its height is not half full: it holds only one eighth of its capacity.**
   d. We want $V(x)=\dfrac{V(10)}{2}$:

      $$\dfrac{\pi x^3}{12}=\dfrac{1}{2}\times\dfrac{1000\pi}{12}$$

      We multiply both sides by ~12~, then divide them by $\pi$: **~x^3=500~**.

      With a calculator, $7.93^3\approx498.7$ and $7.94^3\approx500.6$. The greater the height, the more water there is. So **~7.93<x<7.94~**. The glass is half full when the water reaches about ~7.9~ cm, which is **almost ~80~ % of the height**.

5.
   a. We read the coordinates of the endpoints of the segments: $(0\,;0)$, $(2\,;4)$, $(8\,;6)$ and $(10\,;10)$.

      - Bottom cylinder: ~4~ cm, filled in ~2~ seconds.
      - Middle cylinder: ~6-4=2~ cm, filled in ~8-2=6~ seconds.
      - Top cylinder: ~10-6=4~ cm, filled in ~10-8=2~ seconds.

   b. We multiply the flow rate by the time to get the volume, then divide by the height to get the area of the base.

      - Bottom: ~30*2=60~ cm³ and ~60/4=15~ cm².
      - Middle: ~30*6=180~ cm³ and ~180/2=90~ cm².
      - Top: ~30*2=60~ cm³ and ~60/4=15~ cm².

      **The areas of the bases are ~15~, ~90~ and ~15~ cm².** The vase is narrow at the bottom, much wider in the middle, then narrow again.

      ```figure
      fenetre: -6 ; 11 ; -0.6 ; 10.6
      taille: petite
      description: Cross-section of a vase made of three cylinders, one on top of the other, 4 cm, 2 cm and 4 cm high. The middle one is much wider than the other two.
      ---
      segment(point(-2.19, 0, visible=faux), point(2.19, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(-2.19, 0, visible=faux), point(-2.19, 4, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(2.19, 0, visible=faux), point(2.19, 4, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(-2.19, 4, visible=faux), point(-5.35, 4, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(2.19, 4, visible=faux), point(5.35, 4, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(-5.35, 4, visible=faux), point(-5.35, 6, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(5.35, 4, visible=faux), point(5.35, 6, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(-5.35, 6, visible=faux), point(-2.19, 6, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(5.35, 6, visible=faux), point(2.19, 6, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(-2.19, 6, visible=faux), point(-2.19, 10, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(2.19, 6, visible=faux), point(2.19, 10, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(7, 0, visible=faux), point(7, 10, visible=faux), couleur="gris", epaisseur=1)
      segment(point(6.6, 0, visible=faux), point(7.4, 0, visible=faux), couleur="gris", epaisseur=1)
      segment(point(6.6, 4, visible=faux), point(7.4, 4, visible=faux), couleur="gris", epaisseur=1)
      segment(point(6.6, 6, visible=faux), point(7.4, 6, visible=faux), couleur="gris", epaisseur=1)
      segment(point(6.6, 10, visible=faux), point(7.4, 10, visible=faux), couleur="gris", epaisseur=1)
      texte(9, 2, "4 cm")
      texte(9, 5, "2 cm")
      texte(9, 8, "4 cm")
      ```

   c. **The graph cannot go back down**: water only flows into the vase, so the height never decreases.

      **A vertical line segment is impossible**: at the same instant, the water would have several heights. It would not be the graph of a function, because a number can have only one image.
