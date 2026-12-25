Dans le livre II de ses *Éléments*, Euclide démontrait des égalités de calcul littéral en découpant des carrés et des rectangles. On va faire comme lui, puis se servir de ces égalités pour calculer.

1. Le carré d'une somme. Un carré de côté ~a+b~, avec ~a>0~ et ~b>0~, est coupé en quatre morceaux.

   ```figure
   fenetre: -0.7 ; 4.3 ; -0.7 ; 4.3
   taille: petite
   description: Un grand carré coupé par un trait horizontal et un trait vertical en quatre morceaux : un carré bleu, un carré orange et deux rectangles verts. Chaque côté du grand carré est partagé en deux longueurs, a et b.
   ---
   polygone(point(0, 0, visible=faux), point(2.6, 0, visible=faux), point(2.6, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   polygone(point(2.6, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(2.6, 2.6, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.25, epaisseur=2)
   polygone(point(0, 2.6, visible=faux), point(2.6, 2.6, visible=faux), point(2.6, 4, visible=faux), point(0, 4, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.25, epaisseur=2)
   polygone(point(2.6, 2.6, visible=faux), point(4, 2.6, visible=faux), point(4, 4, visible=faux), point(2.6, 4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
   texte(1.3, -0.3, "a")
   texte(3.3, -0.3, "b")
   texte(-0.3, 1.3, "a")
   texte(-0.3, 3.3, "b")
   ```

   a. Exprimer l'aire de chaque morceau en fonction de ~a~ et de ~b~.
   b. Exprimer de deux façons l'aire du grand carré. Quelle égalité obtient-on ?
   c. Un élève écrit : « ~(a+b)^2=a^2+b^2~ ». Calculer les deux membres pour ~a=1~ et ~b=1~. À quelle condition sur ~a~ et ~b~ cette égalité est-elle vraie ?
2. Le carré d'une différence. Cette fois, le grand carré a pour côté ~a~, et ~0<b<a~.

   ```figure
   fenetre: -1.2 ; 4.9 ; -0.8 ; 4.9
   taille: petite
   description: Un carré de côté a coupé en quatre morceaux : un carré bleu, un carré orange et deux rectangles verts. Chaque côté est partagé en deux longueurs, a − b et b.
   ---
   polygone(point(0, 0, visible=faux), point(2.6, 0, visible=faux), point(2.6, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   polygone(point(2.6, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(2.6, 2.6, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.25, epaisseur=2)
   polygone(point(0, 2.6, visible=faux), point(2.6, 2.6, visible=faux), point(2.6, 4, visible=faux), point(0, 4, visible=faux), couleur="vert", remplissage="vert", opacite_fond=0.25, epaisseur=2)
   polygone(point(2.6, 2.6, visible=faux), point(4, 2.6, visible=faux), point(4, 4, visible=faux), point(2.6, 4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
   texte(1.3, -0.35, "a − b")
   texte(3.3, -0.35, "b")
   texte(-0.2, 1.3, "a − b", ancre="droite")
   texte(-0.2, 3.3, "b", ancre="droite")
   segment(point(0, 4.3, visible=faux), point(4, 4.3, visible=faux), couleur="gris", epaisseur=1)
   segment(point(0, 4.22, visible=faux), point(0, 4.38, visible=faux), couleur="gris", epaisseur=1)
   segment(point(4, 4.22, visible=faux), point(4, 4.38, visible=faux), couleur="gris", epaisseur=1)
   texte(2, 4.6, "a")
   ```

   a. Exprimer l'aire de chaque morceau, puis montrer que ~a^2=(a-b)^2+2b(a-b)+b^2~.
   b. En déduire que ~(a-b)^2=a^2-2ab+b^2~.
3. La différence de deux carrés. Dans un carré de côté ~a~, on retire un carré de côté ~b~, avec ~0<b<a~. On coupe l'équerre restante en deux rectangles.

   ```figure
   fenetre: -0.7 ; 4.7 ; -0.7 ; 4.7
   taille: petite
   description: Un carré de côté a dont on a retiré, dans le coin en haut à droite, un carré de côté b dessiné en pointillé. Un trait horizontal coupe l'équerre restante en deux rectangles : un bleu en bas, sur toute la largeur, et un orange au-dessus, à gauche du carré retiré.
   ---
   polygone(point(0, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   polygone(point(0, 2.6, visible=faux), point(2.6, 2.6, visible=faux), point(2.6, 4, visible=faux), point(0, 4, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
   segment(point(2.6, 4, visible=faux), point(4, 4, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
   segment(point(4, 4, visible=faux), point(4, 2.6, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
   texte(2, -0.3, "a")
   texte(-0.3, 2, "a")
   texte(3.3, 4.3, "b")
   texte(4.3, 3.3, "b")
   ```

   a. Donner les dimensions des deux rectangles.
   b. On découpe ces deux rectangles et on les recolle pour former un seul rectangle. Dessiner ce rectangle et donner ses dimensions.
   c. Quelle égalité a-t-on obtenue ?
