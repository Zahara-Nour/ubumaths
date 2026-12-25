For every integer $n\geqslant1$, we define $H_n=1+\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}$. Adding a million fractions by hand is impossible. Yet an integral gives a very good idea of the result. The figure shows the curve of the function $x\mapsto\dfrac{1}{x}$ and, on each interval $[k\,;k+1]$, two rectangles of heights $\dfrac{1}{k}$ and $\dfrac{1}{k+1}$.

```figure
fenetre: -0.6 ; 8.2 ; -0.7 ; 5.2
taille: moyenne
description: The curve y = 1/x, decreasing. On each of the intervals from 1 to 2, 2 to 3, 3 to 4 and 4 to 5, a blue rectangle goes above the curve and an orange rectangle stays below it.
---
polygone(point(1.4, 0, visible=faux), point(2.8, 0, visible=faux), point(2.8, 4, visible=faux), point(1.4, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
polygone(point(1.4, 0, visible=faux), point(2.8, 0, visible=faux), point(2.8, 2, visible=faux), point(1.4, 2, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
polygone(point(2.8, 0, visible=faux), point(4.2, 0, visible=faux), point(4.2, 2, visible=faux), point(2.8, 2, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
polygone(point(2.8, 0, visible=faux), point(4.2, 0, visible=faux), point(4.2, 1.333, visible=faux), point(2.8, 1.333, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
polygone(point(4.2, 0, visible=faux), point(5.6, 0, visible=faux), point(5.6, 1.333, visible=faux), point(4.2, 1.333, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
polygone(point(4.2, 0, visible=faux), point(5.6, 0, visible=faux), point(5.6, 1, visible=faux), point(4.2, 1, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
polygone(point(5.6, 0, visible=faux), point(7, 0, visible=faux), point(7, 1, visible=faux), point(5.6, 1, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
polygone(point(5.6, 0, visible=faux), point(7, 0, visible=faux), point(7, 0.8, visible=faux), point(5.6, 0.8, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
segment(point(1.19, 4.706, visible=faux), point(1.349, 4.15, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.349, 4.15, visible=faux), point(1.509, 3.712, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.509, 3.712, visible=faux), point(1.668, 3.358, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.668, 3.358, visible=faux), point(1.827, 3.065, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.827, 3.065, visible=faux), point(1.986, 2.819, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.986, 2.819, visible=faux), point(2.146, 2.61, visible=faux), couleur="noir", epaisseur=2)
segment(point(2.146, 2.61, visible=faux), point(2.305, 2.43, visible=faux), couleur="noir", epaisseur=2)
segment(point(2.305, 2.43, visible=faux), point(2.464, 2.273, visible=faux), couleur="noir", epaisseur=2)
segment(point(2.464, 2.273, visible=faux), point(2.623, 2.135, visible=faux), couleur="noir", epaisseur=2)
segment(point(2.623, 2.135, visible=faux), point(2.783, 2.013, visible=faux), couleur="noir", epaisseur=2)
segment(point(2.783, 2.013, visible=faux), point(2.942, 1.904, visible=faux), couleur="noir", epaisseur=2)
segment(point(2.942, 1.904, visible=faux), point(3.101, 1.806, visible=faux), couleur="noir", epaisseur=2)
segment(point(3.101, 1.806, visible=faux), point(3.26, 1.718, visible=faux), couleur="noir", epaisseur=2)
segment(point(3.26, 1.718, visible=faux), point(3.42, 1.638, visible=faux), couleur="noir", epaisseur=2)
segment(point(3.42, 1.638, visible=faux), point(3.579, 1.565, visible=faux), couleur="noir", epaisseur=2)
segment(point(3.579, 1.565, visible=faux), point(3.738, 1.498, visible=faux), couleur="noir", epaisseur=2)
segment(point(3.738, 1.498, visible=faux), point(3.897, 1.437, visible=faux), couleur="noir", epaisseur=2)
segment(point(3.897, 1.437, visible=faux), point(4.057, 1.381, visible=faux), couleur="noir", epaisseur=2)
segment(point(4.057, 1.381, visible=faux), point(4.216, 1.328, visible=faux), couleur="noir", epaisseur=2)
segment(point(4.216, 1.328, visible=faux), point(4.375, 1.28, visible=faux), couleur="noir", epaisseur=2)
segment(point(4.375, 1.28, visible=faux), point(4.534, 1.235, visible=faux), couleur="noir", epaisseur=2)
segment(point(4.534, 1.235, visible=faux), point(4.694, 1.193, visible=faux), couleur="noir", epaisseur=2)
segment(point(4.694, 1.193, visible=faux), point(4.853, 1.154, visible=faux), couleur="noir", epaisseur=2)
segment(point(4.853, 1.154, visible=faux), point(5.012, 1.117, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.012, 1.117, visible=faux), point(5.171, 1.083, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.171, 1.083, visible=faux), point(5.331, 1.051, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.331, 1.051, visible=faux), point(5.49, 1.02, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.49, 1.02, visible=faux), point(5.649, 0.991, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.649, 0.991, visible=faux), point(5.808, 0.964, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.808, 0.964, visible=faux), point(5.968, 0.938, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.968, 0.938, visible=faux), point(6.127, 0.914, visible=faux), couleur="noir", epaisseur=2)
segment(point(6.127, 0.914, visible=faux), point(6.286, 0.891, visible=faux), couleur="noir", epaisseur=2)
segment(point(6.286, 0.891, visible=faux), point(6.445, 0.869, visible=faux), couleur="noir", epaisseur=2)
segment(point(6.445, 0.869, visible=faux), point(6.604, 0.848, visible=faux), couleur="noir", epaisseur=2)
segment(point(6.604, 0.848, visible=faux), point(6.764, 0.828, visible=faux), couleur="noir", epaisseur=2)
segment(point(6.764, 0.828, visible=faux), point(6.923, 0.809, visible=faux), couleur="noir", epaisseur=2)
segment(point(6.923, 0.809, visible=faux), point(7.082, 0.791, visible=faux), couleur="noir", epaisseur=2)
segment(point(7.082, 0.791, visible=faux), point(7.242, 0.773, visible=faux), couleur="noir", epaisseur=2)
segment(point(7.242, 0.773, visible=faux), point(7.401, 0.757, visible=faux), couleur="noir", epaisseur=2)
segment(point(7.401, 0.757, visible=faux), point(7.56, 0.741, visible=faux), couleur="noir", epaisseur=2)
vecteur(point(0, 0, visible=faux), point(7.98, 0, visible=faux), couleur="gris")
vecteur(point(0, 0, visible=faux), point(0, 5, visible=faux), couleur="gris")
segment(point(0, 4, visible=faux), point(1.4, 4, visible=faux), couleur="gris", trait="tirets")
texte(1.4, -0.35, "1")
texte(2.8, -0.35, "2")
texte(4.2, -0.35, "3")
texte(5.6, -0.35, "4")
texte(7, -0.35, "5")
texte(-0.3, 4, "1")
texte(-0.25, -0.35, "0")
```

