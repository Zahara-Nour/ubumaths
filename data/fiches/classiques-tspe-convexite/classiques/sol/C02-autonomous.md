La courbe de l'exponentielle est au-dessus de sa tangente en ~0~. On applique cette inégalité à ~n~ nombres bien choisis, puis on multiplie : les exposants se compensent.

1. La fonction exponentielle est égale à sa dérivée seconde, qui est strictement positive : elle est convexe sur $\mathbb{R}$. Sa courbe est donc au-dessus de ses tangentes. Au point d'abscisse ~0~, la tangente a pour équation ~y=1+x~. Donc, pour tout réel ~x~, **~e^x>=1+x~**.

   **Cas d'égalité.** On pose ~f(x)=e^x-1-x~. On a ~f'(x)=e^x-1~, strictement négatif si ~x<0~ et strictement positif si ~x>0~. La fonction ~f~ est donc strictement décroissante sur $]-\infty\,;0]$ et strictement croissante sur $[0\,;+\infty[$. Comme ~f(0)=0~, on a ~f(x)>0~ pour tout ~x~ non nul : **il y a égalité seulement pour ~x=0~**.

2. Les nombres $a_i$ sont strictement positifs, donc ~m>0~. Pour chaque ~i~, on pose $x_i=\dfrac{a_i}{m}-1$ et on applique la question 1) à $x_i$. Comme $1+x_i=\dfrac{a_i}{m}$, on obtient :

   $$e^{x_i}\geqslant\dfrac{a_i}{m}$$

   Les deux membres de ces ~n~ inégalités sont strictement positifs : **on peut les multiplier membre à membre**.

   À gauche, on obtient l'exponentielle de la somme des exposants. Or $a_1+a_2+\ldots+a_n=nm$, donc cette somme est :

   $$\dfrac{a_1+a_2+\ldots+a_n}{m}-n=n-n=0$$

   Le membre de gauche est donc $e^0=1$. À droite, le produit des quotients $\dfrac{a_i}{m}$ est $\dfrac{P}{m^n}$. Ainsi $1\geqslant\dfrac{P}{m^n}$ et, comme $m^n>0$, **$P\leqslant m^n$**.

3. Si tous les nombres $a_i$ sont égaux à ~m~, alors $P=m^n$.

   Réciproquement, si l'un d'eux, noté $a_k$, est différent de ~m~, alors $x_k\neq0$. D'après la question 1), l'inégalité correspondante est stricte. Comme tous les membres sont strictement positifs, le produit des ~n~ inégalités donne une inégalité stricte : $1>\dfrac{P}{m^n}$, donc $P<m^n$.

   **Ainsi, $P=m^n$ si et seulement si tous les nombres $a_i$ sont égaux à ~m~.**

4.
   a. On note ~u~, ~v~ et ~w~ les longueurs des arêtes (en cm) et ~V~ le volume (en cm³). L'aire totale est ~2(u v+v w+w u)=24~, donc ~u v+v w+w u=12~. Les trois nombres strictement positifs ~u v~, ~v w~ et ~w u~ ont pour moyenne ~4~. Or ~V=u v w~, donc :

      $$V^2=(uv)\times(vw)\times(wu)\leqslant4^3$$

      Ainsi ~V^2<=64~ et, comme ~V>0~, ~V<=8~. D'après la question 3), il y a égalité si et seulement si ~u v=v w=w u=4~. De ~u v=v w~, on tire ~u=w~ ; de ~v w=w u~, on tire ~v=u~. Alors ~u^2=4~, donc ~u=v=w=2~. **Le plus grand volume est ~8~ cm³, et seul le cube d'arête ~2~ cm l'atteint.**

   b. Pour ~x>0~, on écrit $x^2+\dfrac{2}{x}=x^2+\dfrac{1}{x}+\dfrac{1}{x}$. C'est la somme de trois nombres strictement positifs, de produit ~1~. Leur moyenne ~m~ vérifie donc ~m^3>=1~, d'où ~m>=1~. Leur somme ~3m~ est supérieure ou égale à ~3~.

      Il y a égalité si et seulement si ~m=1~, donc si et seulement si $P=m^3$. D'après la question 3), cela arrive quand $x^2=\dfrac{1}{x}$, c'est-à-dire ~x^3=1~, soit ~x=1~. **Le minimum est ~3~, atteint seulement en ~x=1~.**
