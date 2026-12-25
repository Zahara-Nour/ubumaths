On remplace le point $B$, qui bouge avec la droite, par le point $E$ : les vecteurs $\overrightarrow{MA}$ et $\overrightarrow{ME}$ s'expriment avec le centre $O$, et une identité remarquable fait disparaître la droite.

1. Avec ~R=5~, la puissance vaut ~13^2-5^2=144~ pour $MO=13$, puis ~5^2-5^2=0~ pour $MO=5$, et ~3^2-5^2=-16~ pour $MO=3$.

   $MO$ et $R$ sont positifs, donc $MO^2-R^2$ a le même signe que $MO-R$. La puissance est **positive** si $M$ est à l'extérieur du cercle, **nulle** si $M$ est sur le cercle, **négative** si $M$ est à l'intérieur.

2. **Première étape.** Si $B$ est en $E$, alors $\overrightarrow{MB}=\overrightarrow{ME}$ et l'égalité $\overrightarrow{MA}\cdot\overrightarrow{MB}=\overrightarrow{MA}\cdot\overrightarrow{ME}$ est évidente.

   Sinon, $B$ est un point du cercle de diamètre $[AE]$, distinct de $A$ et de $E$ : l'angle $\widehat{ABE}$ est droit. Le vecteur $\overrightarrow{BE}$ est donc orthogonal à $\overrightarrow{BA}$, et aussi à $\overrightarrow{MA}$, car $M$ est sur la droite $(AB)$. Donc :

   $$\begin{align*} \overrightarrow{MA}\cdot\overrightarrow{ME} &= \overrightarrow{MA}\cdot\left(\overrightarrow{MB}+\overrightarrow{BE}\right) \\ &= \overrightarrow{MA}\cdot\overrightarrow{MB}+0 \end{align*}$$

   **Deuxième étape.** $O$ est le milieu de $[AE]$, donc $\overrightarrow{OE}=-\overrightarrow{OA}$. Avec la relation de Chasles, $\overrightarrow{MA}=\overrightarrow{MO}+\overrightarrow{OA}$ et $\overrightarrow{ME}=\overrightarrow{MO}-\overrightarrow{OA}$. Ainsi :

   $$\begin{align*} \overrightarrow{MA}\cdot\overrightarrow{MB} &= \left(\overrightarrow{MO}+\overrightarrow{OA}\right)\cdot\left(\overrightarrow{MO}-\overrightarrow{OA}\right) \\ &= MO^2-OA^2 \\ &= MO^2-R^2 \end{align*}$$

   **Le résultat ne dépend pas de la droite choisie.**

3. **Deux droites.** $M$ n'est pas sur le cercle : $\overrightarrow{MA}$ et $\overrightarrow{MB}$ sont colinéaires et non nuls. Si $M$ est à l'extérieur, leur produit scalaire est positif : ils ont le même sens et $MA\times MB=MO^2-R^2$. Si $M$ est à l'intérieur, il est négatif : ils sont de sens contraires, $M$ est entre $A$ et $B$, et $MA\times MB=R^2-MO^2$.

   Le même calcul avec l'autre droite donne la même valeur pour $MC\times MD$. Donc **$MA\times MB=MC\times MD$** dans les deux cas.

   **Tangente.** Le triangle $MTO$ est rectangle en $T$ et $OT=R$. D'après le théorème de Pythagore, $MT^2=MO^2-R^2$. Comme $M$ est à l'extérieur, **$MT^2=MA\times MB$**.

   a. La puissance de $M$ vaut ~144~, donc $MT=12$ et $9\times MB=144$, d'où **$MB=16$**. Les vecteurs $\overrightarrow{MA}$ et $\overrightarrow{MB}$ ont le même sens, donc $AB=16-9=7$.

      Soit $H$ le milieu de $[AB]$. Comme $OA=OB$, la droite $(OH)$ est la médiatrice de $[AB]$ : la distance cherchée est $OH$. Le triangle $OHA$ est rectangle en $H$, donc :

      $$OH=\sqrt{5^2-3.5^2}=\dfrac{\sqrt{51}}{2}\approx3.57$$

   b. La puissance de $M$ vaut ~-16~ et $M$ est à l'intérieur, donc $2\times MB=16$ et **$MB=8$**. Ici $M$ est entre $A$ et $B$, donc $AB=2+8=10=2R$ : **la corde $[AB]$ est un diamètre**.

4. Dans le plan qui contient $M$, $T$ et le centre $O$ de la Terre, on a un cercle de rayon $R$, et $MO=R+h$. D'après la question 3) :

   $$\begin{align*} MT^2 &= (R+h)^2-R^2 \\ &= 2Rh+h^2 \\ &= h(2R+h) \end{align*}$$

   Donc **$MT=\sqrt{h(2R+h)}$**.

   Phare : $h=0.05$ km et $MT=\sqrt{0.05\times12740.05}\approx25.2$, soit environ **~25.2~ km**.

   Sommet : $h=3$ km et $MT=\sqrt{3\times12743}\approx195.5$, soit environ **~195.5~ km**.
