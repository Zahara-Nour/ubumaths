La boule flotte quand l'eau déplacée a la même masse qu'elle : cela donne une équation dont l'inconnue est la hauteur sous l'eau. On ne sait pas la résoudre par une formule, mais on prouve qu'elle a une seule solution et on l'encadre.

1.
   a. **Demi-boule.** La formule donne $V(1)=\dfrac{2\pi}{3}$. La boule entière a pour volume $\dfrac{4}{3}\pi\times1^3=\dfrac{4\pi}{3}$ dm³, et sa moitié est bien $\dfrac{2\pi}{3}$.

      **Boule entière.** La formule donne $V(2)=\dfrac{\pi\times4\times1}{3}=\dfrac{4\pi}{3}$ : c'est bien le volume de la boule.

   b. La boule a un volume de $\dfrac{4\pi}{3}$ dm³ et chaque décimètre cube a une masse de ~0.6~ kg. Sa masse est $0.6\times\dfrac{4\pi}{3}=0.8\pi$ : **la masse de la boule est $0.8\pi$ kg**, soit environ ~2.5~ kg.
   c. L'eau déplacée a pour volume ~V(h)~ dm³, donc pour masse ~V(h)~ kg. D'après le principe d'Archimède, cette masse est égale à celle de la boule :

      $$\dfrac{\pi h^2(3-h)}{3}=0.8\pi$$

      On multiplie par ~3~ et on divise par $\pi$ : **~h^2(3-h)=2.4~**.

