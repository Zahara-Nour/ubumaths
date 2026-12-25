« Il a neigé à Marseille en juillet » nous apprend beaucoup plus que « Le Soleil s'est levé ce matin ». Plus un évènement est improbable, plus il nous informe quand il se réalise. En 1948, le mathématicien américain Claude Shannon a mesuré cette information avec un logarithme. Son idée est à la base des communications numériques.

**Le logarithme en base ~2~.** Pour tout ~x>0~, on pose $\log_2(x)=\dfrac{\ln(x)}{\ln(2)}$. Comme $\ln(2)$ est une constante strictement positive, $\log_2$ a les mêmes propriétés algébriques et le même sens de variation que $\ln$. De plus, $\log_2(2^k)=k$ pour tout entier ~k~. Par exemple, $\log_2(8)=3$ et $\log_2\left(\dfrac{1}{8}\right)=-3$.

**L'information.** Quand un évènement de probabilité ~p>0~ se réalise, il apporte l'information :

$$I(p)=-\log_2(p)$$

L'unité est le **bit**. Un évènement de probabilité $\dfrac{1}{8}$ apporte $-\log_2\left(\dfrac{1}{8}\right)=3$ bits.

**L'entropie.** Soit ~X~ une variable aléatoire qui prend ~n~ valeurs, avec des probabilités strictement positives $p_1, p_2, \ldots, p_n$ de somme ~1~. Quand on apprend la valeur de ~X~, on reçoit l'information $I(p_1)$ avec la probabilité $p_1$, l'information $I(p_2)$ avec la probabilité $p_2$, et ainsi de suite. L'**entropie** ~H~ de ~X~ est l'espérance de cette information, c'est-à-dire l'information reçue en moyenne :

$$\begin{align*} H &= p_1I(p_1)+\ldots+p_nI(p_n) \\ &= -(p_1\log_2(p_1)+\ldots+p_n\log_2(p_n)) \end{align*}$$

Par exemple, avec les probabilités $\dfrac{1}{2}$, $\dfrac{1}{4}$ et $\dfrac{1}{4}$, les informations sont ~1~, ~2~ et ~2~ bits, et l'entropie vaut $\dfrac{1}{2}\times1+\dfrac{1}{4}\times2+\dfrac{1}{4}\times2=1.5$ bit.

1. **Mesurer une information.**
   a. Calculer l'information apportée par : « la pièce équilibrée est tombée sur pile » ; « la carte tirée au hasard dans un jeu de ~32~ cartes est le roi de cœur » ; un évènement certain.
   b. Soit ~A~ et ~B~ deux évènements indépendants, de probabilités ~p~ et ~q~ strictement positives. Montrer que l'information apportée par $A\cap B$ est la somme $I(p)+I(q)$.
   c. Un jeu de ~32~ cartes compte ~4~ couleurs de ~8~ cartes, et chaque couleur a un roi. Calculer l'information apportée par « la carte est un cœur », puis par « la carte est un roi ». Retrouver l'information apportée par « la carte est le roi de cœur ».
