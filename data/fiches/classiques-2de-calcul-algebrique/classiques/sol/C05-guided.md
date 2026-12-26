L'idée est d'étudier le signe de la différence ~A-G~ : c'est la moitié d'un carré, donc elle n'est jamais négative.

1.
   a. On calcule :

      | $a$ | $b$ | $A$ | $G$ |
      | --- | --- | --- | --- |
      | $2$ | $8$ | $5$ | $\sqrt{16}=4$ |
      | $4$ | $9$ | $6.5$ | $\sqrt{36}=6$ |
      | $5$ | $5$ | $5$ | $\sqrt{25}=5$ |

      **On conjecture que la moyenne géométrique ne dépasse jamais la moyenne arithmétique**, et qu'elles sont égales quand les deux nombres sont égaux.

   b. Le périmètre du rectangle est ~2(a+b)~. Celui du carré de côté ~A~ est $4\times\dfrac{a+b}{2}=2(a+b)$ : c'est le même.

      L'aire du rectangle est ~ab~. Celle du carré de côté ~G~ est $(\sqrt{ab})^2=ab$, car $ab>0$ : c'est la même.

2.
   a. Comme ~a~ et ~b~ sont positifs, $(\sqrt{a})^2=a$, $(\sqrt{b})^2=b$ et $\sqrt{a}\times\sqrt{b}=\sqrt{ab}$. Donc :

      $$(\sqrt{a}-\sqrt{b})^2=a-2\sqrt{ab}+b$$

   b. On met ~A-G~ sur le même dénominateur :

      $$\begin{align*} A-G &= \dfrac{a+b}{2}-\sqrt{ab} \\ &= \dfrac{a+b-2\sqrt{ab}}{2} \\ &= \dfrac{(\sqrt{a}-\sqrt{b})^2}{2} \end{align*}$$

   c. Un carré est toujours positif ou nul, donc $A-G\geqslant0$ : $G\leqslant A$.

      On a ~A=G~ exactement quand $(\sqrt{a}-\sqrt{b})^2=0$, c'est-à-dire quand $\sqrt{a}=\sqrt{b}$. Il y a égalité si et seulement si ~a=b~.

3.
   a. On note ~a~ et ~b~ les côtés du rectangle, en cm. Ici ~ab=36~, donc $G=\sqrt{36}=6$. D'après la question 2), $A\geqslant6$. Le périmètre est ~2(a+b)=4A~, donc il est d'au moins ~24~ cm.

      Il vaut ~24~ cm quand ~A=G~, donc quand ~a=b~. C'est le carré de côté ~6~ cm, et lui seul.

   b. Ici ~2(a+b)=40~, donc ~a+b=20~ et ~A=10~. D'après la question 2), $G\leqslant10$. Comme ~G~ est positif, $G^2\leqslant100$. Or l'aire est ~ab=G^2~. La plus grande aire possible est ~100~ cm². Elle est atteinte seulement par le carré de côté ~10~ cm.

4.
   a. Le diamètre $[BC]$ mesure ~a+b~. Le segment $[OM]$ est un rayon, donc $OM=\dfrac{a+b}{2}=A$.

      Le segment $[OB]$ est aussi un rayon. Comme ~a>b~, le point $O$ est entre $B$ et $H$, donc :

      $$\begin{align*} OH &= BH-BO \\ &= a-\dfrac{a+b}{2} \\ &= \dfrac{a-b}{2} \end{align*}$$

   b. Le triangle $OHM$ est rectangle en $H$. D'après le théorème de Pythagore :

      $$\begin{align*} MH^2 &= OM^2-OH^2 \\ &= \dfrac{(a+b)^2}{4}-\dfrac{(a-b)^2}{4} \\ &= \dfrac{4ab}{4} \\ &= ab \end{align*}$$

      En effet, ~(a+b)^2-(a-b)^2=4ab~, car les termes ~a^2~ et ~b^2~ se simplifient. Une longueur est positive, donc $MH=\sqrt{ab}=G$.

   c. Le plus grand côté d'un triangle rectangle est l'hypoténuse, ici $[OM]$. Donc $MH<OM$, c'est-à-dire ~G<A~ quand ~a>b~.

      Si ~a=b~, alors $H$ est en $O$. Le segment $[MH]$ est lui-même un rayon, et ~G=A~. On retrouve $G\leqslant A$, avec égalité quand ~a=b~. Si ~a<b~, on échange les rôles de ~a~ et de ~b~.

5.
   a. On met tout sur le même dénominateur ~x~, qui n'est pas nul :

      $$\begin{align*} x+\dfrac{1}{x}-2 &= \dfrac{x^2+1-2x}{x} \\ &= \dfrac{(x-1)^2}{x} \end{align*}$$

   b. Le numérateur est un carré, donc il est positif ou nul. Le dénominateur ~x~ est strictement positif. Le quotient est donc positif ou nul : $x+\dfrac{1}{x}\geqslant2$.

      Il y a égalité quand ~(x-1)^2=0~, donc seulement pour ~x=1~.

   c. Pour ~a=x~ et $b=\dfrac{1}{x}$, on a $ab=1$, donc ~G=1~. L'inégalité $A\geqslant G$ s'écrit :

      $$\dfrac{1}{2}\left(x+\dfrac{1}{x}\right)\geqslant1$$

      En multipliant par ~2~, on retrouve $x+\dfrac{1}{x}\geqslant2$.

      Pour ~x=-1~, on trouve ~-1-1=-2~, qui est plus petit que ~2~ : **l'inégalité est fausse**. Les deux moyennes demandent des nombres strictement positifs.

6.
   a. Quand l'objet est à gauche, ~m*p=1.6*q~. Quand l'objet est à droite, ~2.5*p=m*q~.
   b. On écrit la seconde égalité dans l'autre sens, ~m*q=2.5*p~, puis on multiplie membre à membre :

      $$\begin{align*} m\times p\times m\times q &= 1.6\times q\times2.5\times p \\ m^2\times pq &= 4\times pq \end{align*}$$

      Comme ~pq~ n'est pas nul, on divise par ~pq~ : ~m^2=4~. Une masse est positive, donc ~m=2~ kg. C'est la moyenne géométrique des deux pesées : $\sqrt{1.6\times2.5}=2$.

   c. La moyenne arithmétique est $\dfrac{1.6+2.5}{2}=2.05$ kg. Il ne trouve pas la bonne masse : il annonce ~50~ g de trop.

      Avec un autre objet, la masse est encore la moyenne géométrique des deux pesées, par le même calcul. De plus, les pesées valent $m\times\dfrac{p}{q}$ et $m\times\dfrac{q}{p}$. Comme $p\neq q$, l'une est plus grande que ~m~ et l'autre plus petite : elles sont différentes, donc ~G<A~. **La moyenne arithmétique est toujours trop grande.**
