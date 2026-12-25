« Il a neigé à Marseille en juillet » nous apprend beaucoup plus que « Le Soleil s'est levé ce matin ». Plus un évènement est improbable, plus il nous informe quand il se réalise. En 1948, le mathématicien américain Claude Shannon a mesuré cette information avec un logarithme. Son idée est à la base des communications numériques.

**Le logarithme en base ~2~.** Pour tout ~x>0~, on pose $\log_2(x)=\dfrac{\ln(x)}{\ln(2)}$. Comme $\ln(2)$ est une constante strictement positive, $\log_2$ a les mêmes propriétés algébriques et le même sens de variation que $\ln$. De plus, $\log_2(2^k)=k$ pour tout entier ~k~. Par exemple, $\log_2(8)=3$ et $\log_2\left(\dfrac{1}{8}\right)=-3$.

**L'information.** Quand un évènement de probabilité ~p>0~ se réalise, il apporte l'information :

$$I(p)=-\log_2(p)$$

L'unité est le **bit**. Un évènement de probabilité $\dfrac{1}{8}$ apporte $-\log_2\left(\dfrac{1}{8}\right)=3$ bits.

**L'entropie.** Soit ~X~ une variable aléatoire qui prend ~n~ valeurs, avec des probabilités strictement positives $p_1, p_2, \ldots, p_n$ de somme ~1~. Quand on apprend la valeur de ~X~, on reçoit l'information $I(p_1)$ avec la probabilité $p_1$, l'information $I(p_2)$ avec la probabilité $p_2$, et ainsi de suite. L'**entropie** ~H~ de ~X~ est l'espérance de cette information, c'est-à-dire l'information reçue en moyenne :

$$\begin{align*} H &= p_1I(p_1)+\ldots+p_nI(p_n) \\ &= -(p_1\log_2(p_1)+\ldots+p_n\log_2(p_n)) \end{align*}$$

Par exemple, avec les probabilités $\dfrac{1}{2}$, $\dfrac{1}{4}$ et $\dfrac{1}{4}$, les informations sont ~1~, ~2~ et ~2~ bits, et l'entropie vaut $\dfrac{1}{2}\times1+\dfrac{1}{4}\times2+\dfrac{1}{4}\times2=1.5$ bit.

1. **Deux issues.** Une variable aléatoire prend deux valeurs, avec les probabilités ~p~ et ~1-p~, où ~0<p<1~. Son entropie est :

   $$h(p)=-p\log_2(p)-(1-p)\log_2(1-p)$$

   Étudier la fonction ~h~ sur $]0\,;1[$ : limites en ~0~ et en ~1~, variations, maximum. Comparer l'entropie du lancer d'une pièce équilibrée et celle du lancer d'une pièce truquée, qui tombe sur face avec la probabilité ~0.1~. Interpréter.
2. **Plusieurs issues.** Une variable aléatoire prend ~n~ valeurs, avec les probabilités strictement positives $p_1, p_2, \ldots, p_n$. Démontrer que $\ln(x)\leqslant x-1$ pour tout ~x>0~. En choisissant pour ~x~ les nombres $\dfrac{1}{np_1}$, $\dfrac{1}{np_2}$, et ainsi de suite, démontrer que l'entropie vérifie :

   $$H\leqslant\log_2(n)$$

   On pourra d'abord montrer que :

   $$H-\log_2(n)=p_1\log_2\left(\dfrac{1}{np_1}\right)+\ldots+p_n\log_2\left(\dfrac{1}{np_n}\right)$$

   Montrer que cette borne est atteinte lorsque les ~n~ valeurs sont équiprobables.
3. **Coder un message.** Un message est écrit avec quatre symboles A, B, C et D, de probabilités respectives $\dfrac{1}{2}$, $\dfrac{1}{4}$, $\dfrac{1}{8}$ et $\dfrac{1}{8}$. On remplace chaque symbole par un **mot**, une suite de ~0~ et de ~1~. Aucun mot ne doit être le début d'un autre : ainsi, en lisant de gauche à droite, on reconnaît chaque mot dès qu'il est terminé.

   Les mots 00, 01, 10 et 11 conviennent : chaque symbole coûte ~2~ chiffres. Trouver un code dont la longueur moyenne, c'est-à-dire l'espérance du nombre de chiffres d'un mot, est strictement inférieure à ~2~. On admet le résultat de Shannon : la longueur moyenne d'un tel code est supérieure ou égale à l'entropie du symbole. Peut-on atteindre cette borne ?
