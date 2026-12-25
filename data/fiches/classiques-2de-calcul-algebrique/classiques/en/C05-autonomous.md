Let ~a~ and ~b~ be two positive real numbers. We study two ways to find their mean:

- the **arithmetic mean**, $A=\dfrac{a+b}{2}$;
- the **geometric mean**, $G=\sqrt{ab}$.

1. The inequality. Compare ~A~ and ~G~ on a few examples. Prove that $G\leqslant A$, and find all the cases of equality. You may expand $(\sqrt{a}-\sqrt{b})^2$.
2. A picture. Suppose that ~a>b~. The point $H$ is on the line segment $[BC]$, with $BH=a$ and $HC=b$. The point $O$ is the midpoint of $[BC]$. The perpendicular to $(BC)$ at $H$ meets the semicircle with diameter $[BC]$ at $M$.

   ```figure
   fenetre: -0.6 ; 5.6 ; -1.1 ; 3
   taille: moyenne
   description: A semicircle with diameter BC and centre O. The point H is on BC, between O and C, with BH = a and HC = b. The perpendicular to BC at H meets the semicircle at M. The segments OM and MH are drawn.
   ---
   B = point(0, 0, etiquette="bas-gauche")
   C = point(5, 0, etiquette="bas-droite")
   O = point(2.5, 0, etiquette="bas")
   H = point(3.4, 0, etiquette="bas")
   M = point(3.4, 2.3324, etiquette="haut-droite")
   segment(B, C, couleur="noir", epaisseur=2)
   arc(O, rayon=2.5, debut=0, fin=180, couleur="noir", epaisseur=2)
   segment(O, M, couleur="bleu", epaisseur=2)
   segment(M, H, couleur="orange", epaisseur=2)
   angle(M, H, C, marque="carre", couleur="orange")
   segment(point(0, -0.6, visible=faux), point(3.4, -0.6, visible=faux), couleur="gris", epaisseur=1)
   segment(point(0, -0.68, visible=faux), point(0, -0.52, visible=faux), couleur="gris", epaisseur=1)
   segment(point(3.4, -0.68, visible=faux), point(3.4, -0.52, visible=faux), couleur="gris", epaisseur=1)
   texte(1.7, -0.85, "a")
   segment(point(3.4, -0.6, visible=faux), point(5, -0.6, visible=faux), couleur="gris", epaisseur=1)
   segment(point(3.4, -0.68, visible=faux), point(3.4, -0.52, visible=faux), couleur="gris", epaisseur=1)
   segment(point(5, -0.68, visible=faux), point(5, -0.52, visible=faux), couleur="gris", epaisseur=1)
   texte(4.2, -0.85, "b")
   ```

   Find ~A~ and ~G~ in the picture, and explain how it shows that ~G<A~.
3. Rectangles.
   a. Among all the rectangles of area ~S~, which one has the smallest perimeter? Write this perimeter in terms of ~S~.
   b. Among all the rectangles of perimeter ~P~, which one has the largest area? Write this area in terms of ~P~.
4. The faulty balance. A balance has two arms of different lengths, ~p~ on the left and ~q~ on the right. It balances when the product "mass × length of the arm" is the same on both sides. An object has mass ~m~, in kilograms. Placed on the left, it balances ~1.6~ kg on the right. Placed on the right, it balances ~2.5~ kg on the left.
   a. Work out ~m~.
   b. A shopkeeper always takes the arithmetic mean of the two readings. What can you tell him?
