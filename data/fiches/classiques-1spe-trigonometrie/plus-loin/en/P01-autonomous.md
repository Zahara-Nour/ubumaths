A calculator set to radians displays $\sin0.1\approx0.0998$: this is almost ~0.1~. Why is $\sin x$ so close to ~x~ when ~x~ is small? The answer leads to the derivative of the sine function, studied in the final year. Angles are in radians unless stated otherwise.

Let ~x~ be a number in $\left]0\,;\dfrac{\pi}{2}\right[$. Let $M$ be the point of the unit circle with centre $O$ corresponding to ~x~, and let $I(1\,;0)$, $H(\cos x\,;0)$ and $T$ be the point of the ray $[OM)$ with ~x~-coordinate ~1~.

```figure
fenetre: -0.25 ; 1.3 ; -0.18 ; 1.12
taille: moyenne
description: A quarter of the unit circle with centre O. The point M is on the circle, H is on [OI] vertically below M. The point T is on the ray [OM), vertically above I. The triangle OIM, the sector OIM and the triangle OIT are nested.
---
O = point(0, 0, etiquette="bas-gauche")
I = point(1, 0, etiquette="bas-droite")
M = point(0.7648, 0.6442, etiquette="aucune")
T = point(1, 0.8423, etiquette="droite")
H = point(0.7648, 0, etiquette="bas")
J = point(0, 1, visible=faux)
X = point(1.25, 0, visible=faux)
Y = point(0, 1.1, visible=faux)
polygone(O, I, T, couleur="vert", remplissage="vert", opacite_fond=0.15)
c = arc(I, O, M, couleur="bleu", epaisseur=2)
zone(O, I, c, M, remplissage="bleu", opacite_fond=0.25)
polygone(O, I, M, couleur="orange", remplissage="orange", opacite_fond=0.35)
arc(M, O, J, couleur="noir")
segment(O, X, couleur="noir")
segment(O, Y, couleur="noir")
segment(M, H, couleur="noir", trait="tirets")
arc(O, rayon=0.17, debut=0, fin=40.107, couleur="noir")
texte(0.23, 0.08, "x")
texte(0.77, 0.75, "M")
```

**Three tools.** The area of a sector of a disc is proportional to its angle. *Example.* In a disc of radius ~1~, whose area is $\pi$, a sector of angle $\dfrac{\pi}{2}$ is a quarter of the disc: its area is $\dfrac{\pi}{4}$.

We assume that a number lying between two numbers that approach the same value also approaches this value. *Example.* If $1-h\leqslant q\leqslant1+h$ and if ~h~ approaches ~0~, then ~q~ approaches ~1~.

Finally, we assume that, for all real numbers ~a~ and ~h~:

$$\sin(a+h)=\sin a\cos h+\cos a\sin h$$

*Example.* For $a=\dfrac{\pi}{6}$ and $h=\dfrac{\pi}{3}$, we have $a+h=\dfrac{\pi}{2}$. The left-hand side equals ~1~, and so does the right-hand side: $\dfrac{1}{2}\times\dfrac{1}{2}+\dfrac{\sqrt{3}}{2}\times\dfrac{\sqrt{3}}{2}=1$.

1. By comparing the areas of the triangle $OIM$, the sector $OIM$ and the triangle $OIT$, prove that $\sin x<x<\dfrac{\sin x}{\cos x}$. Deduce that $\cos x<\dfrac{\sin x}{x}<1$.
2. Express $IM^2$ in terms of $\cos x$. By comparing the segment $[IM]$ and the arc of the circle joining $I$ to $M$, prove that $\cos x\geqslant1-\dfrac{x^2}{2}$, then that $0<x-\sin x<\dfrac{x^3}{2}$. How large can the error be when $\sin0.1$ is replaced with ~0.1~?
3. Reminder: a function ~f~ is differentiable at ~a~ if its rate of change $\dfrac{f(a+h)-f(a)}{h}$ approaches a number when ~h~, positive or negative, approaches ~0~.
   a. Prove that the sine function is differentiable at ~0~, and give the equation of the tangent to its curve at the point with ~x~-coordinate ~0~.
   b. Prove that $\dfrac{\cos h-1}{h}$ approaches ~0~ when ~h~ approaches ~0~. Deduce that the derivative of the sine function is the cosine function, then find an equation of the tangent to the curve at the point with ~x~-coordinate $\dfrac{\pi}{3}$.
4. Two applications.
   a. An object of length $\ell$, seen face on from a large distance $D$, is almost the same as an arc of a circle of radius $D$. At what angle, in degrees, do we see the Moon (diameter ~3474~ km, distance ~384400~ km)?
   b. Let $s(x)$ be the sine of the angle of ~x~ **degrees**. Which number does $\dfrac{s(x)}{x}$ approach when ~x~ approaches ~0~? Why are radians preferred for differentiating?
