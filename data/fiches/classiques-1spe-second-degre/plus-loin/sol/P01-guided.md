Une seule règle nouvelle suffit : remplacer $i^2$ par ~-1~. Tout le reste est du calcul littéral ordinaire.

1.
   a. On regroupe les termes sans $i$, puis les termes en $i$ :

      $$(2+i)+(3-4i)=5-3i$$

   b. On développe, puis on remplace $i^2$ par ~-1~ :

      $$\begin{align*} (2+i)(3-4i) &= 6-8i+3i-4i^2 \\ &= 6-5i+4 \\ &= 10-5i \end{align*}$$

   c. Avec l'identité $(A+B)^2=A^2+2AB+B^2$ :

      $$(1+i)^2=1+2i+i^2=2i$$

      C'est la forme $a+ib$ avec ~a=0~ et ~b=2~.

   d. Avec l'identité $(A+B)(A-B)=A^2-B^2$ :

      $$(2+3i)(2-3i)=4-9i^2=4+9=13$$

      C'est la forme $a+ib$ avec ~a=13~ et ~b=0~ : le produit est un nombre réel.

2.
   a. On élève chaque facteur au carré :

      $$\left(i\sqrt{60}\right)^2=i^2\times60=-60$$

      Le nombre négatif ~-60~, le discriminant du problème de Cardan, est donc le **carré d'un nombre complexe**.

   b. Dans la somme, les termes en $i$ se compensent :

      $$\left(5+i\sqrt{15}\right)+\left(5-i\sqrt{15}\right)=10$$

      Le produit est de la forme $(A+B)(A-B)$ :

      $$\begin{align*} \left(5+i\sqrt{15}\right)\left(5-i\sqrt{15}\right) &= 5^2-\left(i\sqrt{15}\right)^2 \\ &= 25-(-15) \\ &= 40 \end{align*}$$

      **Les deux nombres $5+i\sqrt{15}$ et $5-i\sqrt{15}$ répondent au problème de Cardan.** Ils ne sont pas réels, ce qui explique qu'on ne trouvait rien parmi les réels.

3.
   a. Comme $-\Delta$ est positif, le carré de $\sqrt{-\Delta}$ est $-\Delta$. Donc :

      $$\left(i\sqrt{-\Delta}\right)^2=i^2\times(-\Delta)=-1\times(-\Delta)=\Delta$$

      On divise par $4a^2=(2a)^2$ :

      $$\left(\dfrac{i\sqrt{-\Delta}}{2a}\right)^2=\dfrac{\left(i\sqrt{-\Delta}\right)^2}{(2a)^2}=\dfrac{\Delta}{4a^2}$$

   b. La forme canonique devient une différence de deux carrés, avec $A=x+\dfrac{b}{2a}$ et $B=\dfrac{i\sqrt{-\Delta}}{2a}$ :

      $$\begin{align*} ax^2+bx+c &= a\left(A^2-B^2\right) \\ &= a(A-B)(A+B) \end{align*}$$

      On remplace ~A~ et ~B~ :

      $$\begin{align*} A-B &= x-\dfrac{-b+i\sqrt{-\Delta}}{2a} \\ A+B &= x-\dfrac{-b-i\sqrt{-\Delta}}{2a} \end{align*}$$

      Le réel ~a~ n'est pas nul. Le produit $a(A-B)(A+B)$ est donc nul seulement si $A-B=0$ ou $A+B=0$. **L'équation a deux solutions complexes :**

      $$\dfrac{-b-i\sqrt{-\Delta}}{2a} \text{ et } \dfrac{-b+i\sqrt{-\Delta}}{2a}$$

      Ce sont les formules du cas $\Delta>0$, où $\sqrt{\Delta}$ est remplacé par $i\sqrt{-\Delta}$.

   c. Ici ~a=1~, ~b=-4~ et ~c=13~. Le discriminant vaut $\Delta=(-4)^2-4\times1\times13=-36$. Il est strictement négatif et $\sqrt{-\Delta}=\sqrt{36}=6$. Les solutions sont :

      $$\begin{align*} \dfrac{4-6i}{2} &= 2-3i \\ \dfrac{4+6i}{2} &= 2+3i \end{align*}$$

      **Les solutions sont $2-3i$ et $2+3i$.** On vérifie la seconde. D'abord $(2+3i)^2=4+12i+9i^2=-5+12i$, puis :

      $$\begin{align*} &(2+3i)^2-4(2+3i)+13 \\ &= -5+12i-8-12i+13 \\ &= 0 \end{align*}$$

4.
   a. Pour ~x=4~, le membre de gauche vaut ~4^3=64~ et le membre de droite vaut ~15*4+4=64~. Ils sont égaux, donc **~4~ est une solution**.

      La formule, elle, fait intervenir le nombre $i$ : à première vue, elle ne semble pas donner le nombre ~4~.

   b. On calcule d'abord le carré, puis on multiplie par $2+i$ :

      $$\begin{align*} (2+i)^2 &= 4+4i+i^2=3+4i \\ (2+i)^3 &= (3+4i)(2+i) \\ &= 6+3i+8i+4i^2 \\ &= 2+11i \end{align*}$$

      De même :

      $$\begin{align*} (2-i)^2 &= 4-4i+i^2=3-4i \\ (2-i)^3 &= (3-4i)(2-i) \\ &= 6-3i-8i+4i^2 \\ &= 2-11i \end{align*}$$

   c. Le nombre $2+i$ a pour cube $2+11i$, et le nombre $2-i$ a pour cube $2-11i$. La formule donne donc :

      $$x=(2+i)+(2-i)=4$$

      **On retrouve la solution ~4~.** Ce qui surprend : le calcul passe par des nombres qui ne sont pas réels, puis les termes en $i$ se compensent et le résultat est un nombre réel. Un détour par $i$ mène à une solution réelle.

   d. On développe le membre de droite :

      $$\begin{align*} &(x-4)(x^2+4x+1) \\ &= x^3+4x^2+x-4x^2-16x-4 \\ &= x^3-15x-4 \end{align*}$$

      L'équation ~x^3=15x+4~ s'écrit donc $(x-4)(x^2+4x+1)=0$, c'est-à-dire ~x=4~ ou ~x^2+4x+1=0~.

      Le discriminant de ~x^2+4x+1~ vaut $\Delta=4^2-4\times1\times1=12$. Il est strictement positif et $\sqrt{12}=2\sqrt{3}$. Les deux solutions sont :

      $$\begin{align*} \dfrac{-4-2\sqrt{3}}{2} &= -2-\sqrt{3}\approx-3.73 \\ \dfrac{-4+2\sqrt{3}}{2} &= -2+\sqrt{3}\approx-0.27 \end{align*}$$

      **L'équation de Bombelli a trois solutions réelles : $4$, $-2-\sqrt{3}$ et $-2+\sqrt{3}$.**
