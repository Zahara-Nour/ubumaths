En 1738, Daniel Bernoulli étudie le cas d'un marchand de Saint-Pétersbourg qui fait venir des marchandises d'Amsterdam par bateau. Sur cent navires, cinq se perdent. On reprend cette situation avec des nombres simplifiés. Toutes les sommes sont en milliers de roubles.

Le marchand possède ~36~. Sa cargaison vaut ~64~ : si le navire arrive, cette valeur s'ajoute à sa fortune ; si le navire se perd, il lui reste ~36~. La probabilité que le navire se perde est ~0.05~. On note ~X~ la fortune finale du marchand, sans assurance.

Un assureur lui propose un contrat au prix de ~3.6~. Si le navire se perd, l'assureur lui verse la valeur de la cargaison.

1. En moyenne.
   a. Donner la loi de probabilité de ~X~, puis calculer son espérance $E(X)$.
   b. Quelle somme le marchand perd-il en moyenne à cause des naufrages, sans assurance ? Comparer au prix du contrat.
   c. Quelle est la fortune finale du marchand s'il s'assure ? En moyenne, a-t-il intérêt à s'assurer ?
2. La satisfaction. Selon Bernoulli, ce qui compte n'est pas la fortune ~x~, mais la satisfaction ~u(x)~ qu'elle donne. On choisit ici la fonction ~u~ définie sur $]0\,;+\infty[$ par ~u(x)=sqrt(x)~.
   a. Montrer que ~u~ est strictement croissante et que $u''(x)=-\dfrac{1}{4x\sqrt{x}}$. En déduire que ~u~ est concave.
   b. De combien la satisfaction augmente-t-elle quand on gagne ~64~ en possédant ~36~ ? et en possédant ~100~ ? Interpréter.
   c. On place les points $A(36\,;6)$ et $B(100\,;10)$ de la courbe de ~u~. Déterminer une équation de la droite $(AB)$.
   d. On note ~S=u(X)~ la satisfaction finale du marchand, sans assurance. Calculer la satisfaction moyenne $E(S)$. Montrer que le point ~K~ de coordonnées $(E(X)\,;E(S))$ est sur le segment $[AB]$.
   e. Sans calculatrice, à l'aide de la concavité, comparer $u(E(X))$ et $E(S)$. Interpréter : entre une fortune certaine égale à $E(X)$ et la fortune ~X~, que préfère le marchand ?
3. Le prix acceptable. Le marchand s'assure si la satisfaction que lui donne le contrat est au moins égale à $E(S)$.
   a. Exprimer sa satisfaction s'il s'assure au prix ~z~, avec ~0<=z<=64~. Quel est le prix maximal qu'il accepte ?
   b. Accepte-t-il le contrat au prix de ~3.6~ ?
   c. Pour quels prix ~z~ l'assureur gagne-t-il de l'argent en moyenne, alors que le marchand accepte le contrat ?
4. Et si le risque change ? La probabilité que le navire se perde est maintenant un nombre ~p~ de $[0\,;1]$.
   a. Montrer que $E(S)=10-4p$.
   b. On note ~m(p)~ le prix maximal que le marchand accepte. Montrer que ~m(p)=80p-16p^2~.
   c. La marge est la différence entre ~m(p)~ et la perte moyenne du marchand. Montrer qu'elle est égale à ~16p(1-p)~. Pour quelles valeurs de ~p~ est-elle nulle ? Interpréter.
   d. Pour quelle valeur de ~p~ la marge est-elle maximale ? Que vaut-elle alors ?
5. Un riche marchand. Un second marchand possède ~225~. Il attend une cargaison identique, de valeur ~64~, et son navire se perd avec la probabilité ~0.05~. Sa satisfaction est donnée par la même fonction ~u~.
   a. Calculer sa satisfaction moyenne sans assurance, puis le prix maximal qu'il accepte. S'assure-t-il au prix de ~3.6~ ?
   b. Sa propre cargaison n'est plus en jeu : sa fortune est ~225~. Il propose d'assurer lui-même le premier marchand au prix de ~3.6~. Quelles sont ses deux fortunes finales possibles ?
   c. Calculer, au millième, sa satisfaction moyenne dans ce cas. A-t-il intérêt à proposer ce contrat ? Et le premier marchand, à l'accepter ?
6. Deux navires. Le premier marchand, qui possède ~36~, partage sa cargaison à parts égales entre deux navires. Chacun se perd avec la probabilité ~0.05~, indépendamment de l'autre.
   a. Donner la loi de probabilité de sa nouvelle fortune finale ~Y~, sans assurance. Montrer que $E(Y)=E(X)$.
   b. Calculer, au millième, sa nouvelle satisfaction moyenne. La comparer à celle de la question 2) d).
   c. Quel est, au centième, le nouveau prix maximal qu'il accepte ? S'assure-t-il encore au prix de ~3.6~ ? Quel conseil donner à un marchand ?
