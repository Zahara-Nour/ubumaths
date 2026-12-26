In 1647, the Jesuit Grégoire de Saint-Vincent published a surprising property of the areas under the hyperbola. Soon afterwards, people understood that logarithms were hidden in it.

Let $f$ be the function defined on $]0\,;+\infty[$ by $f(x)=\dfrac{1}{x}$. For $0<a<b$, let $A(a\,;b)$ be the area under the curve of $f$ between the $x$-coordinates $a$ and $b$. Do not use the function $\ln$ before question 4.

1. Two bounds for an area. We cut $[1\,;2]$ into $4$ intervals of equal width. On each one, we draw a rectangle under the curve and a rectangle that goes above it.

   ```figure
   fenetre: -0.75 ; 11.5 ; -0.8 ; 6
   taille: grande
   description: The decreasing curve of f between 0.88 and 2.15. The interval from 1 to 2 is cut into four equal parts. On each part, a blue rectangle goes above the curve and an orange rectangle stays below it.
   ---
   pour i de 0 a 3:
     a = 1 + i/4
     b = a + 1/4
     polygone(point(5*a, 0, visible=faux), point(5*b, 0, visible=faux), point(5*b, 5*(1/a), visible=faux), point(5*a, 5*(1/a), visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
     polygone(point(5*a, 0, visible=faux), point(5*b, 0, visible=faux), point(5*b, 5*(1/b), visible=faux), point(5*a, 5*(1/b), visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
   pour i de 0 a 39:
     p = 0.88 + i*1.27/40
     q = p + 1.27/40
     segment(point(5*p, 5*(1/p), visible=faux), point(5*q, 5*(1/q), visible=faux), couleur="noir", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(11.35, 0, visible=faux), couleur="gris")
   vecteur(point(0, 0, visible=faux), point(0, 5.9, visible=faux), couleur="gris")
   segment(point(0, 5, visible=faux), point(5, 5, visible=faux), couleur="gris", trait="tirets")
   texte(5, -0.45, "1")
   texte(10, -0.45, "2")
   texte(-0.35, 5, "1")
   texte(-0.35, -0.45, "0")
   ```

   a. Calculate the sum of the areas of the rectangles under the curve, then that of the rectangles that go above it. Deduce a lower bound and an upper bound for $A(1\,;2)$, rounded to three decimal places.
   b. We now take $n$ intervals of equal width. Let $s_n$ be the lower sum and $S_n$ the upper sum. Show that:

      $$\begin{align*} s_n &= \dfrac{1}{n+1}+\dfrac{1}{n+2}+\ldots+\dfrac{1}{2n} \\ S_n &= \dfrac{1}{n}+\dfrac{1}{n+1}+\ldots+\dfrac{1}{2n-1} \end{align*}$$

   c. Show that $S_n-s_n=\dfrac{1}{2n}$. Which value of $n$ is enough to have a gap of $0.001$ between the two bounds for $A(1\,;2)$?
2. The property. Let $k$ be a strictly positive real number.
   a. Let $0<p<q$. Compare the area of the rectangle with base $[p\,;q]$ and height $\dfrac{1}{p}$ with the area of the rectangle with base $[kp\,;kq]$ and height $\dfrac{1}{kp}$. Do the same with the heights $\dfrac{1}{q}$ and $\dfrac{1}{kq}$.
   b. We cut $[a\,;b]$ and $[ka\,;kb]$ into $n$ intervals of equal width. Why do the areas $A(a\,;b)$ and $A(ka\,;kb)$ have the same lower sum and the same upper sum?
   c. Show that the gap between these two sums is $\dfrac{b-a}{n}\left(\dfrac{1}{a}-\dfrac{1}{b}\right)$. Deduce that $A(ka\,;kb)=A(a\,;b)$.
   d. Compare $A(1\,;2)$, $A(3\,;6)$ and $A(10\,;20)$.
3. Products and sums. For $x\geqslant1$, let $L(x)=A(1\,;x)$, with $L(1)=0$.
   a. Let $x\geqslant1$ and $y\geqslant1$. By splitting the interval of integration and using question 2), show that $L(xy)=L(x)+L(y)$.
   b. Show that $L(2)\geqslant\dfrac{1}{2}$, then that $L(2^n)=n\,L(2)$ for every integer $n\geqslant1$.
   c. Explain why $L(1\,024)\geqslant5$. The curve gets closer and closer to the $x$-axis. Does this mean that the area $L(x)$ stays below some fixed number?
