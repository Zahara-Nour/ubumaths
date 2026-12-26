En 1545, Cardan publie une formule qui donne une solution de certaines équations du troisième degré. L'idée est de se ramener à une équation du second degré. On retrouve ici cette formule, puis on découvre sa limite.

Source : J. Cardan, Ars magna, 1545.

**Outil 1 : la racine cubique (admis)**

- Pour tout réel ~A~, il existe un seul réel dont le cube est ~A~. On l'appelle la **racine cubique** de ~A~ et on le note $\sqrt[3]{A}$. Donc $\left(\sqrt[3]{A}\right)^3=A$ et, si $B^3=A$, alors $B=\sqrt[3]{A}$.
- Contrairement à la racine carrée, elle existe aussi pour un nombre négatif. Par exemple, $\sqrt[3]{8}=2$ car ~2^3=8~, et $\sqrt[3]{-27}=-3$ car ~(-3)^3=-27~. La calculatrice a une touche ou un menu pour la racine cubique.
- Pour tous réels ~A~ et ~B~, $\sqrt[3]{A}\times\sqrt[3]{B}=\sqrt[3]{AB}$. Par exemple, $\sqrt[3]{2}\times\sqrt[3]{4}=\sqrt[3]{8}=2$. En revanche, il n'y a pas de règle de ce genre pour une somme.

**Outil 2 : somme et produit (rappel)**

Si deux réels ont pour somme ~S~ et pour produit ~R~, ce sont les solutions de l'équation ~X^2-SX+R=0~. Réciproquement, si cette équation a deux solutions réelles, leur somme est ~S~ et leur produit est ~R~.

1. L'idée de départ. Soit ~u~ et ~v~ deux réels.
   a. En écrivant $(u+v)^3=(u+v)^2\times(u+v)$, vérifier que :

      $$(u+v)^3=u^3+v^3+3uv(u+v)$$

   b. Soit ~p~ et ~q~ deux réels. On suppose que ~3uv=-p~ et ~u^3+v^3=-q~. Démontrer que le nombre ~x=u+v~ est une solution de l'équation ~x^3+px+q=0~.
2. Un premier exemple : ~x^3+6x-20=0~.
   a. Donner ~p~ et ~q~. Quelles valeurs de ~uv~ et de ~u^3+v^3~ cherche-t-on ? En déduire la valeur de ~u^3*v^3~.
   b. En déduire que ~u^3~ et ~v^3~ sont les solutions de l'équation ~X^2-20X-8=0~, puis résoudre cette équation.
   c. On pose $u=\sqrt[3]{10+6\sqrt{3}}$ et $v=\sqrt[3]{10-6\sqrt{3}}$. Calculer ~u^3+v^3~, puis ~uv~ avec la règle du produit. En déduire que le nombre suivant est une solution de l'équation ~x^3+6x-20=0~ :

      $$x=\sqrt[3]{10+6\sqrt{3}}+\sqrt[3]{10-6\sqrt{3}}$$

3. Une écriture plus simple.
   a. Calculer $\left(1+\sqrt{3}\right)^2$, puis $\left(1+\sqrt{3}\right)^3$. Calculer de même $\left(1-\sqrt{3}\right)^3$. En déduire une écriture très simple de la solution trouvée à la question 2) c).
   b. Vérifier que $x^3+6x-20=(x-2)(x^2+2x+10)$ pour tout réel ~x~. L'équation a-t-elle d'autres solutions réelles ?
4. Une solution difficile à deviner. On considère l'équation ~x^3+3x-2=0~.
   a. En suivant les étapes de la question 2), trouver une solution de cette équation.
   b. Donner une valeur approchée de cette solution à $0.001$ près. Contrôler le résultat à la calculatrice.
5. Se débarrasser du carré. La méthode ne s'applique pas directement à l'équation ~x^3+3x^2+9x-13=0~, à cause du terme ~3x^2~. On pose ~x=y-1~.
   a. Développer ~(y-1)^3~, en utilisant l'égalité de la question 1) a) avec ~u=y~ et ~v=-1~. Démontrer que ~y~ est une solution de l'équation ~y^3+6y-20=0~.
   b. En déduire la seule solution réelle de l'équation ~x^3+3x^2+9x-13=0~, puis la vérifier.
6. La limite de la méthode. On considère l'équation ~x^3-15x-4=0~.
   a. Quelle équation du second degré les nombres ~u^3~ et ~v^3~ devraient-ils vérifier ? A-t-elle des solutions réelles ?
   b. Vérifier que ~4~ est pourtant une solution de l'équation ~x^3-15x-4=0~. Que peut-on en conclure sur la méthode ?

Pour sortir de cette impasse, il faut calculer avec un nombre dont le carré est négatif : c'est le sujet de l'exercice « Bombelli et le nombre i ».
