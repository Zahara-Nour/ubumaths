Une seule idée sert partout : on fabrique une fonction dont la dérivée est nulle. Elle est donc constante, et on trouve sa valeur en ~x=0~.

1. On pose $h(x)=\exp(x)\exp(-x)$. C'est un produit de fonctions dérivables et, pour tout réel ~x~ :

   $$\begin{align*} h'(x) &= \exp(x)\exp(-x)+\exp(x)\times(-\exp(-x)) \\ &= 0 \end{align*}$$

   Donc ~h~ est constante, et $h(0)=\exp(0)\exp(0)=1$. Pour tout réel ~x~, $\exp(x)\exp(-x)=1$. Un produit égal à ~1~ n'a aucun facteur nul : **$\exp$ ne s'annule jamais** et **$\exp(-x)=\dfrac{1}{\exp(x)}$**.

2. Soit ~f~ une fonction dérivable sur $\mathbb{R}$ telle que ~f(0)=1~ et ~f'(x)=f(x)~ pour tout réel ~x~. Comme $\exp$ ne s'annule jamais, on peut poser $q(x)=\dfrac{f(x)}{\exp(x)}$ sur $\mathbb{R}$. Avec la dérivée d'un quotient :

   $$\begin{align*} q'(x) &= \dfrac{f'(x)\exp(x)-f(x)\exp(x)}{(\exp(x))^2} \\ &= \dfrac{f(x)\exp(x)-f(x)\exp(x)}{(\exp(x))^2} \\ &= 0 \end{align*}$$

   Donc ~q~ est constante, et $q(0)=\dfrac{f(0)}{\exp(0)}=1$. Ainsi $f(x)=\exp(x)$ pour tout réel ~x~ : **$\exp$ est la seule fonction qui convient**.

   Si l'on retire la condition ~f(0)=1~, il y a d'autres solutions. Par exemple, la fonction $x\mapsto3\exp(x)$ est égale à sa dérivée, mais elle vaut ~3~ en ~0~.

3. Le nombre $\exp(a)$ n'est pas nul. On pose $g(x)=\dfrac{\exp(x+a)}{\exp(a)}$. Alors $g(0)=\dfrac{\exp(a)}{\exp(a)}=1$. Le nombre $\dfrac{1}{\exp(a)}$ est une constante et la dérivée de $x\mapsto\exp(x+a)$ est elle-même, donc :

   $$g'(x)=\dfrac{\exp(x+a)}{\exp(a)}=g(x)$$

   D'après la question 2), ~g~ est la fonction exponentielle : $\dfrac{\exp(x+a)}{\exp(a)}=\exp(x)$, soit **$\exp(x+a)=\exp(x)\exp(a)$**. Cette égalité est vraie pour tous les réels ~x~ et ~a~, car ~a~ a été choisi librement.

4. Pour un réel ~x~, la question 3) avec ~a=x~ donne $\exp(2x)=\exp(x)\exp(x)$. On dérive ce produit :

   $$\begin{align*} \exp(x)\exp(x)+\exp(x)\exp(x) &= 2\exp(x)\exp(x) \\ &= 2\exp(2x) \end{align*}$$

   La dérivée de $x\mapsto\exp(2x)$ est donc $x\mapsto2\exp(2x)$.

   Soit ~u~ une solution. On pose $w(x)=u(x)\exp(2x)$. Avec ~u'(x)=-2u(x)~ :

   $$\begin{align*} w'(x) &= u'(x)\exp(2x)+u(x)\times2\exp(2x) \\ &= -2u(x)\exp(2x)+2u(x)\exp(2x) \\ &= 0 \end{align*}$$

   Donc ~w~ est constante, et $w(0)=u(0)\exp(0)=5$. On a $u(x)\exp(2x)=5$, et la question 1) donne :

   $$u(x)=\dfrac{5}{\exp(2x)}=5\exp(-2x)$$

   Réciproquement, cette fonction vaut ~5~ en ~0~ et, avec la dérivée d'un inverse :

   $$\begin{align*} u'(x) &= 5\times\dfrac{-2\exp(2x)}{(\exp(2x))^2} \\ &= -2\times\dfrac{5}{\exp(2x)} \\ &= -2u(x) \end{align*}$$

   **Il y a donc une seule solution : la fonction $x\mapsto5\exp(-2x)$**, que l'on note aussi $x\mapsto5e^{-2x}$.
