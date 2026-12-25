On exprime l'angle sous lequel on voit la goutte en fonction de l'angle d'incidence, puis on cherche son maximum. Près d'un maximum, une fonction varie très peu : beaucoup de rayons sortent presque dans la même direction, et c'est là que la goutte brille.

1.
   a. Les points $A$, $B$ et $C$ sont sur le cercle, donc $OA=OB=OC$ : les triangles $OAB$ et $OBC$ sont isocèles en $O$. Dans un triangle isocèle, les angles à la base sont égaux.

      Dans $OAB$, l'angle en $A$ vaut $r$, donc l'angle en $B$ aussi. La réflexion donne le même angle $r$ entre $[BO]$ et $[BC]$. Dans $OBC$, l'angle en $B$ vaut $r$, donc l'angle en $C$ aussi.

   b. En $A$, la droite $(OA)$ fait l'angle $i$ avec l'ancienne direction et l'angle $r$ avec la nouvelle, du même côté. La déviation est la différence, $i-r$.

      En $B$, l'angle entre $[BA]$ et $[BC]$ vaut $2r$. Le prolongement de $[AB]$ fait un angle plat avec $[BA]$, donc la déviation est $\pi-2r$.

      En $C$, l'angle vaut $r$ dans l'eau et $i$ dans l'air : la déviation est encore $i-r$.

   c. On ajoute les trois déviations :

      $$\begin{align*} D &= (i-r)+(\pi-2r)+(i-r) \\ &= \pi+2i-4r \end{align*}$$

2.
   a. Pour $i=30^\circ$, $\sin(r)=\dfrac{3}{4}\times\dfrac{1}{2}=0.375$, donc $r\approx22.02^\circ$ et $\phi\approx4\times22.02-60\approx28.1^\circ$.

      Pour $i=60^\circ$, $\sin(r)=\dfrac{3}{4}\times\dfrac{\sqrt{3}}{2}\approx0.6495$, donc $r\approx40.51^\circ$ et $\phi\approx4\times40.51-120\approx42.0^\circ$.

      | $i$ | $r$ | $\phi$ |
      | --- | --- | --- |
      | $30$ | $22.0$ | $28.1$ |
      | $60$ | $40.5$ | $42.0$ |

   b. Dans le tableau, $\phi$ augmente, puis diminue. Il semble ne pas dépasser **$42^\circ$ environ**, pour $i$ proche de $60^\circ$.

