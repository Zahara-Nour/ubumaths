We know the exact values of the cosine and sine of $\dfrac{\pi}{6}$, that is $30^\circ$. One figure is enough to find those of half this angle. The triangle ~ABC~ is right-angled at ~B~, with $\widehat{BAC}=\dfrac{\pi}{6}$ and ~BC=1~. The point ~D~ is on the line ~(AB)~, on the other side of ~A~ from ~B~, and ~AD=AC~.

```figure
fenetre: -2.35 ; 2.1 ; -0.45 ; 1.4
taille: grande
description: A triangle ABC right-angled at B. The point D is on the line (AB), on the other side of A from B, and AD = AC. The segment [DC] completes the triangle ACD.
---
A = point(0, 0, etiquette="bas")
B = point(1.732, 0, etiquette="bas")
C = point(1.732, 1, etiquette="haut")
D = point(-2, 0, etiquette="bas")
polygone(A, B, C, couleur="bleu", remplissage="bleu", opacite_fond=0.2, epaisseur=2)
polygone(D, A, C, couleur="orange", remplissage="orange", opacite_fond=0.2, epaisseur=2)
angle(A, B, C, marque="carre", couleur="bleu", arcRadiusPx=12)
marque_segment(A, C, traits=2)
marque_segment(A, D, traits=2)
```

1. The triangles in the figure.
   a. Calculate ~AC~ and ~AB~.
   b. Calculate the angle $\widehat{CAD}$. Deduce that $\widehat{ADC}=\dfrac{\pi}{12}$, that is $15^\circ$.
2. The angle $\dfrac{\pi}{12}$.
   a. Calculate ~DB~, then show that $DC^2=8+4\sqrt{3}$.
   b. Expand $(\sqrt{6}+\sqrt{2})^2$. Deduce a simpler way of writing ~DC~.
   c. Show that $\cos\dfrac{\pi}{12}=\dfrac{\sqrt{6}+\sqrt{2}}{4}$ and $\sin\dfrac{\pi}{12}=\dfrac{\sqrt{6}-\sqrt{2}}{4}$.
   d. Calculate the tangent of the angle of $15^\circ$: write it without a square root in the denominator.
3. Using the unit circle, find the exact values of $\cos\dfrac{5\pi}{12}$, $\cos\dfrac{11\pi}{12}$ and $\sin\dfrac{13\pi}{12}$.
4. The general case. Let ~x~ be a real number in $\left]0\,;\dfrac{\pi}{2}\right[$. In the same figure, suppose now that $\widehat{BAC}=x$ and ~AC=AD=1~.
   a. Show that $\widehat{ADC}=\dfrac{x}{2}$, then that $DC^2=2+2\cos x$.
   b. Deduce that $\cos^2\dfrac{x}{2}=\dfrac{1+\cos x}{2}$.
   c. Calculate the exact values of $\cos\dfrac{\pi}{8}$ and $\sin\dfrac{\pi}{8}$.
5. A regular polygon with twelve sides is inscribed in a circle with centre ~O~ and radius ~1~. Let ~M~ and ~N~ be two consecutive vertices.
   a. Calculate the exact value of the side ~MN~.
   b. Calculate the height from ~M~ in the triangle ~OMN~, then the area of the polygon. Deduce that $\pi>3$.
