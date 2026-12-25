Les diagonales font apparaître deux triangles semblables : on en déduit la longueur de la diagonale, puis les cosinus dans des triangles rectangles.

1. On note $\Omega$ le centre du pentagone. L'angle au centre $\widehat{A\Omega B}$ mesure $\dfrac{360^\circ}{5}=72^\circ$ et le triangle $\Omega AB$ est isocèle en $\Omega$, donc $\widehat{\Omega AB}=54^\circ$. De même $\widehat{\Omega AE}=54^\circ$ : **l'angle $\widehat{BAE}$ mesure $108^\circ$**, et les quatre autres aussi.

   Le triangle ~ABC~ est isocèle en ~B~, donc $\widehat{BAC}=\dfrac{180^\circ-108^\circ}{2}=36^\circ$. De même $\widehat{DAE}=36^\circ$. Ainsi **$\widehat{CAD}=108^\circ-2\times36^\circ=36^\circ$**. Comme ~AC=AD~, **$\widehat{ACD}=\widehat{ADC}=\dfrac{180^\circ-36^\circ}{2}=72^\circ$**.

2. La bissectrice partage $\widehat{ACD}$ en deux angles de $36^\circ$. Le triangle ~ACF~ a deux angles de $36^\circ$, en ~A~ et en ~C~ : il est isocèle en ~F~ et ~FA=CF~. Dans le triangle ~CDF~, l'angle en ~F~ mesure $180^\circ-36^\circ-72^\circ=72^\circ$, comme l'angle en ~D~ : il est isocèle en ~C~ et ~CF=CD=1~. Donc ~FA=1~ et ~FD=x-1~.

   Les triangles ~ACD~ et ~CDF~ ont les mêmes angles : ils sont semblables. Donc :

   $$\dfrac{AC}{CD}=\dfrac{CD}{DF}$$

   C'est-à-dire $\dfrac{x}{1}=\dfrac{1}{x-1}$, soit **~x^2-x-1=0~**. Le discriminant est ~5~ et les solutions sont $\dfrac{1-\sqrt{5}}{2}<0$ et $\dfrac{1+\sqrt{5}}{2}$. Comme ~x>0~, **$x=\dfrac{1+\sqrt{5}}{2}$** : c'est le nombre d'or.

3. On a $36^\circ=\dfrac{\pi}{5}$ rad et $72^\circ=\dfrac{2\pi}{5}$ rad. Dans le triangle ~ACF~ isocèle en ~F~, la hauteur issue de ~F~ coupe $[AC]$ en son milieu ~G~. Dans le triangle ~AGF~ rectangle en ~G~ :

   $$\cos\dfrac{\pi}{5}=\dfrac{AG}{AF}=\dfrac{x}{2}=\dfrac{1+\sqrt{5}}{4}$$

   Dans le triangle ~ACD~ isocèle en ~A~, la hauteur issue de ~A~ coupe $[CD]$ en son milieu, donc :

   $$\begin{align*} \cos\dfrac{2\pi}{5} &= \dfrac{\frac{1}{2}}{x}=\dfrac{1}{1+\sqrt{5}} \\ &= \dfrac{\sqrt{5}-1}{(\sqrt{5}+1)(\sqrt{5}-1)} \\ &= \dfrac{\sqrt{5}-1}{4} \end{align*}$$

   Enfin $\dfrac{4\pi}{5}=\pi-\dfrac{\pi}{5}$, donc :

   $$\cos\dfrac{4\pi}{5}=-\cos\dfrac{\pi}{5}=-\dfrac{1+\sqrt{5}}{4}$$

4. Comme ~J~ a pour coordonnées $(0\,;1)$ :

   $$KJ=\sqrt{\left(\dfrac{1}{2}\right)^2+1^2}=\dfrac{\sqrt{5}}{2}$$

   Le point ~P~ est sur $[OI)$ avec ~KP=KJ~, donc son abscisse est $\dfrac{\sqrt{5}-1}{2}$. La médiatrice de $[OP]$ est perpendiculaire à l'axe des abscisses et passe par le milieu de $[OP]$ : c'est l'ensemble des points d'abscisse $\dfrac{\sqrt{5}-1}{4}=\cos\dfrac{2\pi}{5}$. Elle coupe donc le cercle trigonométrique aux points ~M~ et ~N~, images de $\dfrac{2\pi}{5}$ et de $-\dfrac{2\pi}{5}$. L'angle au centre entre deux sommets consécutifs d'un pentagone régulier est $\dfrac{2\pi}{5}$ : **~M~ et ~N~ sont les deux sommets voisins de ~I~**.

   ```figure
   fenetre: -1.3 ; 1.4 ; -1.3 ; 1.4
   taille: moyenne
   description: Le cercle trigonométrique, les points K, J et P, l'arc de centre K qui va de J à P, la médiatrice de [OP] en tirets, qui coupe le cercle en M et N, et le pentagone régulier obtenu.
   ---
   O = point(0, 0, etiquette="bas-gauche")
   cercle(O, 1, couleur="noir")
   segment(point(-1.15, 0, visible=faux), point(1.15, 0, visible=faux), couleur="noir")
   segment(point(0, -1.15, visible=faux), point(0, 1.15, visible=faux), couleur="noir")
   K = point(-0.5, 0, etiquette="bas")
   J = point(0, 1, etiquette="haut-droite")
   I = point(1, 0, etiquette="bas-droite")
   P = point(0.618, 0, etiquette="bas-droite")
   arc(K, rayon=1.1180, debut=-8, fin=71.43, couleur="orange", epaisseur=2)
   segment(point(0.309, -1.15, visible=faux), point(0.309, 1.15, visible=faux), couleur="rouge", trait="tirets", epaisseur=2)
   S0 = point(1, 0, visible=faux)
   S1 = point(0.309, 0.951, visible=faux)
   S2 = point(-0.809, 0.588, visible=faux)
   S3 = point(-0.809, -0.588, visible=faux)
   S4 = point(0.309, -0.951, visible=faux)
   polygone(S0, S1, S2, S3, S4, couleur="bleu", epaisseur=2)
   M = point(0.309, 0.951, etiquette="haut-droite")
   N = point(0.309, -0.951, etiquette="bas-droite")
   ```

   Construction : on place ~K~, milieu du segment qui joint ~O~ au point diamétralement opposé à ~I~, on trace le cercle de centre ~K~ passant par ~J~, puis la médiatrice de $[OP]$. **On reporte ensuite au compas la longueur ~IM~ sur le cercle**, à partir de ~M~, puis à partir de ~N~, pour obtenir les deux derniers sommets.
