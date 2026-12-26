Every person has ~2~ biological parents. Each of them also has ~2~ biological parents, and so on. Let ~u(n)~ be the number of ancestors of a person in the ~n~th generation before them: their parents are generation ~1~, their grandparents are generation ~2~. We count ~25~ years per generation.

1. What type of sequence is ~u~? Express ~u(n)~ in terms of ~n~.
2. A thousand years ago, there were about ~300~ million people on Earth (this is an estimate).
   a. According to the formula, how many ancestors did a person have $1\,000$ years ago? Compare with the population of the Earth.
   b. With a calculator, find the first generation for which ~u(n)~ exceeds ~300~ million. How many years before us is this?
3. In the figure, the person's parents are first cousins: they have two grandparents in common, the couple in orange.

   ```figure
   fenetre: -9 ; 5.6 ; -0.6 ; 5.4
   taille: grande
   description: A tree with the person at the bottom. Above are the parents, then the grandparents, then the great-grandparents. Each dot is joined to the two dots of its parents. The couple in orange, in the middle of the top row, are the parents of one grandparent on each side.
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
   texte(-7.4, 0, "the person")
   texte(-7.4, 1.6, "generation 1")
   texte(-7.4, 3.2, "generation 2")
   texte(-7.4, 4.8, "generation 3")
   ```

   a. How many different great-grandparents does this person have? Compare with ~u(3)~.
   b. In generation ~4~, how many different ancestors do they have, if nobody else appears twice? Compare with ~u(4)~.
4. What does ~u(n)~ really count? Explain the result of question 2).
