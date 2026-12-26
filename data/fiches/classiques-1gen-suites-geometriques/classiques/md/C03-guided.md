Chaque personne a ~2~ parents biologiques. Chacun d'eux a aussi ~2~ parents biologiques, et ainsi de suite. On note ~u(n)~ le nombre d'ancêtres d'une personne à la ~n~-ième génération avant elle : ses parents sont la génération ~1~, ses grands-parents la génération ~2~. Ainsi, ~u(1)=2~. On compte ~25~ ans par génération.

1. L'arbre.
   a. Calculer ~u(2)~, ~u(3)~ et ~u(4)~.
   b. Quelle est la nature de la suite ~u~ ? Montrer que $u(n)=2^n$.
   c. Calculer ~u(10)~. Il y a combien d'années environ vivaient ces ancêtres ?
2. Il y a mille ans.
   a. Combien de générations y a-t-il en $1\,000$ ans ?
   b. Sans calculatrice, donner un ordre de grandeur du nombre d'ancêtres à cette génération. On pourra utiliser $2^{10}\approx10^3$.
   c. Il y a mille ans, la Terre comptait environ ~300~ millions d'habitants (c'est une estimation). Comparer. Que peut-on en penser ?
3. Où cela coince-t-il ?
   a. À la calculatrice, trouver la première génération pour laquelle ~u(n)~ dépasse ~300~ millions.
   b. À combien d'années avant nous cela correspond-il ?
   c. On compte maintenant ~30~ ans par génération. Combien de générations complètes y a-t-il en $1\,000$ ans ? Le problème disparaît-il ?
4. L'explication. Sur la figure, les parents de la personne sont cousins germains : ils ont deux grands-parents en commun, le couple en orange.

   ```figure
   fenetre: -9 ; 5.6 ; -0.6 ; 5.4
   taille: grande
   description: Un arbre avec la personne en bas. Au-dessus, ses parents, puis ses grands-parents, puis ses arrière-grands-parents. Chaque point est relié aux deux points de ses parents. Le couple en orange, au milieu de la rangée du haut, est formé des parents d'un grand-parent de chaque côté.
   ---
   segment(point(0, 0, visible=faux), point(-2.7, 1.6, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(0, 0, visible=faux), point(2.7, 1.6, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(-2.7, 1.6, visible=faux), point(-4, 3.2, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(-2.7, 1.6, visible=faux), point(-1.4, 3.2, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(2.7, 1.6, visible=faux), point(1.4, 3.2, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(2.7, 1.6, visible=faux), point(4, 3.2, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(-4, 3.2, visible=faux), point(-5, 4.8, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(-4, 3.2, visible=faux), point(-3, 4.8, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(-1.4, 3.2, visible=faux), point(-1, 4.8, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(-1.4, 3.2, visible=faux), point(1, 4.8, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(1.4, 3.2, visible=faux), point(-1, 4.8, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(1.4, 3.2, visible=faux), point(1, 4.8, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(4, 3.2, visible=faux), point(3, 4.8, visible=faux), couleur="gris", epaisseur=1.5)
   segment(point(4, 3.2, visible=faux), point(5, 4.8, visible=faux), couleur="gris", epaisseur=1.5)
   point(0, 0, etiquette="aucune", couleur="bleu")
   point(-2.7, 1.6, etiquette="aucune", couleur="bleu")
   point(2.7, 1.6, etiquette="aucune", couleur="bleu")
   point(-4, 3.2, etiquette="aucune", couleur="bleu")
   point(-1.4, 3.2, etiquette="aucune", couleur="bleu")
   point(1.4, 3.2, etiquette="aucune", couleur="bleu")
   point(4, 3.2, etiquette="aucune", couleur="bleu")
   point(-5, 4.8, etiquette="aucune", couleur="bleu")
   point(-3, 4.8, etiquette="aucune", couleur="bleu")
   point(-1, 4.8, etiquette="aucune", couleur="orange")
   point(1, 4.8, etiquette="aucune", couleur="orange")
   point(3, 4.8, etiquette="aucune", couleur="bleu")
   point(5, 4.8, etiquette="aucune", couleur="bleu")
   texte(-7.4, 0, "la personne")
   texte(-7.4, 1.6, "génération 1")
   texte(-7.4, 3.2, "génération 2")
   texte(-7.4, 4.8, "génération 3")
   ```

   a. Compter sur la figure les parents, les grands-parents et les arrière-grands-parents de cette personne. Comparer avec ~u(1)~, ~u(2)~ et ~u(3)~.
   b. À la génération ~4~, combien cette personne a-t-elle d'ancêtres différents, si personne d'autre n'apparaît deux fois ? Comparer avec ~u(4)~.
   c. Que compte en réalité ~u(n)~ ? Expliquer le résultat de la question 2).