4. La preuve par le calcul. Les figures ne montrent ces égalités que pour des longueurs, donc pour des nombres positifs. Soit ~a~ et ~b~ deux réels quelconques. Développer, avec la distributivité, ~(a+b)(a+b)~, ~(a-b)(a-b)~ et ~(a-b)(a+b)~. Conclure.
5. Calculer sans poser d'opération.
   a. Calculer ~103^2~, ~98^2~ et ~47*53~.
   b. Calculer ~2026^2-2025^2~.
   c. Quatre rectangles de côtés ~a~ et ~b~, avec ~0<b<a~, entourent un carré, comme les ailes d'un moulin. Donner le côté du carré central, puis montrer que ~(a+b)^2-(a-b)^2=4ab~.

      ```figure
      fenetre: -0.7 ; 4.7 ; -0.7 ; 4.7
      taille: petite
      description: Un carré de côté a + b. Quatre rectangles bleus de côtés a et b sont disposés comme les ailes d'un moulin autour d'un carré central orange.
      ---
      polygone(point(0, 0, visible=faux), point(2.6, 0, visible=faux), point(2.6, 1.4, visible=faux), point(0, 1.4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(2.6, 0, visible=faux), point(4, 0, visible=faux), point(4, 2.6, visible=faux), point(2.6, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(1.4, 2.6, visible=faux), point(4, 2.6, visible=faux), point(4, 4, visible=faux), point(1.4, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(0, 1.4, visible=faux), point(1.4, 1.4, visible=faux), point(1.4, 4, visible=faux), point(0, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(1.4, 1.4, visible=faux), point(2.6, 1.4, visible=faux), point(2.6, 2.6, visible=faux), point(1.4, 2.6, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
      texte(1.3, -0.3, "a")
      texte(3.3, -0.3, "b")
      texte(4.3, 1.3, "a")
      texte(4.3, 3.3, "b")
      texte(2.7, 4.3, "a")
      texte(0.7, 4.3, "b")
      texte(-0.3, 0.7, "b")
      texte(-0.3, 2.7, "a")
      ```

   d. Une table de carrés donne $80^2=6\,400$ et ~14^2=196~. En déduire ~47*33~.
6. La somme des nombres impairs. Soit ~n~ un entier, $n\geqslant1$.
   a. Montrer que ~(n+1)^2-n^2=2n+1~.
   b. Dans la figure, on a colorié les équerres de points l'une après l'autre. Combien de points faut-il ajouter à un carré de ~n~ sur ~n~ points pour obtenir le carré suivant ? Compter ceux de chaque équerre de la figure.

      ```figure
      fenetre: -0.4 ; 4.4 ; -0.4 ; 4.4
      taille: petite
      description: Cinq rangées de cinq points. Le point en bas à gauche est bleu ; autour de lui, les équerres de points successives sont coloriées en orange, puis en bleu, et ainsi de suite.
      ---
      point(0, 0, etiquette="aucune", couleur="bleu")
      point(0, 1, etiquette="aucune", couleur="orange")
      point(0, 2, etiquette="aucune", couleur="bleu")
      point(0, 3, etiquette="aucune", couleur="orange")
      point(0, 4, etiquette="aucune", couleur="bleu")
      point(1, 0, etiquette="aucune", couleur="orange")
      point(1, 1, etiquette="aucune", couleur="orange")
      point(1, 2, etiquette="aucune", couleur="bleu")
      point(1, 3, etiquette="aucune", couleur="orange")
      point(1, 4, etiquette="aucune", couleur="bleu")
      point(2, 0, etiquette="aucune", couleur="bleu")
      point(2, 1, etiquette="aucune", couleur="bleu")
      point(2, 2, etiquette="aucune", couleur="bleu")
      point(2, 3, etiquette="aucune", couleur="orange")
      point(2, 4, etiquette="aucune", couleur="bleu")
      point(3, 0, etiquette="aucune", couleur="orange")
      point(3, 1, etiquette="aucune", couleur="orange")
      point(3, 2, etiquette="aucune", couleur="orange")
      point(3, 3, etiquette="aucune", couleur="orange")
      point(3, 4, etiquette="aucune", couleur="bleu")
      point(4, 0, etiquette="aucune", couleur="bleu")
      point(4, 1, etiquette="aucune", couleur="bleu")
      point(4, 2, etiquette="aucune", couleur="bleu")
      point(4, 3, etiquette="aucune", couleur="bleu")
      point(4, 4, etiquette="aucune", couleur="bleu")
      ```

   c. En déduire la somme ~1+3+5+7+9~, puis la somme $1+3+5+\ldots+99$.