4. With today's tools.
   a. Express $A(a\,;b)$ using the function $\ln$. What is $L(x)$?
   b. Find the equality $A(ka\,;kb)=A(a\,;b)$ again, in one line.
   c. For which $x$-coordinate $b>1$ is $A(1\,;b)=1$?
5. Sharing a region.
   a. We want to cut the region under the curve, between the $x$-coordinates $1$ and $16$, into four parts of equal area, using vertical lines. At which $x$-coordinates should we cut?
   b. Let $0<a<b$. Show that the vertical line with equation $x=\sqrt{ab}$ cuts the region between the $x$-coordinates $a$ and $b$ into two parts of equal area. Where should we cut between $1$ and $100$?
6. Calculating $\ln(2)$ without a scientific calculator. In 1668, William Brouncker filled the region between the $x$-coordinates $1$ and $2$ with smaller and smaller rectangles.

   ```figure
   fenetre: 3.9 ; 11 ; -0.65 ; 5.6
   taille: grande
   description: The region under the curve of f between 1 and 2, partly filled by four rectangles that do not overlap. Rectangle 1 goes from 1 to 2, from the bottom up to height 1/2. Rectangle 2 sits on top of it, on the left. Rectangle 3 sits on the left half of rectangle 2. Rectangle 4 sits on rectangle 1, to the right of rectangle 2.
   ---
   polygone(point(5, 0, visible=faux), point(10, 0, visible=faux), point(10, 2.5, visible=faux), point(5, 2.5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.2)
   polygone(point(5, 2.5, visible=faux), point(7.5, 2.5, visible=faux), point(7.5, 3.3333, visible=faux), point(5, 3.3333, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
   polygone(point(5, 3.3333, visible=faux), point(6.25, 3.3333, visible=faux), point(6.25, 4, visible=faux), point(5, 4, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.3)
   polygone(point(7.5, 2.5, visible=faux), point(8.75, 2.5, visible=faux), point(8.75, 2.8571, visible=faux), point(7.5, 2.8571, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.3)
   segment(point(5, 4, visible=faux), point(5, 5, visible=faux), couleur="gris")
   pour i de 0 a 39:
     p = 0.92 + i*1.23/40
     q = p + 1.23/40
     segment(point(5*p, 5*(1/p), visible=faux), point(5*q, 5*(1/q), visible=faux), couleur="noir", epaisseur=2)
   vecteur(point(4.3, 0, visible=faux), point(10.9, 0, visible=faux), couleur="gris")
   texte(5, -0.35, "1")
   texte(6.25, -0.35, "5/4")
   texte(7.5, -0.35, "3/2")
   texte(8.75, -0.35, "7/4")
   texte(10, -0.35, "2")
   texte(4.6, 2.5, "1/2")
   texte(4.6, 3.335, "2/3")
   texte(7.5, 1.25, "1")
   texte(6.25, 2.915, "2")
   texte(5.625, 3.665, "3")
   texte(8.125, 2.68, "4")
   ```

   a. Calculate the area of each of the four rectangles. Check that these areas are $\dfrac{1}{1\times2}$, $\dfrac{1}{3\times4}$, $\dfrac{1}{5\times6}$ and $\dfrac{1}{7\times8}$, and that their sum is equal to $s_4$. Rectangle 3 lies between the heights $\dfrac{2}{3}$ and $\dfrac{4}{5}$; rectangle 4 lies between $\dfrac{1}{2}$ and $\dfrac{4}{7}$.
   b. We go on filling the gaps in the same way. We accept that, for every integer $n\geqslant1$:

      $$\dfrac{1}{1\times2}+\dfrac{1}{3\times4}+\ldots+\dfrac{1}{(2n-1)\times2n}=s_n$$

      Using question 1), show that $0\leqslant\ln(2)-s_n\leqslant\dfrac{1}{2n}$. Deduce the limit of $s_n$.
   c. Complete the following function, which returns this sum of $n$ fractions. Run it for $n=1\,000$. What can be said about the error made on $\ln(2)$?

      ```python
      def brouncker(n):
          s = 0
          for i in range(1, n + 1):
              s = s + .........
          return s
      ```