2. **Deux issues.** Une variable aléatoire prend deux valeurs, avec les probabilités ~p~ et ~1-p~, où ~0<p<1~. Son entropie est :

   $$h(p)=-p\log_2(p)-(1-p)\log_2(1-p)$$

   a. Déterminer la limite de ~h(p)~ quand ~p~ tend vers ~0~. En remarquant que ~h(1-p)=h(p)~, en déduire la limite quand ~p~ tend vers ~1~.
   b. Montrer que, pour tout ~p~ de $]0\,;1[$ :

      $$h'(p)=\log_2\left(\dfrac{1-p}{p}\right)$$

   c. Étudier les variations de ~h~. Pour quelle valeur de ~p~ l'entropie est-elle maximale ? Que vaut ce maximum ?
   d. Une pièce truquée tombe sur face avec la probabilité ~0.1~. Calculer l'entropie d'un lancer. Expliquer pourquoi elle est plus petite que celle d'une pièce équilibrée.
3. **Plusieurs issues : une borne.** On revient à une variable aléatoire ~X~ qui prend ~n~ valeurs, avec les probabilités $p_1, p_2, \ldots, p_n$.
   a. En étudiant la fonction $f(x)=\ln(x)-x+1$, montrer que $\ln(x)\leqslant x-1$ pour tout ~x>0~.
   b. En choisissant $x=\dfrac{1}{np_1}$ et en multipliant par $p_1$, montrer que :

      $$p_1\log_2\left(\dfrac{1}{np_1}\right)\leqslant\dfrac{1}{\ln(2)}\left(\dfrac{1}{n}-p_1\right)$$

   c. On a la même inégalité pour $p_2, \ldots, p_n$. Additionner ces ~n~ inégalités et montrer que :

      $$p_1\log_2\left(\dfrac{1}{np_1}\right)+\ldots+p_n\log_2\left(\dfrac{1}{np_n}\right)\leqslant0$$

   d. Montrer que le membre de gauche est égal à $H-\log_2(n)$. En déduire que $H\leqslant\log_2(n)$.
   e. Calculer ~H~ lorsque les ~n~ valeurs sont équiprobables. Interpréter.
4. **Coder un message.** Un message est écrit avec quatre symboles A, B, C et D. Chaque symbole y apparaît avec la probabilité indiquée. On le remplace par un **mot**, une suite de ~0~ et de ~1~ :

   | Symbole | A | B | C | D |
   | --- | --- | --- | --- | --- |
   | Probabilité | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ | $\dfrac{1}{8}$ |
   | Mot | 0 | 10 | 110 | 111 |

   Aucun mot n'est le début d'un autre : on lit le message de gauche à droite, et dès qu'on reconnaît un mot, on écrit son symbole. Par exemple, 100 se lit 10 puis 0, c'est-à-dire B A.
   a. Décoder le message 0100110111.
   b. Calculer la longueur moyenne d'un mot, c'est-à-dire l'espérance de son nombre de chiffres. Si tous les mots avaient la même longueur, quelle serait la plus petite longueur possible ?
   c. Calculer l'entropie du symbole et la comparer à la longueur moyenne. On admet le résultat de Shannon : un code qui attribue un mot à chaque symbole, et qui se décode sans ambiguïté, a une longueur moyenne supérieure ou égale à l'entropie. Que peut-on dire du code du tableau ?
5. **Vingt questions.** Un joueur pense à un personnage. On le cherche en posant des questions dont la réponse est « oui » ou « non ».
   a. Combien y a-t-il de suites de réponses possibles avec ~k~ questions ? Expliquer pourquoi ~20~ questions permettent de distinguer au plus ~1048576~ personnages.
   b. Le personnage est choisi parmi un million. Montrer que, pour être sûr de le trouver, il faut $k\geqslant\log_2(10^6)$. Combien de questions faut-il donc, au moins ?
   c. D'après la question 2), quelle information une réponse apporte-t-elle au plus, en moyenne ? Quelle proportion des personnages restants une bonne question doit-elle séparer des autres ?
6. **Une pièce plus lourde.** Parmi ~9~ pièces d'apparence identique, une seule est plus lourde que les autres. On compare des pièces avec une balance à deux plateaux, sans masses marquées.
   a. Quels sont les résultats possibles d'une pesée ? D'après la question 3), quelle information une pesée apporte-t-elle au plus, en moyenne ?
   b. La pièce lourde est l'une des ~9~ pièces, avec la même probabilité. Calculer l'entropie de son numéro. Montrer que c'est le double du maximum trouvé à la question 6) a).
   c. Avec une seule pesée, combien de cas peut-on distinguer ? En déduire qu'il faut au moins deux pesées, puis décrire une méthode qui réussit toujours en deux pesées.
