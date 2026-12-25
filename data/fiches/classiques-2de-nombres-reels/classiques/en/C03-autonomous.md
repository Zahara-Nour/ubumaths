When we cut a sheet of an A paper size into two halves, by dividing its length by two, each half has the **same shape** as the whole sheet: the quotient of the length by the width is the same. Half of an A0 sheet is an A1 sheet, half of an A1 sheet is an A2 sheet, and so on. An A0 sheet has an area of ~1~ m².

```figure
fenetre: -0.8 ; 4.8 ; -0.8 ; 3.4
taille: moyenne
description: A rectangular sheet with length L and width ℓ, cut into two halves by a dashed line.
---
P = point(0, 0, visible=faux)
Q = point(4.243, 0, visible=faux)
R = point(4.243, 3, visible=faux)
S = point(0, 3, visible=faux)
polygone(P, Q, R, S, couleur="bleu", epaisseur=2)
segment(point(2.121, 0, visible=faux), point(2.121, 3, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
texte(2.121, -0.4, "L")
texte(-0.4, 1.5, "ℓ")
```

Let ~L~ be the length and $\ell$ the width of a sheet. We accept without proof that $\dfrac{L}{2}<\ell$.

1. Determine the exact value of the quotient $\dfrac{L}{\ell}$.
2. Find the dimensions of an A4 sheet, to the nearest millimetre.
3. In everyday life.
   a. A photocopier displays, as a percentage, the number by which it multiplies lengths. Which percentage must we choose to go from an A4 sheet to an A3 sheet? From an A4 sheet to an A5 sheet? Round to the nearest whole number.
   b. A type of paper weighs ~80~ grams per square metre. What is the mass of an A4 sheet?
4. Posters of the B paper sizes have the same shape as A sheets, and we also go from B0 to B1, from B1 to B2, etc. by cutting in half. A B0 poster has a width of ~1~ m. Calculate its length, then the dimensions of a B4 sheet.
