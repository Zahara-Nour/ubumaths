La courbe de l'exponentielle est au-dessus de sa tangente en ~0~. On applique cette inégalité à ~n~ nombres bien choisis, puis on multiplie : les exposants se compensent.

1.
   a. La fonction exponentielle est égale à sa dérivée seconde, et ~e^x>0~ pour tout réel ~x~ : **elle est convexe sur $\mathbb{R}$**. Comme ~e^0=1~, la tangente au point d'abscisse ~0~ a pour équation ~y=1*(x-0)+1~, c'est-à-dire **~y=1+x~**. La courbe d'une fonction convexe et dérivable est au-dessus de ses tangentes. Donc, pour tout réel ~x~, **~e^x>=1+x~**.
   b. On a ~f'(x)=e^x-1~. Donc ~f'(x)<0~ si ~x<0~, ~f'(0)=0~ et ~f'(x)>0~ si ~x>0~. **La fonction ~f~ est strictement décroissante sur $]-\infty\,;0]$ et strictement croissante sur $[0\,;+\infty[$.** Or ~f(0)=0~. Donc ~f(x)>0~ pour tout ~x~ non nul : **~e^x=1+x~ seulement pour ~x=0~**.

2.
   a. Les nombres $a_i$ sont strictement positifs, donc ~m>0~ et le quotient $\dfrac{a_i}{m}$ existe. On applique la question 1) a) au nombre $x_i$. Comme $1+x_i=\dfrac{a_i}{m}$, on obtient :

      $$e^{x_i}\geqslant\dfrac{a_i}{m}$$

   b. On regroupe les termes. La somme des ~n~ exposants est :

      $$\dfrac{a_1+a_2+\ldots+a_n}{m}-n$$

      Or $a_1+a_2+\ldots+a_n=nm$ par définition de la moyenne. La somme vaut donc $\dfrac{nm}{m}-n=n-n$, c'est-à-dire **~0~**.

   c. **Les deux membres de chaque inégalité sont strictement positifs** : une exponentielle est strictement positive, et $\dfrac{a_i}{m}>0$. On peut donc multiplier les inégalités membre à membre.

      À gauche, le produit des exponentielles est l'exponentielle de la somme des exposants : $e^0=1$. À droite, le produit des quotients $\dfrac{a_i}{m}$ est $\dfrac{P}{m^n}$. Donc $1\geqslant\dfrac{P}{m^n}$. Comme $m^n>0$, on obtient **$P\leqslant m^n$**.

   d. Si tous les nombres $a_i$ sont égaux à ~m~, leur produit est $P=m^n$.

      Réciproquement, on suppose que l'un des nombres, noté $a_k$, est différent de ~m~. Alors $x_k\neq0$ et, d'après la question 1) b), l'inégalité est stricte pour ce nombre :

      $$e^{x_k}>\dfrac{a_k}{m}$$

      On multiplie cette inégalité stricte par les autres. Comme tous les membres sont strictement positifs, le résultat est strict : $1>\dfrac{P}{m^n}$, donc $P<m^n$.

      **Ainsi, $P=m^n$ si et seulement si tous les nombres $a_i$ sont égaux à ~m~.**

3.
   a. La fonction $x\mapsto x^n$ est continue et strictement croissante sur $[0\,;+\infty[$. Elle vaut ~0~ en ~0~ et tend vers $+\infty$ en $+\infty$. Comme ~P>0~, d'après le théorème des valeurs intermédiaires (cas strictement monotone), l'équation $x^n=P$ a une unique solution ~g~ dans $[0\,;+\infty[$. Cette solution n'est pas nulle, car $0^n=0$ et ~P>0~. **Il existe donc un unique ~g>0~ tel que $g^n=P$.**
   b. D'après la question 2) c), $g^n\leqslant m^n$. Si on avait ~g>m~, la stricte croissance de $x\mapsto x^n$ sur $[0\,;+\infty[$ donnerait $g^n>m^n$, ce qui est faux. Donc **~g<=m~** : la moyenne géométrique ne dépasse jamais la moyenne.
   c. On a $m=\dfrac{1+4+16}{3}=7$. De plus, ~P=1*4*16=64=4^3~. Donc **~m=7~ et ~g=4~**.

4.
   a. On note ~u~, ~v~ et ~w~ les longueurs des arêtes, en cm. Chacune apparaît quatre fois, donc ~4(u+v+w)=48~ et ~u+v+w=12~. La moyenne des trois longueurs est ~4~. D'après la question 2) c), leur produit vérifie ~u v w<=4^3~. Le volume est donc au plus **~64~ cm³**. D'après la question 2) d), il vaut ~64~ cm³ si et seulement si ~u=v=w=4~ : **seulement pour le cube d'arête ~4~ cm**.
   b. L'aire totale est ~2(u v+v w+w u)=24~, donc ~u v+v w+w u=12~. De plus, ~V=u v w~, donc :

      $$V^2=(uv)\times(vw)\times(wu)$$

      La moyenne des trois nombres strictement positifs ~u v~, ~v w~ et ~w u~ est ~4~. Donc ~V^2<=4^3~, c'est-à-dire ~V^2<=64~. Comme ~V>0~, on a ~V<=8~ : le volume est au plus **~8~ cm³**.

      Il y a égalité si et seulement si ~u v=v w=w u=4~. De ~u v=v w~, on tire ~u=w~ ; de ~v w=w u~, on tire ~v=u~. Alors ~u^2=4~, donc ~u=v=w=2~. **Le maximum est atteint seulement pour le cube d'arête ~2~ cm.**

   c. La moyenne des trois taux est **nulle**, car ~30-10-20=0~. Le coefficient multiplicateur global est ~1.3*0.9*0.8=0.936~, et ~0.936-1=-0.064~ : le prix a **baissé de ~6.4~ %**.

      Cas général. On note $t_1$, …, $t_n$ les taux, sous forme décimale. Les coefficients multiplicateurs sont $1+t_1$, …, $1+t_n$. Ils sont strictement positifs. La moyenne des taux est nulle, donc la moyenne des coefficients est ~1~. D'après la question 2) c), leur produit est inférieur ou égal à $1^n=1$. D'après la question 2) d), il est égal à ~1~ seulement si tous les coefficients valent ~1~, c'est-à-dire si tous les taux sont nuls. Ce cas est exclu. **Le coefficient global est donc strictement inférieur à ~1~ : le prix baisse.**

   d. Pour ~x>0~, $x^2+\dfrac{2}{x}$ est la somme des trois nombres strictement positifs $x^2$, $\dfrac{1}{x}$ et $\dfrac{1}{x}$. Leur produit est :

      $$P=x^2\times\dfrac{1}{x}\times\dfrac{1}{x}=1$$

      Leur moyenne ~m~ vérifie donc ~m^3>=1~, d'où ~m>=1~. Leur somme est ~3m~, donc $x^2+\dfrac{2}{x}\geqslant3$.

      Il y a égalité si et seulement si ~m=1~, donc si et seulement si $P=m^3$. D'après la question 2) d), cela arrive quand $x^2=\dfrac{1}{x}$, c'est-à-dire ~x^3=1~, soit ~x=1~. On vérifie : ~1^2+2/1=3~. **Le minimum est ~3~, atteint seulement en ~x=1~.**
