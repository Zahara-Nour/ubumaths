From 1792 to 1798, Delambre and Méchain measured the meridian between Dunkirk and Barcelona with a chain of triangles: very few lengths measured on the ground, and many angles. The **sine rule** then gives all the other lengths.

Source: J.-B. Delambre and P. Méchain, Base du système métrique décimal, 1806-1810.

In a triangle ~ABC~, let ~a=BC~, ~b=CA~, ~c=AB~, let ~S~ be the area, and let $\alpha$, $\beta$, $\gamma$ be the angles at the vertices ~A~, ~B~, ~C~. **Reminder**: $S=\dfrac{1}{2}ab\sin\gamma$.

1. By writing the area in three ways, prove the sine rule:

   $$\dfrac{a}{\sin\alpha}=\dfrac{b}{\sin\beta}=\dfrac{c}{\sin\gamma}$$

2. We have measured ~AB=10~ km and the angles marked in the figure. Calculate the distance ~AD~, to 2 decimal places.

   ```figure
   fenetre: -1.5 ; 21 ; -2 ; 12
   taille: grande
   description: Two triangles ABC and BCD, on opposite sides of their common side BC. AB is 10 km. In triangle ABC, the angle at A is 58° and the angle at B is 71°. In triangle BCD, the angle at B is 64° and the angle at C is 67°.
   ---
   A = point(0, 0, etiquette="bas-gauche")
   B = point(10, 0, etiquette="bas")
   C = point(6.447, 10.318, etiquette="haut")
   D = point(19.411, 9.411, etiquette="droite")
   polygone(A, B, C, couleur="bleu", epaisseur=2)
   segment(B, D, couleur="orange", epaisseur=2)
   segment(D, C, couleur="orange", epaisseur=2)
   angle(B, A, C, couleur="bleu")
   angle(C, B, A, couleur="bleu")
   angle(D, B, C, couleur="orange")
   angle(B, C, D, couleur="orange")
   texte(2.7, 1.4, "58°")
   texte(7.7, 1.5, "71°")
   texte(10.6, 2.7, "64°")
   texte(8.7, 8.6, "67°")
   texte(5, -0.5, "10 km", ancre="haut")
   ```

3. How many triangles ~ABC~, of different shapes, satisfy $\alpha=30°$, ~b=8~ and ~a=5~? For each one, give the exact value of ~c~ and the size of the angle $\beta$, to the nearest tenth of a degree.
4. Let ~O~ be the centre of the circumscribed circle of any triangle ~ABC~, and ~R~ its radius. Prove that $\dfrac{b}{\sin\beta}=2R$. You may use a coordinate system with perpendicular axes, equal units and origin ~B~ such that $C(a\,;0)$ and $A(c\cos\beta\,;c\sin\beta)$.
