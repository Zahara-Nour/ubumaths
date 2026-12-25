Soit ~a~ et ~b~ deux réels strictement positifs. On étudie deux façons de faire leur moyenne :

- la **moyenne arithmétique**, $A=\dfrac{a+b}{2}$ ;
- la **moyenne géométrique**, $G=\sqrt{ab}$.

1. L'inégalité. Comparer ~A~ et ~G~ sur quelques exemples. Démontrer que $G\leqslant A$, et trouver tous les cas d'égalité. On pourra développer $(\sqrt{a}-\sqrt{b})^2$.
2. Une figure. On suppose ~a>b~. Le point $H$ est sur le segment $[BC]$, avec $BH=a$ et $HC=b$. Le point $O$ est le milieu de $[BC]$. La perpendiculaire à $(BC)$ en $H$ coupe le demi-cercle de diamètre $[BC]$ en $M$.

   ```figure
   fenetre: -0.6 ; 5.6 ; -1.1 ; 3
   taille: moyenne
   description: Un demi-cercle de diamètre BC et de centre O. Le point H est sur BC, entre O et C, avec BH = a et HC = b. La perpendiculaire à BC en H coupe le demi-cercle en M. Les segments OM et MH sont tracés.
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

   Retrouver ~A~ et ~G~ sur la figure, et expliquer comment elle montre que ~G<A~.
3. Des rectangles.
   a. Parmi tous les rectangles d'aire ~S~, lequel a le plus petit périmètre ? Exprimer ce périmètre en fonction de ~S~.
   b. Parmi tous les rectangles de périmètre ~P~, lequel a la plus grande aire ? Exprimer cette aire en fonction de ~P~.
4. La balance faussée. Une balance a deux bras de longueurs différentes, ~p~ à gauche et ~q~ à droite. Elle est en équilibre quand le produit « masse × longueur du bras » est le même des deux côtés. Un objet a pour masse ~m~, en kilogrammes. Posé à gauche, il est en équilibre avec ~1.6~ kg à droite. Posé à droite, il est en équilibre avec ~2.5~ kg à gauche.
   a. Calculer ~m~.
   b. Un marchand prend toujours la moyenne arithmétique des deux pesées. Que peut-on lui dire ?
