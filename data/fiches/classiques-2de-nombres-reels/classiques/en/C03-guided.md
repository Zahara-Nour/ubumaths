When we cut an A4 sheet into two halves, by dividing its length by two, we obtain two A5 sheets. They have the **same shape** as the A4 sheet: the quotient of the length by the width is the same. All the A paper sizes have this property: half of an A0 sheet is an A1 sheet, half of an A1 sheet is an A2 sheet, and so on.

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

Let ~L~ be the length and $\ell$ the width of a sheet of an A paper size.

1. The quotient. We accept without proof that $\dfrac{L}{2}<\ell$.
   a. Give the length and the width of half of the sheet. Deduce that $\left(\dfrac{L}{\ell}\right)^2=2$, then the value of $\dfrac{L}{\ell}$.
   b. Remember that $\sqrt{2}$ is not the quotient of two integers. Can a sheet whose dimensions in millimetres are whole numbers have exactly this shape?
2. From A0 to A4. An A0 sheet has an area of ~1~ m².
   a. Show that the area of an A4 sheet is ~625~ cm².
   b. Calculate the width, then the length of an A4 sheet, in centimetres. Round to one decimal place.
3. The standard sets the dimensions of an A4 sheet: ~210~ mm by ~297~ mm. Write $\dfrac{297}{210}$ as a fraction in its lowest terms. Check that the difference between this fraction and $\sqrt{2}$ is less than ~10^{-4}~.
4. Ordinary paper weighs ~80~ grams per square metre. What is the mass of an A4 sheet? A letter must not weigh more than ~20~ g and the envelope weighs ~5~ g. What is the greatest number of A4 sheets we can put in it?
5. A photocopier displays, as a percentage, the number by which it multiplies lengths.
   a. Which percentage must we choose to go from an A4 sheet to an A3 sheet? Round to the nearest whole number. By how much is the area multiplied?
   b. Same questions to go from an A4 sheet to an A5 sheet.
6. Two checks.
   a. We fold an A4 sheet so as to bring an edge of length $\ell$ onto an edge of length ~L~. The crease is the diagonal of a square. Calculate the length of the crease in terms of $\ell$. What do we notice?
   b. The American "Letter" paper size measures ~8.5~ inches by ~11~ inches. Compare the shape of this sheet with that of its half.
