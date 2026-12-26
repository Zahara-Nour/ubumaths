Every person has ~2~ biological parents. Each of them also has ~2~ biological parents, and so on. Let ~u(n)~ be the number of ancestors of a person in the ~n~th generation before them: their parents are generation ~1~, their grandparents are generation ~2~. So ~u(1)=2~. We count ~25~ years per generation.

1. The family tree.
   a. Work out ~u(2)~, ~u(3)~ and ~u(4)~.
   b. What type of sequence is ~u~? Show that $u(n)=2^n$.
   c. Work out ~u(10)~. Roughly how many years ago did these ancestors live?
2. A thousand years ago.
   a. How many generations are there in $1\,000$ years?
   b. Without a calculator, give an order of magnitude for the number of ancestors in this generation. You may use $2^{10}\approx10^3$.
   c. A thousand years ago, there were about ~300~ million people on Earth (this is an estimate). Compare. What do you think of this?
3. Where does it go wrong?
   a. With a calculator, find the first generation for which ~u(n)~ exceeds ~300~ million.
   b. How many years before us is this?
   c. We now count ~30~ years per generation. How many complete generations are there in $1\,000$ years? Does the problem disappear?
4. The explanation. In the figure, the person's parents are first cousins: they have two grandparents in common, the couple in orange.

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

   a. On the figure, count the parents, the grandparents and the great-grandparents of this person. Compare with ~u(1)~, ~u(2)~ and ~u(3)~.
   b. In generation ~4~, how many different ancestors does this person have, if nobody else appears twice? Compare with ~u(4)~.
   c. What does ~u(n)~ really count? Explain the result of question 2).
