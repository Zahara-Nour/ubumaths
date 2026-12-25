On remplace le point $B$, qui bouge avec la droite, par le point $E$ : les vecteurs $\overrightarrow{MA}$ et $\overrightarrow{ME}$ s'expriment avec le centre $O$, et une identité remarquable fait disparaître la droite.

1.
   a. Pour $MO=13$ : ~13^2-5^2=144~. Pour $MO=5$ : ~5^2-5^2=0~. Pour $MO=3$ : ~3^2-5^2=-16~.

   b. $MO$ et $R$ sont positifs, donc $MO^2-R^2$ a le même signe que $MO-R$. La puissance est **positive** si $M$ est à l'extérieur ($MO>R$), **nulle** si $M$ est sur le cercle ($MO=R$) et **négative** si $M$ est à l'intérieur ($MO<R$).

2.
   a. $[AE]$ est un diamètre du cercle et $B$ est un point du cercle, distinct de $A$ et de $E$. L'angle $\widehat{ABE}$ est donc droit, et $\overrightarrow{BA}\cdot\overrightarrow{BE}=0$.

      Les points $M$, $A$ et $B$ sont alignés et $\overrightarrow{BA}\neq\vec{0}$ : il existe un nombre ~k~ tel que $\overrightarrow{MA}=k\,\overrightarrow{BA}$. Donc :

      $$\overrightarrow{MA}\cdot\overrightarrow{BE}=k\left(\overrightarrow{BA}\cdot\overrightarrow{BE}\right)=0$$

   b. On développe, puis on utilise la question précédente :

      $$\begin{align*} \overrightarrow{MA}\cdot\overrightarrow{ME} &= \overrightarrow{MA}\cdot\left(\overrightarrow{MB}+\overrightarrow{BE}\right) \\ &= \overrightarrow{MA}\cdot\overrightarrow{MB}+\overrightarrow{MA}\cdot\overrightarrow{BE} \\ &= \overrightarrow{MA}\cdot\overrightarrow{MB} \end{align*}$$

      Autrement dit, $B$ est le projeté orthogonal de $E$ sur la droite $(AB)$.

   c. Si $B$ est en $E$, alors $\overrightarrow{MB}=\overrightarrow{ME}$ : l'égalité est **évidente**. Dans ce cas, $[AB]$ est un diamètre : la droite $(AB)$ passe par le centre $O$.

   d. D'après la relation de Chasles, $\overrightarrow{MA}=\overrightarrow{MO}+\overrightarrow{OA}$ et $\overrightarrow{ME}=\overrightarrow{MO}+\overrightarrow{OE}$. Comme $O$ est le milieu de $[AE]$, $\overrightarrow{OE}=-\overrightarrow{OA}$, donc $\overrightarrow{ME}=\overrightarrow{MO}-\overrightarrow{OA}$. Ainsi :

      $$\begin{align*} \overrightarrow{MA}\cdot\overrightarrow{MB} &= \overrightarrow{MA}\cdot\overrightarrow{ME} \\ &= \left(\overrightarrow{MO}+\overrightarrow{OA}\right)\cdot\left(\overrightarrow{MO}-\overrightarrow{OA}\right) \\ &= MO^2-OA^2 \\ &= MO^2-R^2 \end{align*}$$

      Le résultat ne contient plus ni $A$ ni $B$ : **il est le même pour toutes les droites passant par $M$ qui coupent le cercle en deux points**.

3.
   a. $M$ n'est pas sur le cercle, donc $\overrightarrow{MA}$ et $\overrightarrow{MB}$ ne sont pas nuls ; ils sont colinéaires.

      Si $M$ est à l'extérieur, leur produit scalaire est positif : ils ont **le même sens**. Si $M$ est à l'intérieur, il est négatif : ils sont **de sens contraires**, et $M$ est entre $A$ et $B$.

   b. D'après le rappel, $\overrightarrow{MA}\cdot\overrightarrow{MB}$ vaut $MA\times MB$ à l'extérieur et $-MA\times MB$ à l'intérieur. Donc :

      $$\begin{align*} MA\times MB &= MO^2-R^2 \text{ (extérieur)} \\ MA\times MB &= R^2-MO^2 \text{ (intérieur)} \end{align*}$$

      Le même calcul avec la deuxième droite donne la même valeur pour $MC\times MD$. Dans les deux cas, **$MA\times MB=MC\times MD$**.

   c. Le triangle $MTO$ est rectangle en $T$. D'après le théorème de Pythagore, $MO^2=MT^2+OT^2$, avec $OT=R$. Donc **$MT^2=MO^2-R^2$** : c'est la puissance de $M$. Or $M$ est à l'extérieur, donc $MA\times MB=MO^2-R^2$ aussi, et **$MT^2=MA\times MB$**.

4.
   a. La puissance de $M$ vaut ~144~. Donc $MT=\sqrt{144}=12$.

      De plus $9\times MB=144$, donc **$MB=16$**. Comme $M$ est à l'extérieur, $\overrightarrow{MA}$ et $\overrightarrow{MB}$ ont le même sens, et $AB=16-9=7$.

      Soit $H$ le milieu de $[AB]$. Comme $OA=OB$, la droite $(OH)$ est la médiatrice de $[AB]$ : la distance de $O$ à la droite est $OH$. Dans le triangle $OHA$, rectangle en $H$ :

      $$\begin{align*} OH^2 &= OA^2-AH^2 \\ &= 5^2-3.5^2=12.75 \end{align*}$$

      Donc $OH=\sqrt{12.75}=\dfrac{\sqrt{51}}{2}$, soit environ **~3.57~**.

   b. La puissance de $M$ vaut ~-16~ et $M$ est à l'intérieur, donc $2\times MB=16$ et **$MB=8$**. Cette fois, $M$ est entre $A$ et $B$, donc $AB=2+8=10$. C'est le double du rayon : **la corde $[AB]$ est un diamètre**.

5.
   a. On coupe la Terre par le plan qui contient $M$, $T$ et le centre $O$ : on obtient un cercle de rayon $R$, et $MO=R+h$. D'après la question 3) c) :

      $$\begin{align*} MT^2 &= (R+h)^2-R^2 \\ &= 2Rh+h^2 \\ &= h(2R+h) \end{align*}$$

      Comme $MT>0$, **$MT=\sqrt{h(2R+h)}$**.

   b. Pour le phare, $h=0.05$ km : $MT=\sqrt{0.05\times12740.05}\approx25.2$. Du haut du phare, on voit jusqu'à environ **~25.2~ km**.

      Pour le sommet, $h=3$ km : $MT=\sqrt{3\times12743}\approx195.5$. Du sommet, on voit jusqu'à environ **~195.5~ km**.
