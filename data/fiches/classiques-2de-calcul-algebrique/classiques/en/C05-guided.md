Let ~a~ and ~b~ be two positive real numbers. There are several ways to find their mean. We study the two best-known ones:

- the **arithmetic mean**, $A=\dfrac{a+b}{2}$;
- the **geometric mean**, $G=\sqrt{ab}$.

We are going to compare them, first by calculation, then in a picture.

1. First tries.
   a. Work out ~A~ and ~G~ for ~a=2~ and ~b=8~, then for ~a=4~ and ~b=9~, then for ~a=5~ and ~b=5~. What conjecture can be made?
   b. A rectangle has sides ~a~ and ~b~. Show that it has the same perimeter as a square of side ~A~, and the same area as a square of side ~G~.
2. The inequality.
   a. Expand $(\sqrt{a}-\sqrt{b})^2$.
   b. Deduce that $A-G=\dfrac{(\sqrt{a}-\sqrt{b})^2}{2}$.
   c. Show that $G\leqslant A$. In which case do we have ~A=G~?
3. Rectangles.
   a. A rectangle has area ~36~ cm². Show that its perimeter is at least ~24~ cm. For which rectangle is it exactly ~24~ cm?
   b. A rectangle has perimeter ~40~ cm. What is the largest possible area? For which rectangle?
4. A picture. Suppose that ~a>b~. The point $H$ is on the line segment $[BC]$, with $BH=a$ and $HC=b$. The point $O$ is the midpoint of $[BC]$. The perpendicular to $(BC)$ at $H$ meets the semicircle with diameter $[BC]$ at $M$.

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

   a. Show that $OM=A$ and that $OH=\dfrac{a-b}{2}$.
   b. Show that $MH^2=ab$. Deduce $MH$.
   c. In the triangle $OHM$, which side is the longest? Use this to find the result of question 2) c) again. What happens to the picture if ~a=b~?
5. A number and its reciprocal. Let ~x~ be a positive real number.
   a. Show that $x+\dfrac{1}{x}-2=\dfrac{(x-1)^2}{x}$.
   b. Deduce that $x+\dfrac{1}{x}\geqslant2$. When does equality hold?
   c. Find this inequality again with the two means, by taking ~a=x~ and $b=\dfrac{1}{x}$. Is it still true for ~x=-1~?
6. The faulty balance. A balance has a left arm of length ~p~ and a right arm of length ~q~, with $p\neq q$. It balances when the product "mass × length of the arm" is the same on both sides. An object has mass ~m~, in kilograms. Placed on the left, it balances ~1.6~ kg on the right. Placed on the right, it balances ~2.5~ kg on the left.
   a. Write the two equalities which describe these two situations.
   b. By multiplying these equalities side by side, work out ~m~.
   c. A shopkeeper takes the arithmetic mean of the two readings. Is this the correct mass? Is the error always in the same direction?
