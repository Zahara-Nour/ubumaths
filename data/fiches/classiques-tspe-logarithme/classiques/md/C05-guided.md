Dans beaucoup de listes de nombres (populations de villes, montants de factures, longueurs de fleuves…), le premier chiffre est ~1~ près d'une fois sur trois, et ~9~ moins d'une fois sur vingt. Pourquoi les neuf chiffres ne sont-ils pas aussi fréquents ?

Pour ~x>0~, on pose $\log(x)=\dfrac{\ln(x)}{\ln(10)}$ : c'est le **logarithme décimal** de ~x~. La **loi de Benford** donne la probabilité que le premier chiffre soit ~d~, pour ~d~ entier de ~1~ à ~9~ :

$$p(d)=\log\left(1+\dfrac{1}{d}\right)$$

1. Une loi de probabilité.
   a. Montrer que ~p(d)>0~, puis que $p(d)=\log(d+1)-\log(d)$.
   b. En déduire que $p(1)+p(2)+\ldots+p(9)=1$.
   c. Calculer les neuf probabilités, à ~0.001~ près.
2. Un capital qui grandit. Un capital de $1\,000$ € augmente de ~5~ % par an. Après ~t~ années (~t~ réel positif), il vaut $C(t)=1\,000\times1.05^t$ euros, où $1.05^t=\mathrm{e}^{t\ln(1.05)}$.
   a. Soit ~d~ un entier de ~1~ à ~10~. Montrer que la fonction ~C~ est strictement croissante, puis que $C(t)=1\,000d$ si et seulement si $t=\dfrac{\ln(d)}{\ln(1.05)}$.
   b. Pour ~d~ de ~1~ à ~9~, en déduire la durée pendant laquelle le premier chiffre du capital est ~d~, tant que le capital est inférieur à $10\,000$ €. La calculer pour ~d=1~ et pour ~d=9~, au dixième d'année près.
   c. Combien de temps faut-il pour passer de $1\,000$ € à $10\,000$ € ? Montrer que la part de ce temps où le premier chiffre est ~d~ est ~p(d)~. Que se passe-t-il avec un autre taux ?
3. Les puissances de ~2~. On écrit ~1~, ~2~, ~4~, ~8~, ~16~… jusqu'à $2^{999}$.
   a. Soit ~n~ un entier, $n\geqslant1$. Montrer qu'une puissance de ~2~ et une seule a ~n~ chiffres et commence par ~1~.
   b. Le nombre $2^{999}$ a ~301~ chiffres. Parmi les $1\,000$ puissances de $2^0$ à $2^{999}$, combien commencent par ~1~ ? Comparer à ~p(1)~.
   c. Compléter le programme suivant, qui compte les premiers chiffres de ces $1\,000$ nombres (`A // 10` est le quotient entier de ~A~ par ~10~). L'exécuter et comparer à la loi de Benford.

      ```python
      def premier_chiffre(A):
          while A >= 10:
              A = .........
          return A

      compte = [0] * 10
      for k in range(1000):
          d = premier_chiffre(2 ** k)
          compte[d] = .........
      print(compte)
      ```

4. Une comptabilité suspecte. Un contrôleur relève le premier chiffre de $1\,000$ montants :

   | premier chiffre | effectif |
   | --- | --- |
   | $1$ | $120$ |
   | $2$ | $95$ |
   | $3$ | $100$ |
   | $4$ | $90$ |
   | $5$ | $175$ |
   | $6$ | $160$ |
   | $7$ | $140$ |
   | $8$ | $65$ |
   | $9$ | $55$ |

   a. Comparer ces effectifs à ceux que prévoit la loi de Benford. Que peut soupçonner le contrôleur ? Est-ce une preuve ?
   b. Les tailles, en centimètres, de $1\,000$ adultes suivraient-elles la loi de Benford ?
