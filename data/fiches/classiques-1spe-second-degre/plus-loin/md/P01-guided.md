Au XVIe siècle, l'Italien Cardan cherche deux nombres de somme ~10~ et de produit ~40~. Ce seraient les solutions de l'équation ~x^2-10x+40=0~, dont le discriminant vaut ~-60~ : aucun nombre réel ne convient. Un autre Italien, Bombelli, dont l'*Algèbre* paraît en 1572, ose calculer avec un nombre dont le carré est ~-1~. On le note aujourd'hui $i$.

Sources : J. Cardan, Ars magna, 1545 ; R. Bombelli, L'Algebra, 1572.

**Les règles de calcul (admises)**

- Il existe un ensemble de nombres, les **nombres complexes**, qui contient tous les nombres réels et un nombre $i$ tel que $i^2=-1$.
- Chaque nombre complexe s'écrit $a+ib$, où ~a~ et ~b~ sont des réels. Quand ~b=0~, c'est un nombre réel.
- On calcule comme avec les réels (développer, réduire, factoriser, utiliser les identités remarquables), en remplaçant $i^2$ par ~-1~ chaque fois qu'il apparaît.
- Comme pour les réels, un produit est nul seulement si l'un de ses facteurs est nul.
- La notation $\sqrt{A}$ reste réservée aux réels ~A~ positifs ou nuls.

**Trois exemples**

$$\begin{align*} (1+2i)+(4-i) &= 5+i \\ (3i)^2 &= 3^2\times i^2=-9 \\ (1+2i)(4-i) &= 4-i+8i-2i^2 \\ &= 4+7i+2 \\ &= 6+7i \end{align*}$$

Dans la dernière égalité, $-2i^2=-2\times(-1)=2$.

1. Écrire chaque nombre sous la forme $a+ib$, où ~a~ et ~b~ sont des réels.
   a. $(2+i)+(3-4i)$
   b. $(2+i)(3-4i)$
   c. $(1+i)^2$
   d. $(2+3i)(2-3i)$
2. Le problème de Cardan.
   a. Calculer $\left(i\sqrt{60}\right)^2$. Quel nombre négatif a-t-on écrit comme un carré ?
   b. Vérifier que les nombres $5+i\sqrt{15}$ et $5-i\sqrt{15}$ ont pour somme ~10~ et pour produit ~40~.
3. Le cas général. Soit ~a~, ~b~ et ~c~ trois réels, avec ~a~ non nul. On suppose que le discriminant $\Delta=b^2-4ac$ est strictement négatif. Le réel $-\Delta$ est alors strictement positif, donc $\sqrt{-\Delta}$ existe. On rappelle la forme canonique, valable aussi quand ~x~ est un nombre complexe :

   $$ax^2+bx+c=a\left(\left(x+\dfrac{b}{2a}\right)^2-\dfrac{\Delta}{4a^2}\right)$$

   a. Calculer $\left(i\sqrt{-\Delta}\right)^2$. En déduire que :

      $$\dfrac{\Delta}{4a^2}=\left(\dfrac{i\sqrt{-\Delta}}{2a}\right)^2$$

   b. Avec l'identité $A^2-B^2=(A-B)(A+B)$, factoriser $ax^2+bx+c$. En déduire que l'équation $ax^2+bx+c=0$ a deux solutions complexes :

      $$\dfrac{-b-i\sqrt{-\Delta}}{2a} \text{ et } \dfrac{-b+i\sqrt{-\Delta}}{2a}$$

   c. Résoudre l'équation ~x^2-4x+13=0~ dans l'ensemble des nombres complexes. Vérifier l'une des solutions en remplaçant ~x~ par sa valeur.
4. L'équation de Bombelli. Bombelli étudie l'équation ~x^3=15x+4~. Une formule connue à son époque, **admise** ici, donne une solution en ajoutant deux nombres bien choisis : l'un a pour cube $2+11i$, l'autre a pour cube $2-11i$. On écrit :

   $$x=\sqrt[3]{2+11i}+\sqrt[3]{2-11i}$$

   On lit : « un nombre dont le cube est $2+11i$, plus un nombre dont le cube est $2-11i$ ».
   a. Vérifier que ~4~ est une solution de l'équation. La formule semble-t-elle donner ce nombre ?
   b. Calculer $(2+i)^2$, puis $(2+i)^3=(2+i)^2\times(2+i)$. Calculer de même $(2-i)^3$.
   c. Quel nombre la formule donne-t-elle avec les deux nombres trouvés à la question b) ? Qu'y a-t-il de surprenant ?
   d. Vérifier que $x^3-15x-4=(x-4)(x^2+4x+1)$ pour tout réel ~x~. En déduire toutes les solutions réelles de l'équation de Bombelli.