2.
   a. On développe : ~f(h)=3h^2-h^3~. La fonction ~f~ est un polynôme, donc elle est dérivable sur $[0\,;2]$, et :

      $$f'(h)=6h-3h^2=3h(2-h)$$

      Pour tout ~h~ de $]0\,;2[$, ~h>0~ et ~2-h>0~, donc $f'(h)>0$. **La fonction ~f~ est strictement croissante sur $[0\,;2]$**, de ~f(0)=0~ à ~f(2)=4~.

   b. La fonction ~f~ est dérivable, donc continue sur $[0\,;2]$. Elle est strictement croissante sur cet intervalle. De plus, ~2.4~ est compris entre ~f(0)=0~ et ~f(2)=4~. D'après le théorème des valeurs intermédiaires, dans le cas strictement monotone, **l'équation ~f(h)=2.4~ a une unique solution $\alpha$ dans $[0\,;2]$**.
   c. On calcule ~f(1)=2~. Donc $f(1)<f(\alpha)$. Comme ~f~ est strictement croissante, $1<\alpha$. La hauteur totale est ~2~ dm : **plus de la moitié de la hauteur de la boule est sous l'eau**.

3.
   a. On calcule ~f~ avec un pas de ~0.1~ à partir de ~1~, puis avec un pas de ~0.01~ :

      - ~f(1.1)=2.299~ et ~f(1.2)=2.592~, donc **$1.1<\alpha<1.2$** ;
      - $f(1.13)\approx2.388$ et $f(1.14)\approx2.417$, donc **$1.13<\alpha<1.14$**.

   b. $f(1.135)\approx2.4025$. Ce nombre est supérieur à ~2.4~ et ~f~ est strictement croissante, donc $1.13<\alpha<1.135$. En centimètres, la hauteur sous l'eau est comprise entre ~11.3~ et ~11.35~.

      **Au millimètre près, ~11.3~ cm de la boule sont sous l'eau**, sur une hauteur totale de ~20~ cm.

4.
   a. La boule a maintenant une masse de $\dfrac{4\pi}{3}\times d$ kg, et l'eau déplacée une masse de ~V(h)~ kg. Le principe d'Archimède donne :

      $$\dfrac{\pi h^2(3-h)}{3}=\dfrac{4\pi d}{3}$$

      On multiplie par ~3~ et on divise par $\pi$ : **~f(h)=4d~**.

   b. La fonction ~f~ est continue et strictement croissante sur $[0\,;2]$, de ~0~ à ~4~.

      - Si ~0<d<1~, alors ~4d~ est strictement compris entre ~0~ et ~4~. D'après le théorème des valeurs intermédiaires, dans le cas strictement monotone, il y a **une unique solution**, et elle est dans $]0\,;2[$.
      - Si ~d=1~, on cherche ~h~ tel que ~f(h)=4~ : il y a **une unique solution, ~h=2~**. La boule est tout entière sous l'eau, juste sous la surface.
      - Si ~d>1~, alors ~4d>4~. Or ~4~ est le maximum de ~f~ : il n'y a **aucune solution**.

      Pour l'ébène, ~4d=4.4~, et ~4.4>4~ : même tout entière sous l'eau, la boule ne déplace pas assez d'eau. **La boule en ébène coule.**

   c. Pour tout ~h~ de $[0\,;2]$, le nombre ~2-h~ est aussi dans $[0\,;2]$, et :

      $$\begin{align*} f(2-h) &= (2-h)^2(3-(2-h)) \\ &= (4-4h+h^2)(1+h) \\ &= 4+4h-4h-4h^2+h^2+h^3 \\ &= 4-3h^2+h^3 \end{align*}$$

      Or ~f(h)=3h^2-h^3~. Donc **~f(2-h)=4-f(h)~**.

   d. On cherche la solution de $f(h)=4\times0.4=1.6$. Or $f(2-\alpha)=4-f(\alpha)=4-2.4=1.6$ : le nombre $2-\alpha$ convient, et c'est l'unique solution d'après la question 4) b).

      Comme $1.13<\alpha<1.135$, on a $0.865<2-\alpha<0.87$. **Environ ~8.7~ cm de cette boule sont sous l'eau.** C'est exactement la hauteur de la boule de pin qui dépasse de l'eau.

5.
   a. La fonction ~k~ est le quart de ~f~ : elle est continue et strictement croissante sur $[0\,;2]$, avec ~k(0)=0~ et ~k(2)=1~. Pour tout ~d~ de $[0\,;1]$, l'équation ~k(h)=d~ a donc une unique solution dans $[0\,;2]$, notée ~g(d)~. **La fonction ~k~ admet une fonction réciproque ~g~, définie sur $[0\,;1]$.**

      L'égalité ~k(h)=d~ s'écrit aussi ~f(h)=4d~. **~g(d)~ est donc la hauteur sous l'eau, en décimètres, d'une boule dont la matière a une masse de ~d~ kg par décimètre cube.**

   b. ~k(0)=0~, $k(1)=\dfrac{2}{4}=0.5$ et ~k(2)=1~. Donc **~g(0)=0~, ~g(0.5)=1~ et ~g(1)=2~**. Une boule dont la matière est deux fois moins dense que l'eau s'enfonce exactement à moitié.
   c. Le repère est orthonormé : la courbe de ~g~ est la **symétrique de la courbe de ~k~ par rapport à la droite d'équation ~y=x~**. À chaque point de la courbe de ~k~, on échange les deux coordonnées.

      | Courbe de $k$ | Courbe de $g$ |
      | --- | --- |
      | $(0\,;0)$ | $(0\,;0)$ |
      | $(0.5\,;0.16)$ | $(0.16\,;0.5)$ |
      | $(1\,;0.5)$ | $(0.5\,;1)$ |
      | $(1.5\,;0.84)$ | $(0.84\,;1.5)$ |
      | $(2\,;1)$ | $(1\,;2)$ |

      ```courbe
      x: 0 ; 2.2
      y: 0 ; 2.2
      grille: 0.5 ; 0.5
      repere: orthonormé
      k(x) = x^2*(3-x)/4 sur [0 ; 2]   bleu   nom=k
      g(x) = 1+2*sin(arcsin(2*x-1)/3) sur [0 ; 1]   orange   nom=g
      p(x) = x   gris pointillé
      taille: moyenne
      description: Dans un repère orthonormé, la courbe de k (bleu) monte de (0 ; 0) à (2 ; 1). La courbe de g (orange) monte de (0 ; 0) à (1 ; 2). Elles sont symétriques par rapport à la droite d'équation y = x (gris pointillé).
      ```

   d. On cherche ~h~ tel que $f(h)=4\times0.01=0.04$. La calculatrice donne $f(0.11)\approx0.035$ et $f(0.12)\approx0.041$. Comme ~f~ est continue et strictement croissante, **~0.11<g(0.01)<0.12~**.

      Le diamètre est ~2~ dm. Comme $\dfrac{0.11}{2}=5.5\,\%$ et $\dfrac{0.12}{2}=6\,\%$, **entre ~5.5~ % et ~6~ % du diamètre est sous l'eau**. Ce n'est pas ~1~ %, alors que la boule est cent fois moins dense que l'eau : le bas d'une boule est étroit, il faut l'enfoncer davantage pour déplacer assez d'eau.

6.
   a. On remplace ~h~ par ~xR~ dans le volume de la partie sous l'eau :

      $$\begin{align*} \dfrac{\pi h^2(3R-h)}{3} &= \dfrac{\pi x^2R^2(3R-xR)}{3} \\ &= \dfrac{\pi R^3x^2(3-x)}{3} \end{align*}$$

      La masse de la boule est $\dfrac{4}{3}\pi R^3d$ kg. Le principe d'Archimède donne :

      $$\dfrac{\pi R^3x^2(3-x)}{3}=\dfrac{4\pi R^3d}{3}$$

      On multiplie par ~3~ et on divise par $\pi R^3$ : **~x^2(3-x)=4d~**.

      Cette équation ne contient plus ~R~. Le nombre ~x~ est donc le même pour toutes les boules de même matière. La proportion de la hauteur qui est sous l'eau est $\dfrac{h}{2R}=\dfrac{x}{2}$ : **elle ne dépend pas du rayon**.

   b. Pour le pin, ~x^2(3-x)=2.4~, donc $x=\alpha$. Le rayon est de ~50~ cm, donc la hauteur sous l'eau est $50\alpha$ cm. Comme $1.13<\alpha<1.135$, on a $56.5<50\alpha<56.75$. **Environ ~57~ cm de cette boule sont sous l'eau**, sur une hauteur totale de ~1~ m.
