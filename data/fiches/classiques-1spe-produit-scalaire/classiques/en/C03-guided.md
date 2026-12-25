A triangle cut out of cardboard balances on the tip of a pencil if the tip is placed at its **centroid**. In a triangle ~ABC~, we look for a point ~G~ such that:

$$\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$$

```figure
fenetre: -1.2 ; 8.8 ; -1 ; 6.4
taille: moyenne
description: A triangle ABC and its three medians. A' is the midpoint of the side BC.
---
A = point(2, 5.4, etiquette="haut")
B = point(0, 0, etiquette="bas-gauche")
C = point(7.6, 1, etiquette="droite")
polygone(A, B, C, couleur="bleu", epaisseur=2)
I = point(3.8, 0.5, etiquette="aucune")
J = point(4.8, 3.2, etiquette="aucune")
K = point(1, 2.7, etiquette="aucune")
segment(A, I, couleur="orange", epaisseur=2)
segment(B, J, couleur="orange", epaisseur=2)
segment(C, K, couleur="orange", epaisseur=2)
texte(3.9, -0.1, "A'")
marque_segment(B, I)
marque_segment(I, C)
marque_segment(C, J, traits=2)
marque_segment(J, A, traits=2)
marque_segment(A, K, traits=3)
marque_segment(K, B, traits=3)
```

1. The point ~G~.
   a. Use the triangle law of vector addition to show that this equality is equivalent to $\overrightarrow{AG}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)$.
   b. Deduce that there is one and only one such point ~G~.
2. The medians. Let $A'$ be the midpoint of $[BC]$.
   a. Show that $\overrightarrow{AB}+\overrightarrow{AC}=2\overrightarrow{AA'}$.
   b. Deduce that $\overrightarrow{AG}=\dfrac{2}{3}\overrightarrow{AA'}$. Where is the point ~G~?
   c. Show that the three medians of the triangle meet at ~G~.
3. The sum of the squares of the distances. Let ~M~ be any point of the plane.
   a. By writing $\overrightarrow{MA}=\overrightarrow{MG}+\overrightarrow{GA}$, show that $MA^2=MG^2+2\,\overrightarrow{MG}\cdot\overrightarrow{GA}+GA^2$.
   b. Write ~MB^2~ and ~MC^2~ in the same way. Deduce that:

      $$\begin{align*} &MA^2+MB^2+MC^2 \\ &= 3MG^2+GA^2+GB^2+GC^2 \end{align*}$$

   c. For which point ~M~ is the sum ~MA^2+MB^2+MC^2~ as small as possible?
4. The minimum in terms of the sides.
   a. By writing $\overrightarrow{AB}=\overrightarrow{GB}-\overrightarrow{GA}$, show that $AB^2=GA^2+GB^2-2\,\overrightarrow{GA}\cdot\overrightarrow{GB}$. Write ~BC^2~ and ~CA^2~ in the same way.
   b. Let $s=\overrightarrow{GA}\cdot\overrightarrow{GB}+\overrightarrow{GB}\cdot\overrightarrow{GC}+\overrightarrow{GC}\cdot\overrightarrow{GA}$. By expanding $\|\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}\|^2$, show that ~2s=-(GA^2+GB^2+GC^2)~.
   c. Deduce that:

      $$GA^2+GB^2+GC^2=\dfrac{1}{3}(AB^2+BC^2+CA^2)$$

5. Three villages are at $A(0\,;0)$, $B(6\,;0)$ and $C(0\,;9)$ in a coordinate system with perpendicular axes, where both units are ~1~ km. We want to set up a relay station ~M~ so that ~MA^2+MB^2+MC^2~ is as small as possible.
   a. Where should the relay station be placed? What is the sum then?
   b. Find the set of points ~M~ such that ~MA^2+MB^2+MC^2=90~.
   c. Same question with ~90~ replaced by ~78~, then by ~60~.
