On traduit « ni cassure, ni angle » par quatre conditions sur ~f~ et sur ~f'~. La dérivée seconde donne ensuite le point d'inflexion, puis la secousse ressentie par les voyageurs.

1. Sans cassure, le raccord va du point $(0\,;0)$ au point $(40\,;4)$ : ~f(0)=0~ et ~f(40)=4~. Sans angle, il a en ces points la même tangente que les voies, qui sont horizontales : ~f'(0)=0~ et ~f'(40)=0~.

   On a ~f'(x)=3a x^2+2b x+c~. Les conditions en ~0~ donnent ~d=0~ et ~c=0~. Les conditions en ~40~ s'écrivent alors :

   $$\begin{cases} 64000a+1600b=4 \\ 4800a+80b=0 \end{cases}$$

   La seconde équation donne ~b=-60a~. La première devient ~64000a-96000a=4~, donc $a=-\dfrac{4}{32000}=-\dfrac{1}{8000}$, puis $b=\dfrac{60}{8000}$. Il y a une seule solution, et elle vérifie les quatre conditions : **la seule fonction qui convient est $f(x)=\dfrac{60x^2-x^3}{8000}=\dfrac{x^2(60-x)}{8000}$**.

2. On dérive deux fois :

   $$\begin{align*} f'(x) &= \dfrac{120x-3x^2}{8000}=\dfrac{3x(40-x)}{8000} \\ f''(x) &= \dfrac{120-6x}{8000}=\dfrac{3(20-x)}{4000} \end{align*}$$

   Donc ~f''~ est positive sur $[0\,;20]$ et négative sur $[20\,;40]$ : **~f~ est convexe sur $[0\,;20]$ et concave sur $[20\,;40]$**. Comme ~f''~ s'annule en changeant de signe en ~20~, et seulement là, et que $f(20)=\dfrac{400\times40}{8000}=2$, le point d'inflexion est **$I(20\,;2)$**.

   La pente est ~f'(x)~. D'après le signe de ~f''~, ~f'~ est croissante sur $[0\,;20]$, puis décroissante sur $[20\,;40]$. Son maximum est ~f'(20)=0.15~ : **la pente est la plus forte en ~I~, où elle vaut ~15~ %**.

   La tangente en ~I~ a pour équation ~y=0.15(x-20)+2~, c'est-à-dire ~y=0.15x-1~. Or :

   $$\begin{align*} f(x)-(0.15x-1) &= \dfrac{60x^2-x^3-1200x+8000}{8000} \\ &= -\dfrac{(x-20)^3}{8000} \end{align*}$$

   Cet écart est positif si ~x<20~ et négatif si ~x>20~ : **la courbe passe d'au-dessus à en dessous de sa tangente en ~I~, elle la traverse**.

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

3. La fonction $y$ est la composée de $t\mapsto10t$, de dérivée ~10~, suivie de ~f~. Donc $y'(t)=10f'(10t)$, puis $y''(t)=100f''(10t)$.

   À l'entrée, ~x=0~ et ~f''(0)=0.015~ ; à la sortie, ~x=40~ et ~f''(40)=-0.015~. **L'accélération latérale vaut ~1.5~ m/s² à l'entrée et ~-1.5~ m/s² à la sortie.** Sur les deux voies, la position latérale est constante, donc l'accélération latérale est nulle. **À chaque bout du raccord, elle saute brusquement entre ~0~ et une valeur non nulle : c'est la secousse.**

4. **Les conditions.** On note $p(s)=4\left(10s^3-15s^4+6s^5\right)$. Alors $g(x)=p\left(\dfrac{x}{40}\right)$ et, par composition, $g'(x)=\dfrac{1}{40}p'(s)$. Donc :

   $$\begin{align*} g'(x) &= \dfrac{4}{40}\left(30s^2-60s^3+30s^4\right) \\ &= 3s^2(1-s)^2 \end{align*}$$

   Pour ~x=0~, on a ~s=0~, donc ~g(0)=0~ et ~g'(0)=0~. Pour ~x=40~, on a ~s=1~, donc ~g(40)=4(10-15+6)=4~ et ~g'(40)=0~. **Le raccord convient.**

   **La secousse.** On dérive de la même façon $3s^2-6s^3+3s^4$ :

   $$\begin{align*} g''(x) &= \dfrac{1}{40}\left(6s-18s^2+12s^3\right) \\ &= \dfrac{3}{20}\left(s-3s^2+2s^3\right) \end{align*}$$

   Pour ~s=0~ et pour ~s=1~, on trouve ~0~ : l'accélération latérale est nulle à l'entrée et à la sortie, comme sur les voies. **La secousse a disparu.**

   **Le maximum.** On étudie ~q(s)=s-3s^2+2s^3~ sur $[0\,;1]$. Sa dérivée $q'(s)=1-6s+6s^2$ a pour discriminant ~12~ et pour racines :

   $$s_1=\dfrac{3-\sqrt{3}}{6}\text{ et }s_2=\dfrac{3+\sqrt{3}}{6}$$

   Elle est négative entre ses racines et positive à l'extérieur. Donc ~q~ est croissante sur $[0\,;s_1]$, décroissante sur $[s_1\,;s_2]$ et croissante sur $[s_2\,;1]$. On a ~q(0)=q(1)=0~.

   Pour calculer les deux autres valeurs, on factorise : ~q(s)=s(1-s)(1-2s)~. Or $1-s_1=s_2$, $s_1\times s_2=\dfrac{9-3}{36}=\dfrac{1}{6}$ et $1-2s_1=\dfrac{\sqrt{3}}{3}$. Donc $q(s_1)=\dfrac{\sqrt{3}}{18}$ et, de même, $q(s_2)=-\dfrac{\sqrt{3}}{18}$.

   La plus grande valeur de $\left|g''(x)\right|$ est donc $\dfrac{3}{20}\times\dfrac{\sqrt{3}}{18}=\dfrac{\sqrt{3}}{120}\approx0.0144$. Pour ~f~, la fonction affine ~f''~ décroît de ~0.015~ à ~-0.015~ : la plus grande valeur de $\left|f''(x)\right|$ est ~0.015~.

   En multipliant par ~100~, l'accélération latérale maximale est environ ~1.44~ m/s² avec ~g~, contre ~1.5~ m/s² avec ~f~. **Non, elle n'est pas plus forte : elle est même un peu plus faible, et la secousse a disparu.**
