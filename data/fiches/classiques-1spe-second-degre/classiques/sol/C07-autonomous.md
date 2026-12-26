Le réel ~m~ est un **paramètre** : on calcule comme avec un nombre connu, puis on discute selon ses valeurs.

1. Un point commun à toutes les paraboles est en particulier sur $P_0$ et $P_1$. L'équation $f_0(x)=f_1(x)$ s'écrit ~x^2+2=x^2-2x+3~ et a une seule solution, $x=\dfrac{1}{2}$. Il y a donc au plus un point commun, d'abscisse $\dfrac{1}{2}$.

   Réciproquement, pour tout réel ~m~ :

   $$f_m\left(\dfrac{1}{2}\right)=\dfrac{1}{4}-m+m+2=\dfrac{9}{4}$$

   Cette valeur ne dépend pas de ~m~. **Toutes les paraboles passent par** $A\left(\dfrac{1}{2}\,;\dfrac{9}{4}\right)$, **et c'est leur seul point commun.**

2. Le discriminant est :

   $$\begin{align*} \Delta_m &= (-2m)^2-4(m+2) \\ &= 4(m^2-m-2) \\ &= 4(m+1)(m-2) \end{align*}$$

   C'est un trinôme en ~m~, de racines ~-1~ et ~2~ et de coefficient dominant positif.

   - Si ~-1<m<2~, $\Delta_m<0$ : $f_m$ n'a **aucune racine réelle**.
   - Si ~m=-1~ ou ~m=2~, $\Delta_m=0$ : $f_m$ a **une seule racine**, égale à ~m~.
   - Si ~m< -1~ ou ~m>2~, $\Delta_m>0$ : $f_m$ a **deux racines distinctes**.

3. Quand elles existent, les racines ont pour somme ~2m~ et pour produit ~m+2~.
   a. Elles sont de signes contraires si et seulement si leur produit est strictement négatif, c'est-à-dire ~m< -2~. Dans ce cas ~m< -1~, donc il y a bien deux racines. **La condition est ~m< -2~.**
   b. Deux racines distinctes existent si et seulement si ~m< -1~ ou ~m>2~. Elles sont strictement positives si et seulement si leur somme et leur produit le sont : ~2m>0~ et ~m+2>0~, soit ~m>0~. **La condition est ~m>2~.**

4. L'abscisse du sommet de $P_m$ est $-\dfrac{-2m}{2}=m$ et son ordonnée est $f_m(m)=-m^2+m+2$. Les sommets sont donc les points de coordonnées $(m\,;-m^2+m+2)$. Quand ~m~ parcourt tous les réels, on obtient tous les points de la parabole $\mathcal{Q}$ : **l'ensemble des sommets est la parabole d'équation ~y=-x^2+x+2~.**

   Cette parabole est tournée vers le bas. Son point le plus haut est son sommet, d'abscisse $\dfrac{1}{2}$ et d'ordonnée $-\dfrac{1}{4}+\dfrac{1}{2}+2=\dfrac{9}{4}$. **Le sommet le plus haut est celui de $P_m$ pour** $m=\dfrac{1}{2}$ : c'est le point ~A~, commun à toutes les paraboles.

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
