We write that the two rectangles have the same ratio of length to width; the resulting equation is all we need for the rest.

1. The sides of the remaining rectangle are ~1~ and ~x-1~. There are two cases.

   - If ~x>=2~, its length is ~x-1~ and its width is ~1~. Its ratio is ~x-1~, which is never equal to ~x~: the rectangle is not golden.
   - If ~1<x<2~, its length is ~1~ and its width is ~x-1~. The rectangle is golden if and only if $x=\dfrac{1}{x-1}$. Since ~x-1>0~, this is equivalent to ~x(x-1)=1~, that is, to ~x^2-x-1=0~.

   The discriminant is $\Delta=1+4=5$, and the solutions are $\dfrac{1-\sqrt{5}}{2}$, which is negative, and $\dfrac{1+\sqrt{5}}{2}\approx1.618$, which does lie between ~1~ and ~2~. **So there is only one possible value:** $\phi=\dfrac{1+\sqrt{5}}{2}\approx1.618$.

2. We know that $\phi^2=\phi+1$. We also have $\phi(\phi-1)=1$, so $\dfrac{1}{\phi}=\phi-1$. Then:

   $$\begin{align*} \phi^3 &= \phi(\phi+1)=\phi^2+\phi \\ &= 2\phi+1 \end{align*}$$

   $$\begin{align*} \phi^4 &= \phi(2\phi+1)=2\phi^2+\phi \\ &= 3\phi+2 \end{align*}$$

3. The triangle ~MBC~ is right-angled at ~B~, with $MB=\dfrac{1}{2}$ and ~BC=1~. By Pythagoras' theorem, $MC^2=\dfrac{1}{4}+1=\dfrac{5}{4}$, so $ME=MC=\dfrac{\sqrt{5}}{2}$. Hence:

   $$AE=AM+ME=\dfrac{1}{2}+\dfrac{\sqrt{5}}{2}=\phi$$

   We only need to place the point ~F~ such that ~AEFD~ is a rectangle: its length is $\phi$ and its width is ~AD=1~. **It is a golden rectangle.**

   ```figure
   fenetre: -0.2 ; 1.85 ; -0.25 ; 1.25
   taille: moyenne
   description: The square ABCD, the midpoint M of side AB, the arc with centre M going from C to E on the ray MB, and the rectangle AEFD.
   ---
   A = point(0, 0, etiquette="bas")
   B = point(1, 0, etiquette="bas")
   C = point(1, 1, etiquette="haut")
   D = point(0, 1, etiquette="haut")
   M = point(0.5, 0, etiquette="bas")
   E = point(1.618, 0, etiquette="bas")
   F = point(1.618, 1, etiquette="haut")
   polygone(A, B, C, D, couleur="bleu", remplissage="bleu", opacite_fond=0.2)
   segment(M, C, couleur="orange")
   arc(E, M, C, couleur="orange")
   segment(B, E, couleur="noir", trait="tirets")
   segment(E, F, couleur="noir", trait="tirets")
   segment(F, C, couleur="noir", trait="tirets")
   ```

4. Take the width of the sheet as the unit and let ~x~ be its length. The length of a sheet of A4 paper is less than twice its width, so the folded sheet has length ~1~ and width $\dfrac{x}{2}$. The equality of the ratios is:

   $$x=\dfrac{1}{\frac{x}{2}}=\dfrac{2}{x}$$

   So ~x^2=2~ and, since ~x>0~, $x=\sqrt{2}\approx1.414$. This is not $\phi$: **a sheet of A4 paper is not a golden rectangle.**
