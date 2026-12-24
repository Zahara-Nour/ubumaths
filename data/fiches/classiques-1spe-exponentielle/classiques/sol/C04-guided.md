Une seule idée sert partout : on fabrique une fonction dont la dérivée est nulle. Elle est donc constante, et on trouve sa valeur en ~x=0~.

1.
   a. $h(0)=\exp(0)\exp(0)=1\times1=1$. La fonction ~h~ est un produit de fonctions dérivables. Pour tout réel ~x~ :

      $$\begin{align*} h'(x) &= \exp(x)\exp(-x)+\exp(x)\times(-\exp(-x)) \\ &= 0 \end{align*}$$

   b. La dérivée de ~h~ est nulle sur $\mathbb{R}$, donc ~h~ est constante. Comme ~h(0)=1~, on a **~h(x)=1~ pour tout réel ~x~**.

   c. Pour tout réel ~x~, $\exp(x)\exp(-x)=1$. Un produit égal à ~1~ n'a aucun facteur nul, donc **$\exp(x)$ n'est jamais nul**. On peut alors diviser par $\exp(x)$ : **$\exp(-x)=\dfrac{1}{\exp(x)}$**.

2.
   a. D'après la question 1) c), le dénominateur $\exp(x)$ ne s'annule jamais : ~q~ est définie et dérivable sur $\mathbb{R}$. Avec la dérivée d'un quotient, puis ~f'(x)=f(x)~ :

      $$\begin{align*} q'(x) &= \dfrac{f'(x)\exp(x)-f(x)\exp(x)}{(\exp(x))^2} \\ &= \dfrac{f(x)\exp(x)-f(x)\exp(x)}{(\exp(x))^2} \\ &= 0 \end{align*}$$

   b. La fonction ~q~ est donc constante, et $q(0)=\dfrac{f(0)}{\exp(0)}=\dfrac{1}{1}=1$. Pour tout réel ~x~, $\dfrac{f(x)}{\exp(x)}=1$, c'est-à-dire $f(x)=\exp(x)$. **La fonction exponentielle est la seule fonction dérivable sur $\mathbb{R}$ qui est égale à sa dérivée et qui vaut ~1~ en ~0~.**

3.
   a. Le nombre $\exp(a)$ n'est pas nul, donc ~g~ est bien définie, et $g(0)=\dfrac{\exp(a)}{\exp(a)}=1$. Le nombre $\dfrac{1}{\exp(a)}$ est une constante et la dérivée de $x\mapsto\exp(x+a)$ est elle-même, donc :

      $$g'(x)=\dfrac{\exp(x+a)}{\exp(a)}=g(x)$$

   b. La fonction ~g~ vérifie les deux conditions de la question 2) : c'est la fonction exponentielle. Donc, pour tout réel ~x~, $\dfrac{\exp(x+a)}{\exp(a)}=\exp(x)$, soit **$\exp(x+a)=\exp(x)\exp(a)$**. Cette égalité est vraie pour tous les réels ~x~ et ~a~, car ~a~ a été choisi librement.

4.
   a. Pour un réel ~x~, on applique la question 3) avec ~a=x~ : $\exp(2x)=\exp(x+x)=\exp(x)\exp(x)$. On dérive ce produit :

      $$\begin{align*} \exp(x)\exp(x)+\exp(x)\exp(x) &= 2\exp(x)\exp(x) \\ &= 2\exp(2x) \end{align*}$$

      La dérivée de $x\mapsto\exp(2x)$ est donc $x\mapsto2\exp(2x)$.

   b. La fonction ~w~ est un produit de fonctions dérivables. Avec ~u'(x)=-2u(x)~ :

      $$\begin{align*} w'(x) &= u'(x)\exp(2x)+u(x)\times2\exp(2x) \\ &= -2u(x)\exp(2x)+2u(x)\exp(2x) \\ &= 0 \end{align*}$$

      Donc ~w~ est constante, et $w(0)=u(0)\exp(0)=5$ : **~w(x)=5~ pour tout réel ~x~**.

   c. On a $u(x)\exp(2x)=5$ et $\exp(2x)$ n'est pas nul. Avec la question 1) c) :

      $$u(x)=\dfrac{5}{\exp(2x)}=5\exp(-2x)$$

      Réciproquement, vérifions que cette fonction convient. D'abord, $u(0)=5\exp(0)=5$. Ensuite, on dérive $u(x)=5\times\dfrac{1}{\exp(2x)}$ avec la dérivée d'un inverse :

      $$\begin{align*} u'(x) &= 5\times\dfrac{-2\exp(2x)}{(\exp(2x))^2} \\ &= -2\times\dfrac{5}{\exp(2x)} \\ &= -2u(x) \end{align*}$$

      **Il y a donc une seule solution : la fonction $x\mapsto5\exp(-2x)$**, que l'on note aussi $x\mapsto5e^{-2x}$.

5. $v'(x)=3\exp'(x)=3\exp(x)=v(x)$ : la fonction ~v~ est elle aussi égale à sa dérivée, mais ~v(0)=3~. **Sans la condition ~f(0)=1~, l'exponentielle n'est donc plus la seule solution** : cette condition fixe la valeur de la constante ~q~.
