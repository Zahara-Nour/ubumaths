Sur un marché, un client achète des fraises si le prix ne dépasse pas le maximum qu'il accepte de payer. La différence entre ce maximum et le prix payé est son **surplus** : c'est ce qu'il économise par rapport à ce qu'il était prêt à donner.

1. Compter. Cinq clients veulent chacun une barquette. Ils acceptent de payer au plus ~10~, ~8~, ~6~, ~4~ et ~2~ €.
   a. La barquette coûte ~4~ €. Combien de clients achètent ? Calculer la somme de leurs surplus.
   b. Même question si la barquette coûte ~6~ €.
2. Beaucoup d'acheteurs. Les quantités $q$ sont maintenant en tonnes et les prix en €/kg, avec $0\leqslant q\leqslant11$. On sert d'abord les acheteurs qui offrent le plus. Quand $q$ tonnes sont déjà vendues, l'acheteur suivant accepte de payer au plus $d(q)=\dfrac{12}{q+1}$ : c'est la **demande**. De même, quand $q$ tonnes sont déjà vendues, les producteurs acceptent de vendre le kilo suivant à partir du prix $o(q)=q$ : c'est l'**offre**.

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

   a. À l'**équilibre**, la demande est égale à l'offre. Déterminer par le calcul la quantité vendue et le prix d'équilibre.
   b. Sur le graphique, à combien d'euros correspond une unité d'aire, c'est-à-dire un rectangle de largeur ~1~ tonne et de hauteur ~1~ €/kg ?
3. Les surplus à l'équilibre. Le surplus des consommateurs est l'aire comprise entre la courbe de $d$ et la droite horizontale dont la hauteur est le prix d'équilibre, de ~0~ à la quantité vendue. Le surplus des producteurs est l'aire comprise entre cette droite et la courbe de $o$.
   a. Calculer le surplus des consommateurs. Donner la valeur exacte, puis le montant arrondi à l'euro.
   b. Calculer le surplus des producteurs.
   c. Calculer le surplus total. À quelle aire correspond-il sur le graphique ?
4. Pourquoi l'équilibre ? Si l'on échange $q$ tonnes, le surplus total est $W(q)=\displaystyle\int_0^q\left(d(x)-x\right)\,\mathrm{d}x$.
   a. Déterminer $W'(q)$. En déduire les variations de $W$ sur $[0\,;11]$. Pour quelle quantité le surplus total est-il maximal ?
   b. Exprimer $W(q)$ à l'aide de la fonction $\ln$. Retrouver le surplus total de la question 3).
5. Un prix plafonné. Le prix ne peut plus dépasser ~2~ €/kg.
   a. Quelle quantité les producteurs offrent-ils à ce prix ? On suppose que les acheteurs qui offrent le plus sont servis les premiers.
   b. Calculer les nouveaux surplus des consommateurs et des producteurs. Qui gagne ? Qui perd ?
   c. Calculer la perte de surplus total. À quelle aire correspond-elle sur le graphique ?
6. Une taxe. Il n'y a plus de plafond, mais l'État prélève une taxe de ~2~ € par kilo : quand l'acheteur paie ~7~ €/kg, le producteur ne reçoit que ~5~ €/kg.
   a. La quantité vendue $q$ vérifie maintenant $d(q)-q=2$. Expliquer pourquoi, puis déterminer $q$, le prix payé et le prix reçu.
   b. Calculer le surplus des consommateurs, celui des producteurs et la recette de l'État.
   c. Comparer la perte totale avec celle du plafond. Qu'est-ce qui change ? Quelles questions ce modèle laisse-t-il de côté ?
