L'idée est de compter l'eau : chaque seconde apporte le même volume, et la hauteur gagnée dépend de la largeur du vase à cet endroit.

1. Le cylindre du bas a un volume de ~100*10=1000~ cm³. Comme ~1000/50=20~, il est plein au bout de ~20~ secondes. Le cylindre du haut a un volume de ~25*10=250~ cm³, et ~250/50=5~ : il se remplit en ~5~ secondes de plus. **La fonction ~h~ est définie sur $[0\,;25]$.**

   Sur $[0\,;20]$, il est entré ~50t~ cm³ d'eau dans un cylindre de base ~100~ cm². Donc ~100h(t)=50t~ et **~h(t)=0.5t~**.

   Sur $[20\,;25]$, la hauteur vaut déjà ~10~ cm. Il est entré ~50(t-20)~ cm³ dans le cylindre du haut, de base ~25~ cm² : l'eau y est montée de ~2(t-20)~ cm. Donc :

   $$\begin{align*} h(t) &= 10+2(t-20) \\ &= 2t-30 \end{align*}$$

   **Sur $[20\,;25]$, ~h(t)=2t-30~.** Les deux expressions donnent ~10~ pour ~t=20~ : la courbe est formée de deux segments qui se rejoignent.

   ```courbe
   x: 0 ; 26
   y: 0 ; 22
   grille: 2 ; 2
   axes: x = t (s) ; y = h(t) (cm)
   données: (0 ; 0) ; (20 ; 10) ; (25 ; 20)
   taille: moyenne
   description: Courbe formée de deux segments, qui joignent les points (0 ; 0), (20 ; 10) et (25 ; 20).
   ```

   Sur $[0\,;20]$, la hauteur ne dépasse pas ~10~ cm. On résout donc ~2t-30=14~ : ~2t=44~ et ~t=22~. **L'antécédent de ~14~ est ~22~** : la hauteur d'eau est de ~14~ cm au bout de ~22~ secondes.

2. Pendant chaque seconde, il entre le même volume d'eau. Là où le vase est large, ce volume s'étale : l'eau monte lentement et la courbe est peu pentue. Là où le vase est étroit, l'eau monte vite et la courbe est très pentue.

   - **Courbe ~1~ : vase B.** Elle est de plus en plus pentue : le vase est large en bas et étroit en haut.
   - **Courbe ~2~ : vase D.** Elle est moins pentue au milieu : le vase est étroit en bas, large au milieu, étroit en haut.
   - **Courbe ~3~ : vase A.** Elle est de moins en moins pentue : le vase est étroit en bas et large en haut.
   - **Courbe ~4~ : vase C.** Elle est plus pentue au milieu : le vase est large en bas, étroit au milieu, large en haut.

   Les vases remplis jusqu'à mi-hauteur au bout de ~6~ secondes sont **les vases C et D**. Leur moitié du haut est l'image de leur moitié du bas dans un miroir horizontal : les deux moitiés ont le même volume. Comme le débit est constant, chacune se remplit en ~6~ secondes.

3. On cherche d'abord le rayon de la surface de l'eau. On note ~S~ la pointe, ~O~ le centre du bord et ~P~ un point du bord : ~SO=10~ et ~OP=5~. Le segment $[SO]$ coupe la surface de l'eau en ~M~ et le segment $[SP]$ la coupe en ~N~, avec ~SM=x~. Les droites $(MN)$ et $(OP)$ sont parallèles. D'après le théorème de Thalès, $\dfrac{x}{10}=\dfrac{MN}{5}$, donc $MN=\dfrac{x}{2}$.

   L'eau forme un cône de hauteur ~x~ et de rayon $\dfrac{x}{2}$. Pour ~x~ dans $[0\,;10]$ :

   $$\begin{align*} V(x) &= \dfrac{1}{3}\times\pi\times\left(\dfrac{x}{2}\right)^2\times x \\ &= \dfrac{\pi x^3}{12} \end{align*}$$

   À mi-hauteur, $V(5)=\dfrac{125\pi}{12}$. Le verre plein contient $V(10)=\dfrac{1000\pi}{12}$, et ~1000=8*125~. **Rempli jusqu'à mi-hauteur, le verre ne contient qu'un huitième de sa capacité.**

   Le verre est à moitié plein quand $V(x)=\dfrac{V(10)}{2}$ :

   $$\dfrac{\pi x^3}{12}=\dfrac{1}{2}\times\dfrac{1000\pi}{12}$$

   Cela équivaut à ~x^3=500~. À la calculatrice, $7.93^3\approx498.7$ et $7.94^3\approx500.6$. Plus la hauteur est grande, plus il y a d'eau, donc **~7.93<x<7.94~**. L'eau arrive à environ ~7.9~ cm, presque ~80~ % de la hauteur du verre.

4. La courbe est formée de trois segments, donc le vase est formé de trois cylindres. On lit les coordonnées des extrémités : $(0\,;0)$, $(2\,;4)$, $(8\,;6)$ et $(10\,;10)$. On multiplie le débit par la durée pour avoir le volume, puis on divise par la hauteur pour avoir l'aire de la base.

   - Bas : ~4~ cm en ~2~ secondes. Le volume est ~30*2=60~ cm³ et la base ~60/4=15~ cm².
   - Milieu : ~2~ cm en ~6~ secondes. Le volume est ~30*6=180~ cm³ et la base ~180/2=90~ cm².
   - Haut : ~4~ cm en ~2~ secondes. Le volume est ~30*2=60~ cm³ et la base ~60/4=15~ cm².

   **Les cylindres mesurent ~4~, ~2~ et ~4~ cm de haut, et les aires de leurs bases sont ~15~, ~90~ et ~15~ cm².** La partie du milieu est bien plus large que les deux autres.

   ```figure
   fenetre: -6 ; 11 ; -0.6 ; 10.6
   taille: petite
   description: Coupe d'un vase formé de trois cylindres superposés de 4 cm, 2 cm et 4 cm de haut. Celui du milieu est bien plus large que les deux autres.
   ---
   segment(point(-2.19, 0, visible=faux), point(2.19, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-2.19, 0, visible=faux), point(-2.19, 4, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(2.19, 0, visible=faux), point(2.19, 4, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-2.19, 4, visible=faux), point(-5.35, 4, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(2.19, 4, visible=faux), point(5.35, 4, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-5.35, 4, visible=faux), point(-5.35, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(5.35, 4, visible=faux), point(5.35, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-5.35, 6, visible=faux), point(-2.19, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(5.35, 6, visible=faux), point(2.19, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-2.19, 6, visible=faux), point(-2.19, 10, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(2.19, 6, visible=faux), point(2.19, 10, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(7, 0, visible=faux), point(7, 10, visible=faux), couleur="gris", epaisseur=1)
   segment(point(6.6, 0, visible=faux), point(7.4, 0, visible=faux), couleur="gris", epaisseur=1)
   segment(point(6.6, 4, visible=faux), point(7.4, 4, visible=faux), couleur="gris", epaisseur=1)
   segment(point(6.6, 6, visible=faux), point(7.4, 6, visible=faux), couleur="gris", epaisseur=1)
   segment(point(6.6, 10, visible=faux), point(7.4, 10, visible=faux), couleur="gris", epaisseur=1)
   texte(9, 2, "4 cm")
   texte(9, 5, "2 cm")
   texte(9, 8, "4 cm")
   ```

   **Une courbe de remplissage ne redescend jamais** : l'eau ne fait qu'entrer dans le vase. **Elle ne contient pas de segment vertical** : au même instant, l'eau aurait plusieurs hauteurs, et ce ne serait pas la courbe d'une fonction.
