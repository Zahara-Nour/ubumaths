Why does a rainbow always appear at the same angle? In 1637, Descartes answered by calculating by hand the paths of many rays of light in a drop of water. One derivative is enough to find his result again.

**The path.** The drop is a sphere; its cross-section is drawn as a circle with centre $O$. A ray of sunlight enters at $A$, is reflected at $B$ and leaves at $C$.

```figure
fenetre: -2.05 ; 1.45 ; -1.65 ; 1.4
taille: grande
description: A circle with centre O. A horizontal ray comes from the left and enters at A. It crosses the circle to B, is reflected to C, then leaves the circle downwards to the left. At A, the angle i is between the incoming ray and the line (OA) extended outwards; the angle r is between [AO] and [AB].
---
O = point(0, 0, etiquette="bas-droite")
A = point(-0.7071, 0.7071, etiquette="haut")
B = point(0.9452, 0.3265, etiquette="droite")
C = point(-0.1199, -0.9928, etiquette="bas-droite")
P = point(-1.95, 0.7071, visible=faux)
Q = point(-1.35, 0.7071, visible=faux)
N = point(-1.0960, 1.0960, visible=faux)
W = point(-0.8674, -1.5791, visible=faux)
V = point(-0.5134, -1.3014, visible=faux)
cercle(O, 1, couleur="bleu", remplissage="bleu", opacite_fond=0.1)
segment(O, N, couleur="noir", trait="tirets")
segment(O, B, couleur="noir", trait="tirets")
segment(O, C, couleur="noir", trait="tirets")
vecteur(P, Q, couleur="orange", epaisseur=2)
segment(Q, A, couleur="orange", epaisseur=2)
segment(A, B, couleur="orange", epaisseur=2)
segment(B, C, couleur="orange", epaisseur=2)
segment(C, V, couleur="orange", epaisseur=2)
vecteur(V, W, couleur="orange", epaisseur=2)
angle(P, A, N, couleur="noir")
angle(O, A, B, couleur="noir")
texte(-1.0951, 0.8678, "i", couleur="noir")
texte(-0.2960, 0.4793, "r", couleur="noir")
```

**The rules of optics**, which we admit.

- At $A$, the light changes direction: this is **refraction**. The angle of incidence $i$ and the angle of refraction $r$ are measured from the line $(OA)$, as in the figure. They satisfy $\sin(i)=n\sin(r)$, where $n$ is the refractive index of water, a number without a unit. We take $n=\dfrac{4}{3}$, except in question 5).
- At $B$, the light is reflected: $[BA]$ and $[BC]$ make the same angle with $[BO]$.
- At $C$, the rule is the same as at $A$, with the angle $r$ in the water and the angle $i$ in the air.

**The units.** A straight angle measures $\pi$ radians, that is $180^\circ$. The tables and the results are in degrees. Derivatives are calculated **in radians**: the derivative of sine is cosine only in this unit.

1. **The deviation.** In the figure, the ray turns three times, always the same way round: its deviations add up.
   a. Why are the triangles $OAB$ and $OBC$ isosceles? Deduce that $[AB]$ and $[BC]$ make the angle $r$ with $[OB]$, then that the angle between $[CB]$ and $[CO]$ is $r$ again.
   b. The deviation is the angle between the old direction, extended, and the new one. Justify that it equals $i-r$ at $A$, $\pi-2r$ at $B$ and $i-r$ at $C$.
   c. Deduce the total deviation $D=\pi+2i-4r$.

   The observer, at $E$, has the Sun behind them. The rays of the Sun are parallel. A ray that had not been deviated would travel away in the direction opposite to the Sun, shown in dashes. The observer sees the drop $G$ away from this direction, at the angle $\phi=\pi-D$. The angle $s$ is the height of the Sun above the horizon: it will be used in question 6).

   ```figure
   fenetre: -2.6 ; 6.2 ; -1.9 ; 4
   taille: grande
   description: The observer E is on a horizontal line, the horizon. Two parallel rays of sunlight come down from the left. One reaches E and is extended, in dashes, below the horizon. The other reaches the drop G, up on the right, and is sent back to E. The angle s is between the horizon and the dashed line; the angle φ is between the dashed line and [EG).
   ---
   E = point(0, 0, etiquette="haut")
   G = point(4.4147, 2.3474, etiquette="droite")
   H1 = point(-2.5, 0, visible=faux)
   H2 = point(6, 0, visible=faux)
   X = point(5.0455, -1.2580, visible=faux)
   P1 = point(-0.0486, 3.4602, visible=faux)
   Q1 = point(2.1831, 2.9038, visible=faux)
   P2 = point(-2.1347, 0.5322, visible=faux)
   Q2 = point(-1.0673, 0.2661, visible=faux)
   K = point(2.2074, 1.1737, visible=faux)
   segment(H1, H2, couleur="noir")
   vecteur(P1, Q1, couleur="orange", epaisseur=2)
   segment(Q1, G, couleur="orange", epaisseur=2)
   vecteur(P2, Q2, couleur="orange", epaisseur=2)
   segment(Q2, E, couleur="orange", epaisseur=2)
   segment(E, X, couleur="noir", trait="tirets")
   vecteur(G, K, couleur="orange", epaisseur=2)
   segment(K, E, couleur="orange", epaisseur=2)
   arc(E, rayon=1.1, debut=-14, fin=28, couleur="bleu", epaisseur=2)
   arc(E, rayon=2.6, debut=-14, fin=0, couleur="vert", epaisseur=2)
   texte(1.4616, 0.3374, "φ", couleur="bleu")
   texte(2.9280, -0.3595, "s", couleur="vert")
   texte(-0.05, 3.76, "Sun", couleur="noir")
   texte(5.6, 0.25, "horizon", couleur="noir")
   texte(3.95, -1.56, "direction opposite to the Sun", couleur="noir")
   ```

