The idea is to keep track of the water: each second brings in the same volume, and the height gained depends on how wide the vase is at that level.

1. The volume of the bottom cylinder is ~100*10=1000~ cm³. Since ~1000/50=20~, it is full after ~20~ seconds. The volume of the top cylinder is ~25*10=250~ cm³, and ~250/50=5~: it takes ~5~ more seconds to fill. **The domain of ~h~ is $[0\,;25]$.**

   On $[0\,;20]$, ~50t~ cm³ of water have flowed into a cylinder with base ~100~ cm². So ~100h(t)=50t~ and **~h(t)=0.5t~**.

   On $[20\,;25]$, the height is already ~10~ cm. The volume that has flowed into the top cylinder is ~50(t-20)~ cm³, and its base is ~25~ cm²: the water has risen by ~2(t-20)~ cm there. So:

   $$\begin{align*} h(t) &= 10+2(t-20) \\ &= 2t-30 \end{align*}$$

   **On $[20\,;25]$, ~h(t)=2t-30~.** Both expressions give ~10~ for ~t=20~: the graph is made of two line segments that meet.

   ```courbe
   x: 0 ; 26
   y: 0 ; 22
   grille: 2 ; 2
   axes: x = t (s) ; y = h(t) (cm)
   données: (0 ; 0) ; (20 ; 10) ; (25 ; 20)
   taille: moyenne
   description: Graph made of two line segments joining the points (0 ; 0), (20 ; 10) and (25 ; 20).
   ```

   On $[0\,;20]$, the height is at most ~10~ cm. So we solve ~2t-30=14~: ~2t=44~ and ~t=22~. **The value whose image is ~14~ is ~22~**: the height of the water is ~14~ cm after ~22~ seconds.

2. The same volume of water flows in during each second. Where the vase is wide, this volume spreads out: the water rises slowly and the slope of the graph is gentle. Where the vase is narrow, the water rises fast and the slope is steep.

   - **Graph ~1~: vase B.** It gets steeper and steeper: the vase is wide at the bottom and narrow at the top.
   - **Graph ~2~: vase D.** It is less steep in the middle: the vase is narrow at the bottom, wide in the middle, narrow at the top.
   - **Graph ~3~: vase A.** It gets less and less steep: the vase is narrow at the bottom and wide at the top.
   - **Graph ~4~: vase C.** It is steeper in the middle: the vase is wide at the bottom, narrow in the middle, wide at the top.

   The vases filled to half their height after ~6~ seconds are **vases C and D**. Their top half is the image of their bottom half in a horizontal mirror: the two halves have the same volume. As the flow rate is constant, each half takes ~6~ seconds to fill.

3. We first look for the radius of the surface of the water. Let ~S~ be the tip, ~O~ the centre of the rim and ~P~ a point on the rim: ~SO=10~ and ~OP=5~. The segment $[SO]$ meets the surface of the water at ~M~ and the segment $[SP]$ meets it at ~N~, with ~SM=x~. The lines $(MN)$ and $(OP)$ are parallel. The triangles ~SMN~ and ~SOP~ are similar, so $\dfrac{x}{10}=\dfrac{MN}{5}$, and $MN=\dfrac{x}{2}$.

   The water forms a cone of height ~x~ and radius $\dfrac{x}{2}$. For ~x~ in $[0\,;10]$:

   $$\begin{align*} V(x) &= \dfrac{1}{3}\times\pi\times\left(\dfrac{x}{2}\right)^2\times x \\ &= \dfrac{\pi x^3}{12} \end{align*}$$

   At half the height, $V(5)=\dfrac{125\pi}{12}$. The full glass holds $V(10)=\dfrac{1000\pi}{12}$, and ~1000=8*125~. **Filled to half its height, the glass holds only one eighth of its capacity.**

   The glass is half full when $V(x)=\dfrac{V(10)}{2}$:

   $$\dfrac{\pi x^3}{12}=\dfrac{1}{2}\times\dfrac{1000\pi}{12}$$

   This is equivalent to ~x^3=500~. With a calculator, $7.93^3\approx498.7$ and $7.94^3\approx500.6$. The greater the height, the more water there is, so **~7.93<x<7.94~**. The water comes up to about ~7.9~ cm, almost ~80~ % of the height of the glass.

4. The graph is made of three line segments, so the vase is made of three cylinders. We read the coordinates of the endpoints: $(0\,;0)$, $(2\,;4)$, $(8\,;6)$ and $(10\,;10)$. We multiply the flow rate by the time to get the volume, then divide by the height to get the area of the base.

   - Bottom: ~4~ cm in ~2~ seconds. The volume is ~30*2=60~ cm³ and the base ~60/4=15~ cm².
   - Middle: ~2~ cm in ~6~ seconds. The volume is ~30*6=180~ cm³ and the base ~180/2=90~ cm².
   - Top: ~4~ cm in ~2~ seconds. The volume is ~30*2=60~ cm³ and the base ~60/4=15~ cm².

   **The cylinders are ~4~, ~2~ and ~4~ cm high, and the areas of their bases are ~15~, ~90~ and ~15~ cm².** The middle part is much wider than the other two.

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

   **A filling graph never goes back down**: water only flows into the vase. **It contains no vertical line segment**: at the same instant, the water would have several heights, and it would not be the graph of a function.
