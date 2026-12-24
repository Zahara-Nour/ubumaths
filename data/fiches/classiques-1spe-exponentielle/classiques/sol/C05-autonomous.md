On étudie la fonction ~f~ pour obtenir les hauteurs, on compare le câble à une parabole, puis on utilise ~f'~ pour la longueur et pour l'angle.

1. $f(-x)=\dfrac{e^{-x}+e^{x}}{2}=f(x)$ : la courbe est symétrique par rapport à l'axe des ordonnées.

   La dérivée de $x\mapsto e^{-x}$ est $x\mapsto-e^{-x}$, donc $f'(x)=\dfrac{e^x-e^{-x}}{2}$. La fonction exponentielle est strictement croissante, donc $e^x>e^{-x}$ équivaut à ~x>-x~, c'est-à-dire à ~x>0~. Ainsi ~f'(x)~ est strictement positif pour ~x>0~, nul en ~0~ et strictement négatif pour ~x<0~.

   ```variation
   variable: x
   domain: -1, 0, 1

   sign: f'(x)
     -1,0: -
     0: z
     0,1: +

   variation: f(x)
     -1: f(1), top
     0: 1, bottom
     1: f(1), top
   ```

   Le minimum de ~f~ est ~f(0)=1~ et $f(-1)=f(1)=\dfrac{e+e^{-1}}{2}\approx1.5431$. Une unité représente ~10~ m : **le point le plus bas est à ~10~ m du sol, les points d'attache sont à environ ~15.43~ m et la flèche est d'environ ~5.43~ m**.

2. Une parabole de sommet $(0\,;1)$ a une équation de la forme ~y=1+ax^2~. Elle passe par les points d'attache si ~1+a=f(1)~, soit $a=f(1)-1\approx0.5431$. En ~x=0.5~ :

   - pour la parabole, $1+0.25a\approx1.1358$ ;
   - pour le câble, $f(0.5)=\dfrac{e^{0.5}+e^{-0.5}}{2}\approx1.1276$.

   L'écart est d'environ ~0.0081~ unité, soit environ ~8~ cm. **Le câble n'a donc pas la forme d'une parabole**, même si les deux courbes sont presque confondues à l'œil.

   ```courbe
   x: -1.2 ; 1.2
   y: 0 ; 1.8
   grille: 0.5
   f(x) = (e^x+e^(-x))/2 sur [-1 ; 1]   rouge
   p(x) = 1+0.5431*x^2 sur [-1 ; 1]   bleu pointillé
   taille: grande
   description: La chaînette, en rouge, et la parabole de même sommet et de mêmes points d'attache, en bleu pointillé, sont presque confondues.
   ```

3. On développe les deux carrés, avec $e^x\times e^{-x}=1$ :

   $$\begin{align*} (f(x))^2 &= \dfrac{e^{2x}+2+e^{-2x}}{4} \\ (f'(x))^2 &= \dfrac{e^{2x}-2+e^{-2x}}{4} \end{align*}$$

   Par soustraction, $(f(x))^2-(f'(x))^2=\dfrac{2-(-2)}{4}=1$.

   Par symétrie, la longueur totale est le double de la longueur entre ~x=0~ et ~x=1~ :

   $$2f'(1)=2\times\dfrac{e-e^{-1}}{2}=e-\dfrac{1}{e}$$

   Or $e-\dfrac{1}{e}\approx2.3504$ : **le câble mesure environ ~23.50~ m**, pour ~20~ m entre les poteaux.

4. La pente de la tangente en ~x=1~ est $f'(1)=\dfrac{e-e^{-1}}{2}\approx1.1752$. Les deux axes ont la même unité, donc la tangente de l'angle cherché est égale à cette pente. La calculatrice donne environ $49.6^\circ$ : **le câble fait un angle d'environ $50^\circ$ avec l'horizontale**.
