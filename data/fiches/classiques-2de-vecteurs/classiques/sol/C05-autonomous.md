L'idée est de séparer les deux coordonnées : l'ordonnée de $\vec{w}$ donne la durée, et son abscisse donne la dérive.

1. On a $\vec{w}(0+0.6\,;1+0)$, soit $\vec{w}(0.6\,;1)$.

   ```figure
   fenetre: -5 ; 11 ; -2 ; 12
   taille: petite
   description: Depuis O, sur la rive, le vecteur v, en bleu, perpendiculaire à la rive. Au bout de v, le vecteur c du courant, en gris, parallèle à la rive. La somme w, en orange, joint O à l'extrémité de c.
   ---
   segment(point(-5, 0, visible=faux), point(11, 0, visible=faux), couleur="noir", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(0, 10, visible=faux), couleur="bleu", epaisseur=2)
   vecteur(point(0, 10, visible=faux), point(6, 10, visible=faux), couleur="gris", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(6, 10, visible=faux), couleur="orange", epaisseur=2)
   O = point(0, 0, couleur="noir", etiquette="bas")
   texte(-1, 5, "v⃗", couleur="bleu")
   texte(3, 10.9, "c⃗", couleur="noir")
   texte(4.9, 5, "w⃗", couleur="orange")
   ```

   L'ordonnée augmente de ~1~ m chaque seconde : **la traversée dure ~40~ s**. Pendant ce temps, l'abscisse augmente de ~40*0.6=24~ m. **On arrive au point $(24\,;40)$**, à ~24~ m en aval du point situé en face.

2. Il faut rester sur l'axe des ordonnées, donc l'abscisse de $\vec{w}$ doit être nulle : ~a+0.6=0~, soit ~a=-0.6~. Puis ~b^2=1-0.6^2=0.64~ et ~b>0~, donc ~b=0.8~. **Le cap est $\vec{v}(-0.6\,;0.8)$.**

   ```figure
   fenetre: -11 ; 5 ; -2 ; 10
   taille: petite
   description: Depuis O, sur la rive, le vecteur v, en bleu, penché vers la gauche, contre le courant. Au bout de v, le vecteur c du courant, en gris, vers la droite. La somme w, en orange, est perpendiculaire à la rive.
   ---
   segment(point(-11, 0, visible=faux), point(5, 0, visible=faux), couleur="noir", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(-6, 8, visible=faux), couleur="bleu", epaisseur=2)
   vecteur(point(-6, 8, visible=faux), point(0, 8, visible=faux), couleur="gris", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(0, 8, visible=faux), couleur="orange", epaisseur=2)
   O = point(0, 0, couleur="noir", etiquette="bas")
   texte(-4.2, 3.7, "v⃗", couleur="bleu")
   texte(-3, 8.9, "c⃗", couleur="noir")
   texte(1, 4, "w⃗", couleur="orange")
   ```

   Le sinus de l'angle entre le cap et la perpendiculaire à la rive est ~0.6~. On nage donc à environ $37^\circ$ de cette perpendiculaire, vers l'amont.

   On a $\vec{w}(0\,;0.8)$, donc la durée est $\dfrac{40}{0.8}=50$. **La traversée dure ~50~ s.**

3. L'ordonnée de $\vec{w}$ est ~b~, donc la durée est $\dfrac{40}{b}$ secondes. Or ~b^2=1-a^2~, donc ~b^2<=1~. Comme ~b>0~, on a ~b<=1~ et $\dfrac{40}{b}\geqslant40$, avec égalité pour ~b=1~ et ~a=0~. **La traversée la plus rapide s'obtient en nageant droit vers l'autre rive.** Elle dure ~40~ s, alors que le chemin le plus court, juste en face, demande ~50~ s.

4.
   a. Il faudrait ~a+1.25=0~, donc ~a=-1.25~ et ~a^2=1.5625~. Or ~a^2=1-b^2~, donc ~a^2<=1~. **Non, c'est impossible : le courant est plus rapide que la nage.**

   b. En une seconde, l'abscisse augmente de ~a+1.25~. La traversée dure $\dfrac{40}{b}$ secondes, donc **$d=\dfrac{40(a+1.25)}{b}$**. On remplace ~a~ et ~b~ :

      - $(0\,;1)$ : $d=\dfrac{40\times1.25}{1}=50$ m ;
      - $(-0.6\,;0.8)$ : $d=\dfrac{40\times0.65}{0.8}=32.5$ m ;
      - $(-0.8\,;0.6)$ : $d=\dfrac{40\times0.45}{0.6}=30$ m ;
      - $(-0.96\,;0.28)$ : $d=\dfrac{40\times0.29}{0.28}\approx41.4$ m.

      **Le cap $(-0.8\,;0.6)$ donne la plus petite de ces quatre dérives.** Si l'on nage trop vers l'amont, la traversée dure plus longtemps et la dérive augmente.

   c. Comme ~a^2+b^2=1~, la somme des deux carrés vaut ~1.25^2~. Le carré ~(0.75a+b)^2~ est positif ou nul, donc ~(0.75b-a)^2<=1.25^2~. Si ~0.75b-a~ était plus grand que ~1.25~, son carré serait plus grand que ~1.25^2~. **Donc ~0.75b-a<=1.25~.**

      On en déduit ~0.75b<=a+1.25~. On multiplie par ~40~, puis on divise par ~b~, qui est positif :

      $$\begin{align*} \dfrac{40\times0.75b}{b} &\leqslant \dfrac{40(a+1.25)}{b} \\ 30 &\leqslant d \end{align*}$$

      Le cap $(-0.8\,;0.6)$ donne exactement ~30~ m. **La plus petite dérive possible est ~30~ m.**
