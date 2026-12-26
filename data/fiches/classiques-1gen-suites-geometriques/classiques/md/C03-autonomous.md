Chaque personne a ~2~ parents biologiques. Chacun d'eux a aussi ~2~ parents biologiques, et ainsi de suite. On note ~u(n)~ le nombre d'ancêtres d'une personne à la ~n~-ième génération avant elle : ses parents sont la génération ~1~, ses grands-parents la génération ~2~. On compte ~25~ ans par génération.

1. Quelle est la nature de la suite ~u~ ? Exprimer ~u(n)~ en fonction de ~n~.
2. Il y a mille ans, la Terre comptait environ ~300~ millions d'habitants (c'est une estimation).
   a. Selon la formule, combien d'ancêtres une personne avait-elle il y a $1\,000$ ans ? Comparer avec la population de la Terre.
   b. À la calculatrice, trouver la première génération pour laquelle ~u(n)~ dépasse ~300~ millions. À combien d'années avant nous cela correspond-il ?
3. Sur la figure, les parents de la personne sont cousins germains : ils ont deux grands-parents en commun, le couple en orange.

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

   a. Combien d'arrière-grands-parents différents cette personne a-t-elle ? Comparer avec ~u(3)~.
   b. À la génération ~4~, combien a-t-elle d'ancêtres différents, si personne d'autre n'apparaît deux fois ? Comparer avec ~u(4)~.
4. Que compte en réalité ~u(n)~ ? Expliquer le résultat de la question 2).
