Une somme est placée à ~t~ % par an. À la fin de chaque année, on ajoute les intérêts : ils sont égaux à ~t~ % de la somme présente au début de cette année. Les intérêts rapportent donc à leur tour. On ne retire rien, et le taux ne change pas.

Au bout de combien d'années entières la somme a-t-elle au moins doublé ? La **règle des 70** donne une réponse rapide : environ $\dfrac{70}{t}$ années. Une règle semblable, avec ~72~, figure dans le livre d'arithmétique de Luca Pacioli, imprimé à Venise en 1494.

1. On place $1\,000$ € à ~2~ % par an.
   a. Calculer la somme obtenue après ~1~ an, puis après ~2~ ans.
   b. Une personne dit : « ~2~ % par an, cela fait ~100~ % en ~50~ ans. Il faut donc ~50~ ans pour doubler. » Calculer le taux d'évolution global sur ~50~ ans, à l'unité. Où est l'erreur ?
   c. À la calculatrice, trouver au bout de combien d'années la somme a au moins doublé. Comparer avec la règle des 70.
2. Tester la règle avec un programme. La fonction `annees(t)` doit renvoyer le nombre d'années entières nécessaires pour au moins doubler une somme placée à ~t~ % par an.

   ```python
   def annees(t):
       somme = 1
       n = 0
       while somme < ......:
           somme = somme * ......
           n = n + 1
       return n
   ```

   a. Compléter les pointillés.
   b. Le programme part d'une somme de ~1~ €. Expliquer pourquoi la durée est la même pour toute somme de départ ~S~, avec ~S>0~. On pourra noter ~c~ le coefficient multiplicateur d'une année.
   c. Recopier et compléter le tableau. Que remarque-t-on ?

      | $t$ | $1$ | $2$ | $5$ | $7$ | $10$ |
      | --- | --- | --- | --- | --- | --- |
      | `annees(t)` | | | | | |
      | $70\div t$ | | | | | |

   d. Comparer aussi pour ~t=35~, puis pour ~t=100~. Pour quels taux la règle est-elle utile ?
3. D'où vient ce ~70~ ? Les questions suivantes donnent une explication approchée, pas une démonstration.
   a. Développer ~(1+x)^2~. Calculer la valeur exacte pour ~x=0.01~. Comparer deux années à ~1~ % et une année à ~2~ %.
   b. Calculer ~1.01^5~ à la calculatrice, au dix-millième. Comparer cinq années à ~1~ % et une année à ~5~ %.
   c. Calculer ~1.01^69~ et ~1.01^70~, au millième. Que retrouve-t-on ?
   d. On admet que, pour un petit nombre entier ~t~, une année à ~t~ % a presque le même effet que ~t~ années à ~1~ %. En déduire la règle des 70.
   e. Calculer ~1.01^10~, au dix-millième, et comparer avec ~1.10~. Pourquoi la règle est-elle moins précise quand ~t~ grandit ?
4. Doubler, encore doubler.
   a. À ~7~ % par an, par combien une somme est-elle multipliée en ~10~ ans ? Arrondir au millième.
   b. Avec la règle des 70, combien de fois une somme placée à ~7~ % double-t-elle en ~100~ ans ? Par combien serait-elle alors multipliée ?
   c. Calculer à l'unité le vrai coefficient multiplicateur sur ~100~ ans, et comparer.
   d. Le calculer aussi, au centième, pour ~2~ % par an. Le taux de ~7~ % est ~3.5~ fois plus grand que celui de ~2~ %. La somme obtenue est-elle ~3.5~ fois plus grande ?
5. Quel taux faut-il pour doubler en ~10~ ans ?
   a. Quel taux la règle des 70 donne-t-elle ? Suffit-il vraiment ?
   b. On admet que, si un nombre positif augmente, alors sa puissance 10 augmente aussi. À la calculatrice, encadrer le taux cherché entre deux nombres qui ont un chiffre après la virgule et qui diffèrent de ~0.1~.
6. Et pour diviser par ~2~ ?
   a. Les prix augmentent de ~2~ % par an. Avec un billet de ~100~ €, on achète donc chaque année une quantité plus petite. Par quel nombre cette quantité est-elle multipliée chaque année ? Calculer son taux d'évolution annuel, au centième.
   b. Par quel nombre cette quantité est-elle multipliée en ~35~ ans ? Arrondir au millième et conclure.
   c. Une population baisse de ~2~ % par an. Au bout de combien d'années entières devient-elle inférieure à la moitié de la population de départ ? La règle des 70 marche-t-elle encore ?