2. **Descartes' calculation.** So $\phi=4r-2i$.
   a. With the calculator **in degrees**, calculate $r$ then $\phi$ for $i=30^\circ$ and for $i=60^\circ$. The $\sin^{-1}$ key gives $r$, since $\sin(r)=\dfrac{3}{4}\sin(i)$. Complete the table.

      | $i$ | $r$ | $\phi$ | $i$ | $r$ | $\phi$ |
      | --- | --- | --- | --- | --- | --- |
      | $0$ | $0$ | $0$ | $50$ | $35.1$ | $40.3$ |
      | $10$ | $7.5$ | $9.9$ | $60$ | … | … |
      | $20$ | $14.9$ | $19.5$ | $70$ | $44.8$ | $39.2$ |
      | $30$ | … | … | $80$ | $47.6$ | $30.5$ |
      | $40$ | $28.8$ | $35.3$ | $90$ | $48.6$ | $14.4$ |

   b. What can be conjectured about the greatest value of $\phi$?
3. **Differentiating an angle.** Angles are now in radians. To each $i$ in $\left[0\,;\dfrac{\pi}{2}\right[$ corresponds a unique angle $r(i)$ in $\left[0\,;\dfrac{\pi}{2}\right[$ such that:

   $$\sin(r(i))=\dfrac{3}{4}\sin(i)$$

   We admit that the function $r$ is differentiable. Let $\phi(i)=4r(i)-2i$.
   a. By differentiating both sides of the equality (the left-hand side is a composite function), show that:

      $$r'(i)=\dfrac{3\cos(i)}{4\cos(r(i))}$$

   b. Calculate $\phi'(i)$. Show that $\phi'(i)\geqslant0$ is equivalent to $3\cos(i)\geqslant2\cos(r(i))$.
   c. Express $\cos^2(r(i))$ in terms of $\sin^2(i)$, then of $\cos^2(i)$. By squaring, show that $\phi'(i)\geqslant0$ is equivalent to $\cos^2(i)\geqslant\dfrac{7}{27}$.
4. **The angle of the rainbow.**
   a. Deduce that $\phi$ has a maximum, reached at a unique angle $i_0$. Calculate, in degrees, $i_0$, then $r(i_0)$ and $\phi(i_0)$, to one decimal place.
   b. Calculate $\phi$ for $i=55^\circ$ and $i=65^\circ$. By how much does $\phi$ vary when $i$ goes from $55^\circ$ to $65^\circ$? Compare with its variation when $i$ goes from $10^\circ$ to $20^\circ$. Explain why the drop looks very bright at the angle $\phi(i_0)$.
5. **The colours.** The index $n$ depends slightly on the colour. We admit that, for $1<n<2$, the maximum of $\phi$ is still reached at the angle $i_0$ where $\phi'(i_0)=0$.
   a. Starting from $\sin(r(i))=\dfrac{1}{n}\sin(i)$, show that $2\cos(i_0)=n\cos(r(i_0))$. By squaring, deduce that:

      $$\cos^2(i_0)=\dfrac{n^2-1}{3}$$

   b. Calculate the greatest angle $\phi$, to one tenth of a degree, for red ($n=1.331$) and for violet ($n=1.343$). Which colour is on the outside of the rainbow? How wide is the rainbow?
6. **In the sky.** We take $n=\dfrac{4}{3}$ again and go back to degrees.
   a. The bright drops are all seen at about $42^\circ$ from the direction opposite to the Sun. What shape do they form? (Think of a cone whose vertex is the eye.) Using the second figure, find the height of the top of the rainbow above the horizon. For which values of $s$ can a rainbow be seen from the ground?
   b. **The second rainbow.** Some rays are reflected twice in the drop before leaving it. Justify that the total deviation is then $2\pi+2i-6r$. We admit that these rays are seen at the angle $\psi(i)=\pi+2i-6r(i)$, measured in the same way as $\phi$. Using the method of question 3), show that $\psi$ is minimal when $\cos^2(i)=\dfrac{7}{72}$. Calculate this minimum in degrees, to one decimal place.
   c. Between the two rainbows, the sky is clearly darker. Explain why.
