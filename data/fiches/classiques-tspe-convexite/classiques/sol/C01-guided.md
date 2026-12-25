On traduit « ni cassure, ni angle » par des conditions sur ~f~ et sur ~f'~. La dérivée seconde donne ensuite le point d'inflexion, puis la secousse ressentie par les voyageurs.

1.
   a. Sans cassure : le raccord commence au bout de la voie 1, le point $(0\,;0)$, et finit au début de la voie 2, le point $(40\,;4)$. Donc **~f(0)=0~ et ~f(40)=4~**. Sans angle : en ces deux points, le raccord a la même tangente que la voie, qui est horizontale. Donc **~f'(0)=0~ et ~f'(40)=0~**.
   b. On a ~f'(x)=3a x^2+2b x+c~. La condition ~f(0)=0~ donne ~d=0~, et ~f'(0)=0~ donne ~c=0~. Il reste ~f(x)=a x^3+b x^2~.

      La condition ~f(40)=4~ s'écrit ~64000a+1600b=4~. On divise par ~40~ : **~1600a+40b=0.1~**.

      La condition ~f'(40)=0~ s'écrit ~4800a+80b=0~. On divise par ~80~ : **~60a+b=0~**.

   c. La seconde équation donne ~b=-60a~. On remplace dans la première :

      $$1600a-2400a=0.1$$

      Donc ~-800a=0.1~, d'où $a=-\dfrac{1}{8000}$, puis $b=\dfrac{60}{8000}$. Ainsi :

      $$f(x)=-\dfrac{x^3}{8000}+\dfrac{60x^2}{8000}$$

      Donc **$f(x)=\dfrac{x^2(60-x)}{8000}$**.

2.
   a. On dérive $f(x)=\dfrac{60x^2-x^3}{8000}$ :

      $$f'(x)=\dfrac{120x-3x^2}{8000}=\dfrac{3x(40-x)}{8000}$$

      Pour ~x~ dans $[0\,;40]$, ~x>=0~ et ~40-x>=0~, donc ~f'(x)>=0~ : **~f~ est croissante sur $[0\,;40]$**.

   b. On dérive encore :

      $$f''(x)=\dfrac{120-6x}{8000}=\dfrac{3(20-x)}{4000}$$

      Donc ~f''(x)>=0~ sur $[0\,;20]$ et ~f''(x)<=0~ sur $[20\,;40]$ : **~f~ est convexe sur $[0\,;20]$ et concave sur $[20\,;40]$**. La dérivée seconde s'annule en changeant de signe en ~20~, et seulement là. De plus, $f(20)=\dfrac{400\times40}{8000}=2$. L'unique point d'inflexion est **$I(20\,;2)$**, à mi-chemin des deux voies.

   c. La pente au point d'abscisse ~x~ est ~f'(x)~. Comme ~f''~ est positive sur $[0\,;20]$ et négative sur $[20\,;40]$, ~f'~ est croissante, puis décroissante : elle est maximale en ~20~. Or $f'(20)=\dfrac{3\times20\times20}{8000}=0.15$. **La pente est la plus forte au point d'inflexion ~I~, où elle vaut ~15~ %.**
   d. La tangente en ~I~ a pour équation ~y=0.15(x-20)+2~, c'est-à-dire **~y=0.15x-1~**. On calcule l'écart :

      $$\begin{align*} f(x)-(0.15x-1) &= \dfrac{60x^2-x^3-1200x+8000}{8000} \\ &= -\dfrac{x^3-60x^2+1200x-8000}{8000} \end{align*}$$

      Or $(x-20)^3=x^3-60x^2+1200x-8000$. Donc **$f(x)-(0.15x-1)=-\dfrac{(x-20)^3}{8000}$**.

      Cet écart est positif si ~x<20~ et négatif si ~x>20~ : la courbe est au-dessus de sa tangente avant ~I~, en dessous après. **La courbe traverse sa tangente en ~I~**, ce qui confirme que ~I~ est un point d'inflexion.

      ```courbe
      x: -20 ; 60
      y: -1 ; 5
      grille: 10 ; 1
      u(x) = 0 sur [-20 ; 0]   bleu
      w(x) = 4 sur [40 ; 60]   bleu
      f(x) = x^2*(60-x)/8000 sur [0 ; 40]   orange
      h(x) = 0.15*x-1   gris pointillé
      points: I(20 ; 2)
      taille: grande
      description: Le raccord, en orange, relie le bout de la voie 1 au début de la voie 2, en bleu. Il est tangent aux deux voies. Sa tangente au point d'inflexion I(20 ; 2), en gris pointillé, est sous la courbe avant I et au-dessus après I. Les deux axes n'ont pas la même échelle.
      ```

