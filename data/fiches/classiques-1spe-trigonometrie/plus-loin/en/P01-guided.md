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

1. Observe. Calculate $\dfrac{\sin x}{x}$ to the nearest ~10^{-6}~ for ~x=0.5~, ~x=0.1~ and ~x=0.01~. Which number does this quotient seem to approach when ~x~ approaches ~0~?
2. Compare areas.
   a. Explain why the area of the triangle $OIM$ is $\dfrac{\sin x}{2}$.
   b. The whole disc corresponds to an angle of $2\pi$, and the area of a sector is proportional to its angle. Deduce that the area of the sector $OIM$ is $\dfrac{x}{2}$.
   c. Using the intercept theorem, prove that $IT=\dfrac{\sin x}{\cos x}$. Deduce the area of the triangle $OIT$.
   d. Put these three areas in order, then prove that:

      $$\cos x<\dfrac{\sin x}{x}<1$$

3. Measure the error.
   a. Calculate $IM^2$ and check that $IM^2=2-2\cos x$. The segment $[IM]$ is shorter than the arc of the circle joining $I$ to $M$: deduce that $\cos x\geqslant1-\dfrac{x^2}{2}$.
   b. Prove that $1-\dfrac{x^2}{2}<\dfrac{\sin x}{x}<1$, then that $0<x-\sin x<\dfrac{x^3}{2}$. What can you conclude for ~x=0.1~?
   c. We assume that a number lying between two numbers that approach the same value also approaches this value. Which number does $\dfrac{\sin x}{x}$ approach when ~x~, positive, approaches ~0~? Compare the quotients obtained for ~x~ and for ~-x~, and conclude for negative ~x~.
4. The derivative at ~0~.
   a. Prove that the sine function is differentiable at ~0~ and that its derivative at ~0~ is ~1~. Give the equation of the tangent to its curve at the point with ~x~-coordinate ~0~.
   b. Deduce from question 3) a) that, for every ~h~ in $\left]0\,;\dfrac{\pi}{2}\right[$:

      $$-\dfrac{h}{2}\leqslant\dfrac{\cos h-1}{h}\leqslant0$$

      What happens to this quotient when ~h~ is replaced with ~-h~? Which number does it approach when ~h~ approaches ~0~?
5. The derivative everywhere. **A new tool**, assumed here: for all real numbers ~a~ and ~h~,

   $$\sin(a+h)=\sin a\cos h+\cos a\sin h$$

   a. Check this formula for $a=\dfrac{\pi}{6}$ and $h=\dfrac{\pi}{3}$.
   b. Let ~a~ be a real number and $h\neq0$. Prove that:

      $$\begin{align*} &\dfrac{\sin(a+h)-\sin a}{h} \\ &=\sin a\times\dfrac{\cos h-1}{h}+\cos a\times\dfrac{\sin h}{h} \end{align*}$$

   c. Deduce that the sine function is differentiable on $\mathbb{R}$ and that its derivative is the cosine function. Find an equation of the tangent to the curve of the sine function at the point with ~x~-coordinate $\dfrac{\pi}{3}$.
6. Applications.
   a. Convert ~1~ degree into radians. Using question 3) b), and without the sine key, give an approximate value of $\sin1^\circ$ to within ~10^{-5}~.
   b. An object of length $\ell$, seen face on from a large distance $D$, is almost the same as an arc of a circle of radius $D$: it is therefore seen at an angle of about $\dfrac{\ell}{D}$ radians. Calculate this angle in radians, then in degrees, for an object ~1~ m long seen from ~60~ m, then for the Moon (diameter ~3474~ km, distance ~384400~ km).
   c. Let $s(x)$ be the sine of the angle of ~x~ **degrees**. Explain why $s(x)=\sin\left(\dfrac{\pi x}{180}\right)$. Which number does $\dfrac{s(x)}{x}$ approach when ~x~ approaches ~0~? Why are radians preferred for differentiating?
