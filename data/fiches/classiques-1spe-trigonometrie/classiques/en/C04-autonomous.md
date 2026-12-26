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

1. Using the lengths in this figure, prove that $\cos\dfrac{\pi}{12}=\dfrac{\sqrt{6}+\sqrt{2}}{4}$ and find $\sin\dfrac{\pi}{12}$. You may expand $(\sqrt{6}+\sqrt{2})^2$.
2. Deduce the exact values of $\cos\dfrac{5\pi}{12}$, $\cos\dfrac{11\pi}{12}$ and $\sin\dfrac{13\pi}{12}$.
3. Let ~x~ be a real number in $\left]0\,;\dfrac{\pi}{2}\right[$. By replacing the angle $\dfrac{\pi}{6}$ with ~x~, with ~AC=AD=1~, express $\cos^2\dfrac{x}{2}$ in terms of $\cos x$. Deduce the exact values of $\cos\dfrac{\pi}{8}$ and $\sin\dfrac{\pi}{8}$.
4. A regular polygon with twelve sides is inscribed in a circle of radius ~1~. Calculate the exact values of its side and of its area. What can be deduced about the number $\pi$?
