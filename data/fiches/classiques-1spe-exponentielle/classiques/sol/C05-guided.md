On étudie la fonction ~f~ pour obtenir les hauteurs, on compare le câble à une parabole, puis on utilise ~f'~ pour la longueur et pour l'angle.

1. $f(-x)=\dfrac{e^{-x}+e^{x}}{2}=f(x)$. **La courbe est symétrique par rapport à l'axe des ordonnées**, situé à égale distance des deux poteaux.

2.
   a. La dérivée de $x\mapsto e^x$ est elle-même et celle de $x\mapsto e^{-x}$ est $x\mapsto-e^{-x}$. Donc $f'(x)=\dfrac{e^x-e^{-x}}{2}$.
   b. La fonction exponentielle est strictement croissante, donc $e^x>e^{-x}$ équivaut à ~x>-x~, c'est-à-dire à ~x>0~. Ainsi ~f'(x)~ est strictement positif pour ~x>0~, nul en ~0~ et strictement négatif pour ~x<0~. De plus, $f(0)=\dfrac{1+1}{2}=1$ et $f(-1)=f(1)=\dfrac{e+e^{-1}}{2}\approx1.5431$.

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

   c. Le minimum de ~f~ est ~f(0)=1~. Une unité représente ~10~ m : **le point le plus bas est à ~10~ m du sol et les points d'attache sont à environ ~15.43~ m**. La flèche est d'environ ~15.43-10=5.43~ m.

3.
   a. La parabole passe par les points d'attache si $p(1)=f(1)$, soit ~1+a=f(1)~. Donc **$a=f(1)-1\approx0.5431$**. On a aussi $p(-1)=1+a=f(-1)$. Comme ~a>0~, le minimum de ~p~ est $p(0)=1$ : la parabole a le même sommet que le câble.
   b. $f(0.5)=\dfrac{e^{0.5}+e^{-0.5}}{2}\approx1.1276$ et $p(0.5)=1+0.25a\approx1.1358$. L'écart est d'environ ~0.0081~ unité, soit **environ ~8~ cm**.

      ```courbe
      x: -1.2 ; 1.2
      y: 0 ; 1.8
      grille: 0.5
      f(x) = (e^x+e^(-x))/2 sur [-1 ; 1]   rouge
      p(x) = 1+0.5431*x^2 sur [-1 ; 1]   bleu pointillé
      taille: grande
      description: La chaînette, en rouge, et la parabole de même sommet et de mêmes points d'attache, en bleu pointillé, sont presque confondues.
      ```

      Sur le dessin, la chaînette en rouge et la parabole en bleu sont presque confondues. Pourtant, la seule parabole possible, celle qui a le même sommet et les mêmes points d'attache, ne passe pas par le même point en ~x=0.5~ : **le câble n'a pas la forme d'une parabole**. L'œil ne voit pas la différence, le calcul tranche.

4. On développe les deux carrés, avec $e^x\times e^{-x}=1$ :

   $$\begin{align*} (f(x))^2 &= \dfrac{e^{2x}+2+e^{-2x}}{4} \\ (f'(x))^2 &= \dfrac{e^{2x}-2+e^{-2x}}{4} \end{align*}$$

   Par soustraction, $(f(x))^2-(f'(x))^2=\dfrac{2-(-2)}{4}=1$.

5. Par symétrie, la longueur totale est le double de la longueur entre ~x=0~ et ~x=1~ :

   $$2f'(1)=2\times\dfrac{e-e^{-1}}{2}=e-\dfrac{1}{e}$$

   Or $e-\dfrac{1}{e}\approx2.3504$ : **le câble mesure environ ~23.50~ m**, pour ~20~ m entre les poteaux.

6. La pente de la tangente en ~x=1~ est $f'(1)=\dfrac{e-e^{-1}}{2}\approx1.1752$. Les deux axes ont la même unité, donc la tangente de l'angle cherché est égale à cette pente. La calculatrice donne environ $49.6^\circ$ : **le câble fait un angle d'environ $50^\circ$ avec l'horizontale** au point d'attache.
