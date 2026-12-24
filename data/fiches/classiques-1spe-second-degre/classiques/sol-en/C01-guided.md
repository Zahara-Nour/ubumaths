"The same shape" means that two ratios are equal, which leads to a quadratic equation.

1.
   a. The sides of the remaining rectangle are ~1~ and ~x-1~. Since ~x<2~, we have ~x-1<1~: its length is ~1~ and its width is ~x-1~. The ratio of length to width is $\dfrac{x}{1}$ for the large rectangle and $\dfrac{1}{x-1}$ for the small one. The large rectangle is golden if and only if these ratios are equal.
   b. Since ~x-1>0~, we can multiply both sides by ~x-1~: the equality is equivalent to ~x(x-1)=1~, that is, to ~x^2-x-1=0~.
   c. The discriminant is $\Delta=1+4=5$. The solutions are:

      $$\dfrac{1-\sqrt{5}}{2} \text{ and } \dfrac{1+\sqrt{5}}{2}$$

      The first one is negative, because $\sqrt{5}>1$: it is not suitable, since ~x>1~. **The only possible value is** $x=\dfrac{1+\sqrt{5}}{2}\approx1.618$. We do have ~1<x<2~: the assumption of question a) is satisfied.

   d. If ~x>=2~, then ~x-1>=1~: the length of the remaining rectangle is ~x-1~ and its width is ~1~. Its ratio is ~x-1~, which is never equal to ~x~. So there is no golden rectangle with ~x>=2~.

2.
   a. The equality $\phi^2-\phi-1=0$ directly gives $\phi^2=\phi+1$. We also have $\phi^2-\phi=1$, that is $\phi(\phi-1)=1$. Dividing by $\phi$, which is not zero, we obtain $\dfrac{1}{\phi}=\phi-1$.
   b. We multiply by $\phi$, then replace $\phi^2$ with $\phi+1$:

      $$\begin{align*} \phi^3 &= \phi\times\phi^2 \\ &= \phi(\phi+1) \\ &= \phi^2+\phi \\ &= 2\phi+1 \end{align*}$$

      In the same way:

      $$\begin{align*} \phi^4 &= \phi\times\phi^3 \\ &= \phi(2\phi+1) \\ &= 2\phi^2+\phi \\ &= 2(\phi+1)+\phi \\ &= 3\phi+2 \end{align*}$$

3.
   a. The diagram, with the rectangle of question c) in dashed lines:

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

   b. The triangle ~MBC~ is right-angled at ~B~, with $MB=\dfrac{1}{2}$ and ~BC=1~. By Pythagoras' theorem:

      $$MC^2=\left(\dfrac{1}{2}\right)^2+1^2=\dfrac{5}{4}$$

      So $MC=\dfrac{\sqrt{5}}{2}$.

   c. The point ~E~ is on the circle, so ~ME=MC~. Since ~M~ is between ~A~ and ~E~:

      $$AE=AM+ME=\dfrac{1}{2}+\dfrac{\sqrt{5}}{2}=\dfrac{1+\sqrt{5}}{2}=\phi$$

      It remains to place the point ~F~ such that ~AEFD~ is a rectangle. Its length is $\phi$ and its width is ~AD=1~: **it is a golden rectangle.**

4.
   a. The sides of the folded sheet are ~1~ and $\dfrac{x}{2}$. The length of a sheet of A4 paper is less than twice its width, so $\dfrac{x}{2}<1$: the length of the folded sheet is ~1~ and its width is $\dfrac{x}{2}$. The two sheets have the same shape, so the ratios of length to width are equal.
   b. We have $\dfrac{1}{\frac{x}{2}}=\dfrac{2}{x}$. The equality becomes $x=\dfrac{2}{x}$, that is ~x^2=2~. Since ~x>0~, $x=\sqrt{2}\approx1.414$. Now $\phi\approx1.618$: **a sheet of A4 paper is not a golden rectangle.**
