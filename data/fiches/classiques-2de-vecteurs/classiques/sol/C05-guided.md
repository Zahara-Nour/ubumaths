L'idée est de séparer les deux coordonnées : l'ordonnée de $\vec{w}$ donne la durée, et son abscisse donne la dérive.

1.
   a. On met $\vec{c}$ au bout de $\vec{v}$. On calcule $\vec{w}(0+0.6\,;1+0)$, soit **$\vec{w}(0.6\,;1)$**.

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

      Sa norme est $\sqrt{0.6^2+1^2}=\sqrt{1.36}\approx1.17$. **Vu de la rive, on avance à environ ~1.17~ m/s.**

   b. L'ordonnée de $\vec{w}$ est ~1~ : **l'ordonnée augmente de ~1~ m chaque seconde**. Le courant n'y change rien. Pour atteindre l'ordonnée ~40~, il faut **~40~ s**.

      Pendant ce temps, l'abscisse augmente de ~40*0.6=24~ m. **On arrive au point $(24\,;40)$ : on a dérivé de ~24~ m.**

   c. La distance entre $O$ et le point d'arrivée est $\sqrt{24^2+40^2}=\sqrt{2176}\approx46.6$. **On a parcouru environ ~46.6~ m.**

2.
   a. On doit rester sur l'axe des ordonnées, donc **l'abscisse de $\vec{w}$ doit être ~0~**. On a donc ~a+0.6=0~, soit ~a=-0.6~. Puis ~b^2=1-0.6^2=0.64~ et ~b>0~, donc ~b=0.8~. **Le cap est $\vec{v}(-0.6\,;0.8)$, et $\vec{w}(0\,;0.8)$.**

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

   b. L'ordonnée augmente de ~0.8~ m chaque seconde. La durée est $\dfrac{40}{0.8}=50$. **La traversée dure ~50~ s.**

   c. Les vecteurs $\vec{v}$, $\vec{c}$ et $\vec{w}$ forment un triangle rectangle. Son hypoténuse mesure ~1~, et le côté opposé à l'angle cherché mesure ~0.6~. Le sinus de l'angle est donc ~0.6~. **Le cap s'écarte d'environ $37^\circ$ de la perpendiculaire, vers l'amont**, c'est-à-dire contre le courant.

3.
   a. L'ordonnée de $\vec{w}$ est ~b+0=b~. L'ordonnée augmente donc de ~b~ mètres chaque seconde, et il faut parcourir ~40~ m. **La durée est $\dfrac{40}{b}$ secondes**, quel que soit le courant.

   b. On a ~b^2=1-a^2~, donc ~b^2<=1~. Comme ~b>0~, on obtient **~b<=1~**. Donc $\dfrac{40}{b}\geqslant40$, avec égalité pour ~b=1~ et ~a=0~. **La traversée la plus rapide dure ~40~ s : c'est quand on nage droit vers l'autre rive.**

      Le chemin le plus court, long de ~40~ m, arrive juste en face et demande ~50~ s. En nageant droit, le chemin mesure environ ~46.6~ m et demande ~40~ s. **Le chemin le plus court n'est pas le plus rapide.**

4.
   a. Il faudrait ~a+1.25=0~, donc ~a=-1.25~ et ~a^2=1.5625~. Or ~a^2=1-b^2~, donc ~a^2<=1~. **C'est impossible : le courant est plus rapide que la nage.**

   b. L'abscisse de $\vec{w}$ est ~a+1.25~ : c'est la dérive en une seconde. D'après la question 3) a), la traversée dure $\dfrac{40}{b}$ secondes. On multiplie : **$d=\dfrac{40(a+1.25)}{b}$**.

   c. On vérifie d'abord que ~0.96^2+0.28^2=0.9216+0.0784=1~. On remplace ensuite ~a~ et ~b~ :

      - $(0\,;1)$ : $d=\dfrac{40\times1.25}{1}=50$ m ;
      - $(-0.6\,;0.8)$ : $d=\dfrac{40\times0.65}{0.8}=32.5$ m ;
      - $(-0.8\,;0.6)$ : $d=\dfrac{40\times0.45}{0.6}=30$ m ;
      - $(-0.96\,;0.28)$ : $d=\dfrac{40\times0.29}{0.28}\approx41.4$ m.

      **Parmi ces quatre caps, $(-0.8\,;0.6)$ donne la plus petite dérive : ~30~ m.** Si l'on nage trop vers l'amont, la traversée dure plus longtemps et la dérive augmente.

5.
   a. On développe chaque carré :

      $$\begin{align*} (0.75b-a)^2 &= 0.5625b^2-1.5ab+a^2 \\ (0.75a+b)^2 &= 0.5625a^2+1.5ab+b^2 \end{align*}$$

      On additionne : les termes en ~ab~ s'annulent. La somme est $1.5625a^2+1.5625b^2$, c'est-à-dire $1.5625(a^2+b^2)$. **Comme ~a^2+b^2=1~, elle vaut toujours ~1.5625=1.25^2~.**

   b. Le carré ~(0.75a+b)^2~ est positif ou nul. **Donc ~(0.75b-a)^2<=1.25^2~.** Si ~0.75b-a~ était plus grand que ~1.25~, son carré serait plus grand que ~1.25^2~, ce qui est faux. **Donc ~0.75b-a<=1.25~.**

   c. On ajoute ~a~ aux deux membres : **~0.75b<=a+1.25~**. On multiplie par ~40~, puis on divise par ~b~, qui est positif :

      $$\begin{align*} \dfrac{40\times0.75b}{b} &\leqslant \dfrac{40(a+1.25)}{b} \\ 30 &\leqslant d \end{align*}$$

      La dérive est donc toujours d'au moins ~30~ m, et elle vaut ~30~ m pour le cap $(-0.8\,;0.6)$. **La plus petite dérive possible est ~30~ m.**
