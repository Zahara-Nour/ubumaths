L'idée est de compter l'eau : chaque seconde apporte le même volume, et la hauteur gagnée dépend de la largeur du vase à cet endroit.

1.
   a. Le volume est ~50*20=1000~, donc **~1000~ cm³**. Il entre ~20~ cm³ par seconde, et ~1000/20=50~. **Le vase est plein au bout de ~50~ secondes.**
   b. Au bout de ~t~ secondes, il est entré ~20t~ cm³ d'eau. Cette eau forme un cylindre de base ~50~ cm² et de hauteur ~h(t)~, donc ~50h(t)=20t~. Ainsi **~h(t)=0.4t~**. La fonction ~h~ est définie sur $[0\,;50]$, car le vase est plein au bout de ~50~ secondes. C'est une fonction linéaire : **sa courbe est un segment de droite**, qui part de l'origine et va jusqu'au point de coordonnées $(50\,;20)$.
   c. Avec une base de ~100~ cm², on a ~100h(t)=20t~, donc ~h(t)=0.2t~. L'eau montait de ~0.4~ cm par seconde, elle monte maintenant de ~0.2~ cm par seconde. **Elle monte deux fois moins vite** : le même volume s'étale sur une surface deux fois plus grande.

2.
   a. Le cylindre du bas a un volume de ~100*10=1000~ cm³. Comme ~1000/50=20~, **il est plein au bout de ~20~ secondes**. Le cylindre du haut a un volume de ~25*10=250~ cm³. Comme ~250/50=5~, il se remplit en ~5~ secondes. **Le vase est plein au bout de ~25~ secondes.**
   b. Sur $[0\,;20]$, l'eau est dans le cylindre du bas : ~100h(t)=50t~, donc **~h(t)=0.5t~**.

      Sur $[20\,;25]$, le cylindre du bas est plein : la hauteur vaut déjà ~10~ cm. Depuis l'instant ~20~, il est entré ~50(t-20)~ cm³ dans le cylindre du haut, dont la base mesure ~25~ cm². L'eau y est montée de ~2(t-20)~ cm. Donc :

      $$\begin{align*} h(t) &= 10+2(t-20) \\ &= 10+2t-40 \\ &= 2t-30 \end{align*}$$

      Pour ~t=20~, on trouve ~0.5*20=10~ et ~2*20-30=10~. **Les deux expressions donnent bien ~10~ cm.**

   c. La courbe est formée de deux segments. Le second est plus pentu : l'eau monte plus vite dans la partie étroite.

      ```courbe
      x: 0 ; 26
      y: 0 ; 22
      grille: 2 ; 2
      axes: x = t (s) ; y = h(t) (cm)
      données: (0 ; 0) ; (20 ; 10) ; (25 ; 20)
      taille: moyenne
      description: Courbe formée de deux segments, qui joignent les points (0 ; 0), (20 ; 10) et (25 ; 20).
      ```

   d. Sur $[0\,;20]$, la hauteur ne dépasse pas ~10~ cm : l'antécédent est donc dans $[20\,;25]$. On résout ~2t-30=14~ : ~2t=44~, donc ~t=22~. **L'antécédent de ~14~ est ~22~** : la hauteur d'eau est de ~14~ cm au bout de ~22~ secondes.
   e. Le vase mesure ~20~ cm de haut, donc la mi-hauteur est ~10~ cm. Elle est atteinte **au bout de ~20~ secondes**. Comme ~20/25=0.8~, cela représente **~80~ % de la durée totale**.

3.
   a. Là où le vase est large, le volume qui entre en une seconde s'étale sur une grande surface : l'eau monte lentement. **Là où le vase est étroit, l'eau monte vite.** Sur la courbe, une montée lente donne une partie peu pentue et une montée rapide donne une partie très pentue.
   b. On compare la pente au début, au milieu et à la fin.

      - **Courbe ~1~ : vase B.** Elle est peu pentue au début, puis de plus en plus pentue. Le vase est large en bas et étroit en haut.
      - **Courbe ~2~ : vase D.** Elle est pentue au début et à la fin, et moins pentue au milieu. Le vase est étroit en bas, large au milieu, étroit en haut.
      - **Courbe ~3~ : vase A.** Elle est très pentue au début, puis de moins en moins pentue. Le vase est étroit en bas et large en haut.
      - **Courbe ~4~ : vase C.** Elle est peu pentue au début et à la fin, et très pentue au milieu. Le vase est large en bas, étroit au milieu, large en haut.

   c. La mi-hauteur est ~6~ cm. On lit que les courbes ~2~ et ~4~ passent par le point de coordonnées $(6\,;6)$ : ce sont **les vases C et D**.

      Dans ces deux vases, la moitié du haut est l'image de la moitié du bas dans un miroir horizontal. Les deux moitiés ont donc le même volume. Comme le débit est constant, chacune se remplit en ~6~ secondes.

