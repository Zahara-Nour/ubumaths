Keeping the same shape when the sheet is cut in half leaves only one possible quotient, $\sqrt{2}$; the area of the A0 sheet then gives all the dimensions.

1.
   a. Half of the sheet has sides $\ell$ and $\dfrac{L}{2}$. Since $\dfrac{L}{2}<\ell$, its length is $\ell$ and its width is $\dfrac{L}{2}$. The two sheets have the same shape, so:

      $$\begin{align*} \dfrac{L}{\ell} &= \ell\div\dfrac{L}{2} \\ &= \ell\times\dfrac{2}{L}=\dfrac{2\ell}{L} \end{align*}$$

      We multiply both sides by $\dfrac{L}{\ell}$:

      $$\left(\dfrac{L}{\ell}\right)^2=\dfrac{2\ell}{L}\times\dfrac{L}{\ell}=2$$

      The number $\dfrac{L}{\ell}$ is positive, so **$\dfrac{L}{\ell}=\sqrt{2}$**.

   b. If ~L~ and $\ell$ were whole numbers of millimetres, then $\sqrt{2}=\dfrac{L}{\ell}$ would be the quotient of two integers: this is impossible. **No sheet with whole-number dimensions has exactly this shape.**

2.
   a. To go from A0 to A4, we cut in half four times. The area is divided by $2^4=16$. Now ~1~ m² is equal to ~10000~ cm², and $\dfrac{10000}{16}=625$. **The area of an A4 sheet is ~625~ cm².**
   b. The area is $L\times\ell$ and $L=\ell\sqrt{2}$, so:

      $$\begin{align*} \ell\sqrt{2}\times\ell &= 625 \\ \ell^2 &= \dfrac{625}{\sqrt{2}} \end{align*}$$

      Since $\ell$ is positive:

      $$\begin{align*} \ell &= \sqrt{\dfrac{625}{\sqrt{2}}}\approx21.02 \\ L &= \ell\sqrt{2}\approx29.73 \end{align*}$$

      An A4 sheet measures about **~21.0~ cm by ~29.7~ cm**.

3. We divide by ~3~: $\dfrac{297}{210}=\dfrac{99}{70}$. Since $99=3^2\times11$ and $70=2\times5\times7$, **the fraction $\dfrac{99}{70}$ is in its lowest terms**.

   With a calculator, $\dfrac{99}{70}\approx1.414286$ and $\sqrt{2}\approx1.414214$. The difference is about ~0.000072~: **it is indeed less than ~10^{-4}~**. So the standard gives the right shape, very nearly.

4. The area of an A4 sheet is $\dfrac{1}{16}$ m², and $\dfrac{80}{16}=5$. **An A4 sheet weighs ~5~ g.**

   There are ~20-5=15~ g left for the sheets, and $15=3\times5$: we can put in **~3~ sheets at most**.

5.
   a. The A4 sheet is half of the A3 sheet. So the length of A4 is the width of A3. To go from A4 to A3, the width $\ell$ becomes $L=\ell\sqrt{2}$: lengths are multiplied by $\sqrt{2}\approx1.414$. **We choose ~141~%.** The area is multiplied by $(\sqrt{2})^2$, that is, by **~2~**.
   b. We do the opposite operation: lengths are multiplied by $\dfrac{1}{\sqrt{2}}=\dfrac{\sqrt{2}}{2}\approx0.707$. **We choose ~71~%.** The area is multiplied by $\left(\dfrac{1}{\sqrt{2}}\right)^2$, that is, by **$\dfrac{1}{2}$**.

6.
   a. The crease is the diagonal of a square with side $\ell$. According to Pythagoras' theorem, the square of its length is $\ell^2+\ell^2=2\ell^2$. So the crease measures **$\ell\sqrt{2}$, that is, ~L~**: it has the same length as the long edge of the sheet. By laying the crease along this edge, we can check a sheet without a ruler.

      ```figure
      fenetre: -0.8 ; 4.8 ; -0.8 ; 3.4
      taille: moyenne
      description: The sheet with length L and width ℓ, the square with side ℓ and its diagonal. An arc of a circle carries the diagonal over to the length of the sheet.
      ---
      P = point(0, 0, visible=faux)
      Q = point(4.243, 0, visible=faux)
      R = point(4.243, 3, visible=faux)
      S = point(0, 3, visible=faux)
      polygone(P, Q, R, S, couleur="bleu", epaisseur=2)
      T = point(3, 0, visible=faux)
      U = point(3, 3, visible=faux)
      segment(T, U, couleur="bleu", trait="tirets")
      segment(P, U, couleur="orange", epaisseur=2)
      arc(P, rayon=4.243, debut=0, fin=45, couleur="gris", trait="tirets")
      texte(2.121, -0.4, "L")
      texte(-0.4, 1.5, "ℓ")
      texte(1.5, 2.65, "ℓ")
      ```

   b. For the whole sheet, the quotient is $\dfrac{11}{8.5}\approx1.29$. The half has sides ~8.5~ and ~5.5~ inches, and its quotient is $\dfrac{8.5}{5.5}\approx1.55$. The two quotients are different: **the shape changes when we cut the sheet in half**.
