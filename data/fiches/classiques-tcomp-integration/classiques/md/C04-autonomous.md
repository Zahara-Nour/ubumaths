Sur un marché, un client achète des fraises si le prix ne dépasse pas le maximum qu'il accepte de payer. La différence entre ce maximum et le prix payé est son **surplus**. Par exemple, un client prêt à payer ~10~ € une barquette vendue ~4~ € a un surplus de ~6~ €.

Les quantités $q$ sont en tonnes et les prix en €/kg, avec $0\leqslant q\leqslant11$. On sert d'abord les acheteurs qui offrent le plus. Quand $q$ tonnes sont déjà vendues, l'acheteur suivant accepte de payer au plus $d(q)=\dfrac{12}{q+1}$ : c'est la **demande**. De même, quand $q$ tonnes sont déjà vendues, les producteurs acceptent de vendre le kilo suivant à partir du prix $o(q)=q$ : c'est l'**offre**. À l'**équilibre**, la demande est égale à l'offre.

```courbe
x: 0 ; 6
y: 0 ; 12
grille: 1 ; 1
axes: x = Quantité (tonnes) ; y = Prix (€/kg)
d(x) = 12/(x+1)   bleu   nom=d
o(x) = x   orange   nom=o
taille: grande
description: La courbe de d, en bleu, descend à partir de la hauteur 12. La courbe de o, en orange, est une droite qui monte à partir de l'origine. Les deux courbes se coupent.
```

Le **surplus des consommateurs** est l'aire comprise entre la courbe de $d$ et la droite horizontale dont la hauteur est le prix payé, de ~0~ à la quantité vendue. Le **surplus des producteurs** est l'aire comprise entre la droite horizontale dont la hauteur est le prix reçu et la courbe de $o$. Une unité d'aire représente $1\,000$ €.

1. Déterminer la quantité et le prix d'équilibre. Calculer le surplus des consommateurs, celui des producteurs et leur total, arrondis à l'euro.
2. Si l'on échange $q$ tonnes, le surplus total est $W(q)=\displaystyle\int_0^q\left(d(x)-x\right)\,\mathrm{d}x$. Montrer qu'il est maximal à l'équilibre.
3. Le prix est plafonné à ~2~ €/kg. On suppose que les acheteurs qui offrent le plus sont servis les premiers. Quelle quantité est vendue ? Qui gagne, qui perd, et combien ? Interpréter la perte totale comme une aire.
4. À la place du plafond, l'État prélève une taxe de ~2~ € par kilo : le producteur reçoit ~2~ €/kg de moins que ce que paie l'acheteur. Déterminer la quantité vendue, le prix payé et le prix reçu. Calculer les surplus et la recette de l'État. Comparer avec le plafond. Quelles questions ce modèle laisse-t-il de côté ?
