Soit ~a~ et ~b~ deux réels strictement positifs. Il y a plusieurs façons de faire leur moyenne. On étudie les deux plus connues :

- la **moyenne arithmétique**, $A=\dfrac{a+b}{2}$ ;
- la **moyenne géométrique**, $G=\sqrt{ab}$.

On va les comparer, d'abord par le calcul, puis sur une figure.

1. Premiers essais.
   a. Calculer ~A~ et ~G~ pour ~a=2~ et ~b=8~, puis pour ~a=4~ et ~b=9~, puis pour ~a=5~ et ~b=5~. Que peut-on conjecturer ?
   b. Un rectangle a pour côtés ~a~ et ~b~. Montrer qu'il a le même périmètre qu'un carré de côté ~A~, et la même aire qu'un carré de côté ~G~.
2. L'inégalité.
   a. Développer $(\sqrt{a}-\sqrt{b})^2$.
   b. En déduire que $A-G=\dfrac{(\sqrt{a}-\sqrt{b})^2}{2}$.
   c. Montrer que $G\leqslant A$. Dans quel cas a-t-on ~A=G~ ?
3. Des rectangles.
   a. Un rectangle a pour aire ~36~ cm². Montrer que son périmètre est d'au moins ~24~ cm. Pour quel rectangle vaut-il exactement ~24~ cm ?
   b. Un rectangle a pour périmètre ~40~ cm. Quelle est la plus grande aire possible ? Pour quel rectangle ?
4. Une figure. On suppose ~a>b~. Le point $H$ est sur le segment $[BC]$, avec $BH=a$ et $HC=b$. Le point $O$ est le milieu de $[BC]$. La perpendiculaire à $(BC)$ en $H$ coupe le demi-cercle de diamètre $[BC]$ en $M$.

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

   a. Montrer que $OM=A$ et que $OH=\dfrac{a-b}{2}$.
   b. Montrer que $MH^2=ab$. En déduire $MH$.
   c. Dans le triangle $OHM$, quel est le plus grand côté ? Retrouver ainsi le résultat de la question 2) c). Que devient la figure si ~a=b~ ?
5. Un nombre et son inverse. Soit ~x~ un réel strictement positif.
   a. Montrer que $x+\dfrac{1}{x}-2=\dfrac{(x-1)^2}{x}$.
   b. En déduire que $x+\dfrac{1}{x}\geqslant2$. Quand a-t-on égalité ?
   c. Retrouver cette inégalité avec les deux moyennes, en prenant ~a=x~ et $b=\dfrac{1}{x}$. Est-elle encore vraie pour ~x=-1~ ?
6. La balance faussée. Une balance a un bras gauche de longueur ~p~ et un bras droit de longueur ~q~, avec $p\neq q$. Elle est en équilibre quand le produit « masse × longueur du bras » est le même des deux côtés. Un objet a pour masse ~m~, en kilogrammes. Posé à gauche, il est en équilibre avec ~1.6~ kg à droite. Posé à droite, il est en équilibre avec ~2.5~ kg à gauche.
   a. Écrire les deux égalités qui traduisent ces équilibres.
   b. En multipliant ces égalités membre à membre, calculer ~m~.
   c. Un marchand prend la moyenne arithmétique des deux pesées. Trouve-t-il la bonne masse ? Se trompe-t-il toujours dans le même sens ?
