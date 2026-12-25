Une somme est placée à ~t~ % par an. À la fin de chaque année, on ajoute les intérêts : ils sont égaux à ~t~ % de la somme présente au début de cette année. Les intérêts rapportent donc à leur tour. On ne retire rien, et le taux ne change pas.

Au bout de combien d'années entières la somme a-t-elle au moins doublé ? La **règle des 70** donne une réponse rapide : environ $\dfrac{70}{t}$ années. Une règle semblable, avec ~72~, figure dans le livre d'arithmétique de Luca Pacioli, imprimé à Venise en 1494.

1. On place $1\,000$ € à ~2~ % par an. Une personne dit : « ~2~ % par an, cela fait ~100~ % en ~50~ ans. Il faut donc ~50~ ans pour doubler. » Calculer le taux d'évolution global sur ~50~ ans, à l'unité, et expliquer l'erreur. Trouver ensuite la durée exacte, en années entières, et la comparer avec la règle des 70.
2. Tester la règle.
   a. Écrire en Python une fonction `annees(t)` qui renvoie le nombre d'années entières nécessaires pour au moins doubler une somme placée à ~t~ % par an. Expliquer pourquoi on peut partir d'une somme de ~1~ €.
   b. Comparer `annees(t)` et $\dfrac{70}{t}$ pour ~t=1~, ~t=2~, ~t=5~, ~t=7~ et ~t=10~, puis pour ~t=100~. Conclure.
3. Donner une explication approchée de la règle.
   a. Développer ~(1+x)^2~. En prenant ~x=0.01~, comparer deux années à ~1~ % et une année à ~2~ %.
   b. On admet que, pour un petit nombre entier ~t~, une année à ~t~ % a presque le même effet que ~t~ années à ~1~ %. Calculer ~1.01^69~ et ~1.01^70~, au millième, puis expliquer la règle des 70. Pourquoi n'est-ce pas une démonstration ?
4. D'autres questions.
   a. On veut doubler une somme en ~10~ ans. Quel taux la règle des 70 donne-t-elle ? Suffit-il ? À la calculatrice, encadrer le taux cherché entre deux nombres qui ont un chiffre après la virgule et qui diffèrent de ~0.1~. On admet que, si un nombre positif augmente, alors sa puissance 10 augmente aussi.
   b. Les prix augmentent de ~2~ % par an. Avec un billet de ~100~ €, on achète donc chaque année une quantité plus petite. Calculer le taux d'évolution annuel de cette quantité, au centième. Par quel nombre est-elle multipliée en ~35~ ans, au millième ? Conclure.