4.
   a. La coupe du verre est un triangle, la pointe en bas. On note ~S~ la pointe, ~O~ le centre du bord et ~P~ un point du bord : ~SO=10~ et ~OP=5~. Le segment $[SO]$ coupe la surface de l'eau en ~M~ et le segment $[SP]$ la coupe en ~N~, avec ~SM=x~. Les droites $(MN)$ et $(OP)$ sont horizontales, donc parallèles. D'après le théorème de Thalès :

      $$\dfrac{SM}{SO}=\dfrac{MN}{OP} \text{ donc } \dfrac{x}{10}=\dfrac{MN}{5}$$

      On obtient $MN=\dfrac{5x}{10}=\dfrac{x}{2}$ : **la surface de l'eau est un disque de rayon $\dfrac{x}{2}$.**

   b. L'eau forme un cône de hauteur ~x~ et de rayon $\dfrac{x}{2}$. Son volume est le tiers du produit de l'aire de la base par la hauteur :

      $$\begin{align*} V(x) &= \dfrac{1}{3}\times\pi\times\left(\dfrac{x}{2}\right)^2\times x \\ &= \dfrac{1}{3}\times\dfrac{\pi x^2}{4}\times x \\ &= \dfrac{\pi x^3}{12} \end{align*}$$

      La hauteur d'eau va de ~0~ à ~10~ cm : ~V~ est définie sur $[0\,;10]$. On obtient, au dixième :

      | $x$ | $2$ | $4$ | $6$ | $8$ | $10$ |
      | --- | --- | --- | --- | --- | --- |
      | $V(x)$ | $2.1$ | $16.8$ | $56.5$ | $134.0$ | $261.8$ |

   c. On a $V(5)=\dfrac{125\pi}{12}$ et $V(10)=\dfrac{1000\pi}{12}$. Comme ~1000=8*125~, on obtient $V(5)=\dfrac{V(10)}{8}$. **Le verre rempli jusqu'à mi-hauteur n'est pas à moitié plein : il ne contient qu'un huitième de sa capacité.**
   d. On veut $V(x)=\dfrac{V(10)}{2}$ :

      $$\dfrac{\pi x^3}{12}=\dfrac{1}{2}\times\dfrac{1000\pi}{12}$$

      On multiplie les deux membres par ~12~, puis on les divise par $\pi$ : **~x^3=500~**.

      À la calculatrice, $7.93^3\approx498.7$ et $7.94^3\approx500.6$. Plus la hauteur est grande, plus il y a d'eau. Donc **~7.93<x<7.94~**. Le verre est à moitié plein quand l'eau atteint environ ~7.9~ cm, soit **presque ~80~ % de la hauteur**.

5.
   a. On lit les coordonnées des extrémités des segments : $(0\,;0)$, $(2\,;4)$, $(8\,;6)$ et $(10\,;10)$.

      - Cylindre du bas : ~4~ cm, rempli en ~2~ secondes.
      - Cylindre du milieu : ~6-4=2~ cm, rempli en ~8-2=6~ secondes.
      - Cylindre du haut : ~10-6=4~ cm, rempli en ~10-8=2~ secondes.

   b. On multiplie le débit par la durée pour avoir le volume, puis on divise par la hauteur pour avoir l'aire de la base.

      - Bas : ~30*2=60~ cm³ et ~60/4=15~ cm².
      - Milieu : ~30*6=180~ cm³ et ~180/2=90~ cm².
      - Haut : ~30*2=60~ cm³ et ~60/4=15~ cm².

      **Les aires des bases sont ~15~, ~90~ et ~15~ cm².** Le vase est étroit en bas, bien plus large au milieu, puis de nouveau étroit.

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

   c. **La courbe ne peut pas redescendre** : l'eau ne fait qu'entrer dans le vase, donc la hauteur ne diminue jamais.

      **Un segment vertical est impossible** : au même instant, l'eau aurait plusieurs hauteurs. Ce ne serait pas la courbe d'une fonction, car un nombre ne peut avoir qu'une seule image.
