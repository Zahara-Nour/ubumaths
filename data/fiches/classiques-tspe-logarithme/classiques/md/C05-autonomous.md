Dans beaucoup de listes de nombres (populations de villes, montants de factures, longueurs de fleuves…), le premier chiffre est ~1~ près d'une fois sur trois. Pour ~x>0~, on pose $\log(x)=\dfrac{\ln(x)}{\ln(10)}$ : c'est le **logarithme décimal** de ~x~. La **loi de Benford** donne la probabilité que le premier chiffre soit ~d~, pour ~d~ entier de ~1~ à ~9~ :

$$p(d)=\log\left(1+\dfrac{1}{d}\right)$$

1. Montrer que l'on définit ainsi une loi de probabilité. Calculer ~p(1)~ et ~p(9)~, à ~0.001~ près.
2. Un capital de $1\,000$ € augmente de ~5~ % par an. Après ~t~ années (~t~ réel positif), il vaut $C(t)=1\,000\times1.05^t$ euros, où $1.05^t=\mathrm{e}^{t\ln(1.05)}$. On l'observe pendant qu'il passe de $1\,000$ € à $10\,000$ €. Montrer que la part de ce temps où son premier chiffre est ~d~ est ~p(d)~. Le taux de ~5~ % a-t-il une importance ?
3. On écrit les $1\,000$ puissances de ~2~ de $2^0$ à $2^{999}$.
   a. Soit ~n~ un entier, $n\geqslant1$. Montrer qu'une puissance de ~2~ et une seule a ~n~ chiffres et commence par ~1~.
   b. Le nombre $2^{999}$ a ~301~ chiffres. Combien de ces $1\,000$ puissances commencent par ~1~ ? Comparer à la loi de Benford.