1. Bounds for $H_n$.
   a. Let ~k~ be an integer, $k\geqslant1$. Show that:

      $$\dfrac{1}{k+1}\leqslant\displaystyle\int_k^{k+1}\dfrac{1}{x}\,\mathrm{d}x\leqslant\dfrac{1}{k}$$

   b. Deduce that, for every $n\geqslant1$, $\ln(n+1)\leqslant H_n\leqslant1+\ln(n)$.
2. Some consequences.
   a. Determine the limit of $H_n$, then that of $\dfrac{H_n}{\ln(n)}$.
   b. Give a lower bound and an upper bound for $H_n$ when $n=10^6$, rounded to one decimal place.
   c. From which integer onwards do these inequalities guarantee that $H_n\geqslant20$? Show that $H_n<20$ if $n<\mathrm{e}^{19}$.
3. The same method, with other sums.
   a. Let $R_n=1+\dfrac{1}{\sqrt{2}}+\ldots+\dfrac{1}{\sqrt{n}}$. Show that $2\sqrt{n+1}-2\leqslant R_n\leqslant2\sqrt{n}-1$. What can be said about $R_n$ for $n=10^6$?
   b. Let $U_n=1+\dfrac{1}{2^2}+\ldots+\dfrac{1}{n^2}$. Show that $U_n\leqslant2-\dfrac{1}{n}$. Deduce that the sequence $(U_n)$ converges.
4. A slice of the sum. For every $n\geqslant1$, let $T_n=\dfrac{1}{n+1}+\dfrac{1}{n+2}+\ldots+\dfrac{1}{2n}$. Show that $\ln\left(\dfrac{2n+1}{n+1}\right)\leqslant T_n\leqslant\ln(2)$. Deduce the limit of $T_n$.
5. An alternating sum. For every $n\geqslant1$, we define:

   $$A_n=1-\dfrac{1}{2}+\dfrac{1}{3}-\dfrac{1}{4}+\ldots+\dfrac{1}{2n-1}-\dfrac{1}{2n}$$

   a. Show that $A_n=H_{2n}-H_n$, then that $A_n=T_n$. Deduce the limit of $A_n$.
   b. Complete the following function, which returns $A_n$. Run it for $n=1\,000$ and compare with the limit.

      ```python
      def alternee(n):
          A = 0
          for k in range(1, n + 1):
              A = A + ......... - .........
          return A
      ```
