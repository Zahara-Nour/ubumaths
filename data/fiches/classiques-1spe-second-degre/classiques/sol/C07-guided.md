Le réel ~m~ est un **paramètre** : on calcule comme avec un nombre connu, puis on discute selon ses valeurs.

1.
   a. Les quatre paraboles semblent passer par un même point, d'abscisse proche de ~0.5~. On conjecture que toutes les paraboles $P_m$ passent par ce point.
   b. On a $f_0(x)=x^2+2$ et $f_1(x)=x^2-2x+3$. L'équation $f_0(x)=f_1(x)$ équivaut à ~2=-2x+3~, donc à $x=\dfrac{1}{2}$. L'ordonnée est $f_0\left(\dfrac{1}{2}\right)=\dfrac{1}{4}+2=\dfrac{9}{4}$. **Le point commun à $P_0$ et $P_1$ est** $A\left(\dfrac{1}{2}\,;\dfrac{9}{4}\right)$.
   c. Pour tout réel ~m~ :

      $$\begin{align*} f_m\left(\dfrac{1}{2}\right) &= \dfrac{1}{4}-2m\times\dfrac{1}{2}+m+2 \\ &= \dfrac{1}{4}-m+m+2 \\ &= \dfrac{9}{4} \end{align*}$$

      Le résultat ne dépend pas de ~m~ : toutes les paraboles passent par ~A~. Un point commun à toutes les paraboles est en particulier sur $P_0$ et sur $P_1$ ; or celles-ci n'ont que le point ~A~ en commun. **Il n'y a donc pas d'autre point commun à toutes.**

2.
   a. Les coefficients sont ~1~, ~-2m~ et ~m+2~ :

      $$\begin{align*} \Delta_m &= (-2m)^2-4(m+2) \\ &= 4m^2-4m-8 \\ &= 4(m^2-m-2) \end{align*}$$

      Or ~(m+1)(m-2)=m^2-2m+m-2=m^2-m-2~. Donc $\Delta_m=4(m+1)(m-2)$.

   b. $\Delta_m$ est un trinôme en ~m~, de racines ~-1~ et ~2~ et de coefficient dominant positif. Il est strictement négatif entre ses racines et strictement positif à l'extérieur.

      - Si ~-1<m<2~, $f_m$ n'a **aucune racine réelle**.
      - Si ~m=-1~ ou ~m=2~, $f_m$ a **une seule racine**, $\dfrac{2m}{2}=m$ : c'est ~-1~ si ~m=-1~, et ~2~ si ~m=2~.
      - Si ~m< -1~ ou ~m>2~, $f_m$ a **deux racines distinctes**.

3. D'après la question 2), on a ~m< -1~ ou ~m>2~.
   a. La somme des racines est $-\dfrac{-2m}{1}=2m$ et leur produit est $\dfrac{m+2}{1}=m+2$.
   b. Deux nombres sont de signes contraires si et seulement si leur produit est strictement négatif : ~m+2<0~, soit ~m< -2~. On a alors bien ~m< -1~, donc deux racines distinctes. **Les racines sont de signes contraires si et seulement si ~m< -2~.**
   c. Deux nombres sont strictement positifs si et seulement si leur produit et leur somme sont strictement positifs. Il faut donc ~m+2>0~ et ~2m>0~, c'est-à-dire ~m>0~. Comme on a aussi ~m< -1~ ou ~m>2~, **les deux racines sont strictement positives si et seulement si ~m>2~.**

4.
   a. L'abscisse du sommet est $-\dfrac{-2m}{2}=m$. Son ordonnée est :

      $$f_m(m)=m^2-2m^2+m+2=-m^2+m+2$$

      Donc $S_m(m\,;-m^2+m+2)$.

   b. L'abscisse de $S_m$ est ~x=m~ et son ordonnée est ~y=-m^2+m+2=-x^2+x+2~. Tous les sommets sont sur la parabole $\mathcal{Q}$ **d'équation ~y=-x^2+x+2~**.

   c. Oui. Un point de $\mathcal{Q}$ d'abscisse ~a~ a pour ordonnée ~-a^2+a+2~ : c'est le sommet de $P_a$, la parabole obtenue pour ~m=a~.

   d. La parabole $\mathcal{Q}$ est tournée vers le bas : son point le plus haut est son sommet, d'abscisse $-\dfrac{1}{2\times(-1)}=\dfrac{1}{2}$ et d'ordonnée $-\dfrac{1}{4}+\dfrac{1}{2}+2=\dfrac{9}{4}$. **Le sommet $S_m$ est le plus haut pour** $m=\dfrac{1}{2}$. C'est alors le point ~A~, commun à toutes les paraboles.

      ```courbe
      x: -5 ; 7
      y: -5 ; 9
      grille: 1
      f(x) = x^2+4*x   gris
      g(x) = x^2+2   gris
      h(x) = x^2-2*x+3   gris
      k(x) = x^2-6*x+5   gris
      q(x) = -x^2+x+2   rouge   nom=\mathcal{Q}
      points: A(0.5 ; 2.25)
      taille: moyenne
      description: Les quatre paraboles de l'énoncé, en gris, et la parabole Q, en rouge, tournée vers le bas : elle passe par leurs sommets et son propre sommet est le point commun A.
      ```