3.
   a. La fonction ~y~ est la composée de $t\mapsto vt$, de dérivée ~v~, suivie de ~f~. Donc **$y'(t)=v\,f'(vt)$**. On dérive de la même façon $t\mapsto f'(vt)$ : **$y''(t)=v^2f''(vt)$**.
   b. À l'entrée, $f''(0)=\dfrac{60}{4000}=0.015$ ; à la sortie, $f''(40)=-\dfrac{60}{4000}=-0.015$. Avec ~v^2=100~, l'accélération latérale vaut **~1.5~ m/s² à l'entrée et ~-1.5~ m/s² à la sortie**.

      Sur les voies 1 et 2, la position latérale est constante : l'accélération latérale est **nulle**. Elle passe donc brusquement de ~0~ à ~1.5~ à l'entrée, et de ~-1.5~ à ~0~ à la sortie. **Les voyageurs ressentent une secousse à l'entrée et une autre à la sortie.**

   c. On a $f_L(0)=0$ et $f_L(L)=12-8=4$ : il n'y a pas de cassure. De plus :

      $$f_L'(x)=\dfrac{24x}{L^2}-\dfrac{24x^2}{L^3}$$

      Donc $f_L'(0)=0$ et $f_L'(L)=\dfrac{24}{L}-\dfrac{24}{L}=0$ : il n'y a pas d'angle. **Le raccord convient.**

   d. On dérive encore :

      $$f_L''(x)=\dfrac{24}{L^2}-\dfrac{48x}{L^3}$$

      C'est une fonction affine décroissante. Elle vaut $\dfrac{24}{L^2}$ en ~0~ et $-\dfrac{24}{L^2}$ en ~L~. Donc, pour tout ~x~ de $[0\,;L]$ :

      $$-\dfrac{24}{L^2}\leqslant f_L''(x)\leqslant\dfrac{24}{L^2}$$

      **La plus grande valeur de $\left|f_L''(x)\right|$ est donc $\dfrac{24}{L^2}$**, atteinte aux deux extrémités.

      Avec ~v=10~, l'accélération latérale vaut au plus $\dfrac{2400}{L^2}$ en valeur absolue. Comme ~L>0~, on a $\dfrac{2400}{L^2}\leqslant1$ si et seulement si $L\geqslant\sqrt{2400}$. Or $\sqrt{2400}\approx48.99$. **Il faut une longueur de ~49~ m.**

4.
   a. On note ~p~ la fonction définie par $p(s)=4\left(10s^3-15s^4+6s^5\right)$. Sa dérivée est :

      $$\begin{align*} p'(s) &= 4\left(30s^2-60s^3+30s^4\right) \\ &= 120s^2\left(1-2s+s^2\right) \\ &= 120s^2(1-s)^2 \end{align*}$$

      Or $g(x)=p\left(\dfrac{x}{40}\right)$. Par composition, $g'(x)=\dfrac{1}{40}\times p'(s)$, donc **$g'(x)=3s^2(1-s)^2$**.

      Pour ~x=0~, on a ~s=0~, donc ~g(0)=0~ et ~g'(0)=0~. Pour ~x=40~, on a ~s=1~, donc ~g(40)=4(10-15+6)=4~ et ~g'(40)=0~. **Les quatre conditions sont vérifiées.**

   b. On développe : $3s^2(1-s)^2=3s^2-6s^3+3s^4$. On dérive par rapport à ~s~, puis on multiplie par $\dfrac{1}{40}$, comme à la question précédente :

      $$\begin{align*} g''(x) &= \dfrac{1}{40}\left(6s-18s^2+12s^3\right) \\ &= \dfrac{3}{20}s\left(1-3s+2s^2\right) \end{align*}$$

      Or ~(1-s)(1-2s)=1-3s+2s^2~. Donc **$g''(x)=\dfrac{3}{20}s(1-s)(1-2s)$**.

      Pour ~s=0~ et pour ~s=1~, on trouve ~g''(0)=0~ et ~g''(40)=0~. L'accélération latérale est nulle à l'entrée et à la sortie, comme sur les voies : il n'y a plus de saut. **La secousse a disparu.**

      Pour ~0<s<1~, ~g''(x)~ a le signe de ~1-2s~ : positif si $s<\dfrac{1}{2}$, négatif si $s>\dfrac{1}{2}$. La dérivée seconde change donc de signe pour $s=\dfrac{1}{2}$, c'est-à-dire ~x=20~. De plus :

      $$g(20)=4\left(\dfrac{10}{8}-\dfrac{15}{16}+\dfrac{6}{32}\right)=2$$

      **Le point d'inflexion est encore $I(20\,;2)$.**

   c. On a $q'(s)=1-6s+6s^2$. Son discriminant est ~36-24=12~ et ses racines sont :

      $$s_1=\dfrac{3-\sqrt{3}}{6}\text{ et }s_2=\dfrac{3+\sqrt{3}}{6}$$

      Ces deux nombres sont dans $[0\,;1]$. Comme ~6>0~, $q'$ est négative entre ses racines, positive à l'extérieur. Donc **~q~ est croissante sur $[0\,;s_1]$, décroissante sur $[s_1\,;s_2]$ et croissante sur $[s_2\,;1]$**.

      On calcule ~q(s_1)~ avec la forme factorisée ~q(s)=s(1-s)(1-2s)~. On a $1-s_1=s_2$ et $1-2s_1=\dfrac{\sqrt{3}}{3}$. De plus :

      $$s_1\times s_2=\dfrac{(3-\sqrt{3})(3+\sqrt{3})}{36}=\dfrac{1}{6}$$

      Donc $q(s_1)=\dfrac{1}{6}\times\dfrac{\sqrt{3}}{3}=\dfrac{\sqrt{3}}{18}$. De même, $1-s_2=s_1$ et $1-2s_2=-\dfrac{\sqrt{3}}{3}$, donc $q(s_2)=-\dfrac{\sqrt{3}}{18}$. Enfin, ~q(0)=q(1)=0~.

      La plus grande valeur de $\left|q(s)\right|$ sur $[0\,;1]$ est donc $\dfrac{\sqrt{3}}{18}$. Comme $g''(x)=\dfrac{3}{20}q(s)$, **la plus grande valeur de $\left|g''(x)\right|$ est $\dfrac{3}{20}\times\dfrac{\sqrt{3}}{18}=\dfrac{\sqrt{3}}{120}\approx0.0144$**.

      Pour ~f~, la plus grande valeur est ~0.015~, atteinte aux extrémités. **Le raccord ~g~ supprime la secousse, et son accélération latérale maximale est même un peu plus faible.** En contrepartie, sa pente en ~I~ est plus forte : $g'(20)=\dfrac{3}{16}=0.1875$ au lieu de ~0.15~.