3.
   a. À gauche, on dérive une fonction composée : la dérivée de $\sin(r(i))$ est $r'(i)\cos(r(i))$. L'égalité est vraie pour tout $i$, donc les deux dérivées sont égales :

      $$r'(i)\cos(r(i))=\dfrac{3}{4}\cos(i)$$

      Comme $r(i)$ est dans $\left[0\,;\dfrac{\pi}{2}\right[$, son cosinus est strictement positif. On peut diviser :

      $$r'(i)=\dfrac{3\cos(i)}{4\cos(r(i))}$$

   b. On a $\phi'(i)=4r'(i)-2$, donc :

      $$\phi'(i)=\dfrac{3\cos(i)}{\cos(r(i))}-2$$

      Ainsi, $\phi'(i)\geqslant0$ équivaut à $\dfrac{3\cos(i)}{\cos(r(i))}\geqslant2$. On multiplie par $\cos(r(i))$, qui est strictement positif : cela équivaut à $3\cos(i)\geqslant2\cos(r(i))$.

   c. On utilise $\cos^2+\sin^2=1$ deux fois :

      $$\begin{align*} \cos^2(r(i)) &= 1-\sin^2(r(i)) \\ &= 1-\dfrac{9}{16}\sin^2(i) \\ &= 1-\dfrac{9}{16}\left(1-\cos^2(i)\right) \\ &= \dfrac{7}{16}+\dfrac{9}{16}\cos^2(i) \end{align*}$$

      Les deux membres de $3\cos(i)\geqslant2\cos(r(i))$ sont positifs. Élever au carré donne donc une inégalité équivalente :

      $$\begin{align*} 9\cos^2(i) &\geqslant 4\cos^2(r(i)) \\ 9\cos^2(i) &\geqslant \dfrac{7}{4}+\dfrac{9}{4}\cos^2(i) \\ \dfrac{27}{4}\cos^2(i) &\geqslant \dfrac{7}{4} \end{align*}$$

      Donc $\phi'(i)\geqslant0$ équivaut à $\cos^2(i)\geqslant\dfrac{7}{27}$.

4.
   a. Sur $\left[0\,;\dfrac{\pi}{2}\right[$, le cosinus est positif : la condition s'écrit $\cos(i)\geqslant\sqrt{\dfrac{7}{27}}$. Le cosinus y est continu et strictement décroissant, de $1$ vers $0$. Il existe donc un unique angle $i_0$ tel que $\cos(i_0)=\sqrt{\dfrac{7}{27}}\approx0.509$. La condition équivaut à $i\leqslant i_0$.

      La fonction $\phi$ est croissante sur $[0\,;i_0]$, puis décroissante : elle a **un maximum, atteint seulement en $i_0$**.

      ```variation
      variable: i
      domain: 0, i_0, \frac{\pi}{2}

      sign: \phi'(i)
        0,i_0: +
        i_0: z
        i_0,\frac{\pi}{2}: -

      variation: \phi(i)
        0: 0, bottom
        i_0: \phi(i_0), top
        \frac{\pi}{2}: , bottom
      ```

      En degrés, $i_0\approx59.39$, puis $\sin(r(i_0))=\dfrac{3}{4}\sin(i_0)$ donne $r(i_0)\approx40.20$. Ainsi $\phi(i_0)=4r(i_0)-2i_0\approx42.03$. Au dixième : **$i_0\approx59.4^\circ$, $r(i_0)\approx40.2^\circ$ et $\phi(i_0)\approx42.0^\circ$**.

   b. Pour $i=55^\circ$, $\phi\approx41.6^\circ$ ; pour $i=65^\circ$, $\phi\approx41.3^\circ$. Entre les deux, $\phi$ monte jusqu'à $42.03^\circ$. Il reste entre $41.29^\circ$ et $42.03^\circ$ : il varie de **moins d'un degré**. Quand $i$ va de $10^\circ$ à $20^\circ$, $\phi$ passe de $9.9^\circ$ à $19.5^\circ$ : il varie de presque $10^\circ$.

      Au voisinage de $i_0$, la dérivée de $\phi$ est proche de $0$. Des rayons entrés avec des angles différents ressortent donc presque dans la même direction. Leur lumière s'ajoute : la goutte brille **sous l'angle de $42^\circ$**. Ailleurs, la lumière est dispersée.

5.
   a. En dérivant $\sin(r(i))=\dfrac{1}{n}\sin(i)$ comme à la question 3) a), on obtient :

      $$r'(i)=\dfrac{\cos(i)}{n\cos(r(i))}$$

      Donc $\phi'(i)=\dfrac{4\cos(i)}{n\cos(r(i))}-2$. En $i_0$, cette dérivée est nulle, d'où $2\cos(i_0)=n\cos(r(i_0))$. On élève au carré, puis on utilise $n^2\sin^2(r(i_0))=\sin^2(i_0)$ :

      $$\begin{align*} 4\cos^2(i_0) &= n^2\cos^2(r(i_0)) \\ &= n^2-n^2\sin^2(r(i_0)) \\ &= n^2-\sin^2(i_0) \\ &= n^2-1+\cos^2(i_0) \end{align*}$$

      Donc $3\cos^2(i_0)=n^2-1$, et **$\cos^2(i_0)=\dfrac{n^2-1}{3}$**. Pour $n=\dfrac{4}{3}$, on retrouve $\dfrac{7}{27}$.

   b. On calcule $i_0$ avec cette formule, puis $r(i_0)$ et $\phi(i_0)=4r(i_0)-2i_0$, en degrés.

      | Couleur | $i_0$ | $r(i_0)$ | $\phi(i_0)$ |
      | --- | --- | --- | --- |
      | Rouge | $59.53$ | $40.36$ | $42.4$ |
      | Violet | $58.83$ | $39.58$ | $40.6$ |

      Le rouge est vu sous le plus grand angle : il est **à l'extérieur** de l'arc, et le violet à l'intérieur. La largeur de l'arc est d'environ $42.37-40.65\approx1.7$ degré.

6.
   a. Les directions qui font un angle de $42^\circ$ avec une direction fixe forment un cône dont le sommet est l'œil. On voit donc **un cercle**, centré sur la direction opposée au Soleil. Le sol en cache une partie : il reste un arc.

      Le Soleil est à la hauteur $s$ au-dessus de l'horizon, donc la direction opposée pointe à $s$ degrés **au-dessous** de l'horizon. Le sommet de l'arc est à $42^\circ$ au-dessus de cette direction, donc à la hauteur **$42^\circ-s$**. Depuis le sol, on voit un arc seulement si **$s<42^\circ$** : pas d'arc-en-ciel quand le Soleil est haut.

   b. Une réflexion de plus ajoute une déviation $\pi-2r$ :

      $$\pi+2i-4r+(\pi-2r)=2\pi+2i-6r$$

      On dérive $\psi$ avec l'expression de $r'(i)$ :

      $$\psi'(i)=2-6r'(i)=2-\dfrac{9\cos(i)}{2\cos(r(i))}$$

      Comme $\cos(r(i))>0$, $\psi'(i)\geqslant0$ équivaut à $4\cos(r(i))\geqslant9\cos(i)$. Les deux membres sont positifs : on élève au carré, et on utilise l'expression de $\cos^2(r(i))$ de la question 3) c).

      $$\begin{align*} 16\cos^2(r(i)) &\geqslant 81\cos^2(i) \\ 7+9\cos^2(i) &\geqslant 81\cos^2(i) \\ \dfrac{7}{72} &\geqslant \cos^2(i) \end{align*}$$

      Le cosinus est décroissant. Donc $\psi$ est décroissante tant que $\cos^2(i)>\dfrac{7}{72}$, puis croissante : elle est **minimale quand $\cos^2(i)=\dfrac{7}{72}$**.

      On trouve $i\approx71.83^\circ$ et $r(i)\approx45.45^\circ$. En degrés, $\psi=180+2i-6r\approx$ **$51.0^\circ$**.

   c. Les rayons réfléchis une fois sont vus sous un angle d'au plus $42^\circ$. Les rayons réfléchis deux fois sont vus sous un angle d'au moins $51^\circ$. Entre $42^\circ$ et $51^\circ$, les gouttes ne renvoient **aucun** de ces rayons vers l'observateur : le ciel y paraît plus sombre.
