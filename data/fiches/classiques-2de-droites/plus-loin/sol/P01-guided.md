L'idée est de représenter toutes les fabrications possibles par une région du plan, puis de chercher dans cette région le point qui donne le plus grand bénéfice.

1.
   a. On calcule le travail, le cuir et les fermoirs nécessaires.

      | $(x\,;y)$ | travail (h) | cuir | fermoirs |
      | --- | --- | --- | --- |
      | $(10\,;20)$ | $30$ | $40$ | $10$ |
      | $(20\,;25)$ | $45$ | $65$ | $20$ |
      | $(25\,;12)$ | $37$ | $62$ | $25$ |

      **$(10\,;20)$ est possible.** **$(20\,;25)$ ne l'est pas** : il faudrait ~45~ h et ~65~ feuilles. **$(25\,;12)$ ne l'est pas** : il faudrait ~62~ feuilles.

   b. On ne peut pas fabriquer un nombre négatif de sacs : $x\geqslant0$ et $y\geqslant0$. Chaque sac demande ~1~ h, et on dispose de ~40~ h : $x+y\leqslant40$. Un grand sac demande ~2~ feuilles, un petit sac ~1~ feuille, et on dispose de ~60~ feuilles : $2x+y\leqslant60$. Chaque grand sac demande un fermoir, et il y en a ~25~ : $x\leqslant25$.

   c. On isole ~y~ dans les inégalités : $y\leqslant-x+40$ et $y\leqslant-2x+60$. **Les points cherchés sont donc au-dessous des deux premières droites, ou dessus.** Ils sont aussi à gauche de la droite verticale d'équation ~x=25~, ou dessus, et ils ne sont ni à gauche de l'axe des ordonnées ni au-dessous de l'axe des abscisses. Contrôle avec $(10\,;20)$, qui est possible : il est bien dans la région colorée.

      ```figure
      fenetre: -6 ; 50 ; -6 ; 66
      taille: grande
      axes: oui
      grille: 5
      graduations: 10
      description: Les droites d'équations x + y = 40, 2x + y = 60 et x = 25. La région possible est le polygone coloré de sommets (0 ; 0), (25 ; 0), (25 ; 10), (20 ; 20) et (0 ; 40).
      ---
      polygone(point(0, 0, visible=faux), point(25, 0, visible=faux), point(25, 10, visible=faux), point(20, 20, visible=faux), point(0, 40, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      droite(point(0, 40, visible=faux), point(40, 0, visible=faux), couleur="orange", epaisseur=2)
      droite(point(0, 60, visible=faux), point(30, 0, visible=faux), couleur="vert", epaisseur=2)
      droite(point(25, 0, visible=faux), point(25, 10, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
      point(0, 0, couleur="noir", etiquette="aucune")
      point(25, 0, couleur="noir", etiquette="aucune")
      point(25, 10, couleur="noir", etiquette="aucune")
      point(20, 20, couleur="noir", etiquette="aucune")
      point(0, 40, couleur="noir", etiquette="aucune")
      texte(16.3, 47, "2x + y = 60", couleur="vert")
      texte(41, 11, "x + y = 40", couleur="orange")
      texte(30.5, 62, "x = 25", couleur="gris")
      texte(18.5, 8.5, "(25 ; 10)")
      texte(13.5, 18, "(20 ; 20)")
      ```

      Les fabrications possibles sont les points de cette région dont les deux coordonnées sont entières.

   d. On lit cinq sommets. On justifie leurs coordonnées.

      - $(0\,;0)$ est l'origine.
      - $(25\,;0)$ est sur la droite d'équation ~x=25~ et sur l'axe des abscisses.
      - $(25\,;10)$ : sur la droite d'équation $y=-2x+60$, si ~x=25~, alors $y=-50+60=10$.
      - $(20\,;20)$ : à l'intersection des droites d'équations $y=-x+40$ et $y=-2x+60$, on a $-x+40=-2x+60$, donc ~x=20~, puis $y=-20+40=20$.
      - $(0\,;40)$ : sur la droite d'équation $y=-x+40$, si ~x=0~, alors ~y=40~.

2.
   a. **Le bénéfice est ~50x+30y~.** Pour ~600~ €, on isole ~y~ dans ~50x+30y=600~ :

      $$\begin{align*} 30y &= -50x+600 \\ y &= -\dfrac{5}{3}x+20 \end{align*}$$

      De même, pour ~900~ € : $y=-\dfrac{5}{3}x+30$. **Les deux droites ont la même pente, $-\dfrac{5}{3}$, et des ordonnées à l'origine différentes : elles sont parallèles.**

   b. Quand la règle glisse vers le haut, le bénéfice augmente. **Le dernier sommet touché semble être $(20\,;20)$.**

      ```figure
      fenetre: -6 ; 50 ; -6 ; 66
      taille: grande
      axes: oui
      grille: 5
      graduations: 10
      description: La région possible et trois droites parallèles, marquées 600 €, 900 € et 1600 €. La plus haute touche la région au seul point (20 ; 20).
      ---
      polygone(point(0, 0, visible=faux), point(25, 0, visible=faux), point(25, 10, visible=faux), point(20, 20, visible=faux), point(0, 40, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      droite(point(0, 20, visible=faux), point(12, 0, visible=faux), couleur="orange", trait="tirets", epaisseur=2)
      droite(point(0, 30, visible=faux), point(18, 0, visible=faux), couleur="orange", trait="tirets", epaisseur=2)
      droite(point(20, 20, visible=faux), point(32, 0, visible=faux), couleur="orange", epaisseur=3)
      point(20, 20, couleur="noir", etiquette="aucune")
      texte(4.9, 4, "600 €", couleur="orange")
      texte(20.5, 4, "900 €", couleur="orange")
      texte(17, 37, "1600 €", couleur="orange")
      texte(26.5, 21, "(20 ; 20)")
      ```

      Cela s'explique par les pentes. La droite de pente $-\dfrac{5}{3}$ est plus raide que le côté de pente ~-1~, mais moins raide que le côté de pente ~-2~. Elle quitte donc la région au sommet commun à ces deux côtés.

   c. On remplace ~x~ et ~y~ dans ~50x+30y~.

      | sommet | bénéfice (€) |
      | --- | --- |
      | $(0\,;0)$ | $0$ |
      | $(25\,;0)$ | $1250$ |
      | $(25\,;10)$ | $1550$ |
      | $(20\,;20)$ | $1600$ |
      | $(0\,;40)$ | $1200$ |

      Le plus grand bénéfice est atteint en un sommet. **La meilleure fabrication est donc de ~20~ grands sacs et ~20~ petits sacs, pour ~1600~ €.** Ces nombres sont entiers : cette fabrication est réalisable.

3.
   a. On développe le membre de droite :

      $$\begin{align*} &10(x+y)+20(2x+y) \\ &= 10x+10y+40x+20y \\ &= 50x+30y \end{align*}$$

   b. La fabrication est possible, donc $x+y\leqslant40$ et $2x+y\leqslant60$. On multiplie ces inégalités par ~10~ et par ~20~, qui sont positifs, puis on ajoute :

      $$\begin{align*} 50x+30y &\leqslant 10\times40+20\times60 \\ 50x+30y &\leqslant 1600 \end{align*}$$

      **Le bénéfice ne dépasse jamais ~1600~ €.**

   c. Si ~x+y~ était plus petit que ~40~, ou ~2x+y~ plus petit que ~60~, le bénéfice serait strictement inférieur à ~1600~ €. Il faut donc ~x+y=40~ et ~2x+y=60~. D'après la question 1) d), cela donne ~x=20~ et ~y=20~. Réciproquement, cette fabrication est possible et rapporte $50\times20+30\times20=1600$. **Le bénéfice de ~1600~ € est atteint seulement pour ~20~ grands sacs et ~20~ petits sacs.** Cette fois, la preuve n'utilise aucun graphique.

4.
   a. Le bénéfice est maintenant ~70x+30y~. Les fabrications possibles ne changent pas.

      | sommet | bénéfice (€) |
      | --- | --- |
      | $(0\,;0)$ | $0$ |
      | $(25\,;0)$ | $1750$ |
      | $(25\,;10)$ | $2050$ |
      | $(20\,;20)$ | $2000$ |
      | $(0\,;40)$ | $1200$ |

      **La meilleure fabrication est maintenant de ~25~ grands sacs et ~10~ petits sacs, pour ~2050~ €.** On a changé de sommet : les droites de même bénéfice ont pour pente $-\dfrac{7}{3}$, et elles sont plus raides que le côté de pente ~-2~.

   b. Le bénéfice est ~60x+30y~, et $30(2x+y)=60x+30y$. Comme $2x+y\leqslant60$, il ne dépasse pas $30\times60=1800$. Il est égal à ~1800~ € quand ~2x+y=60~, c'est-à-dire $y=60-2x$.

      Il reste à respecter les autres contraintes. On a $x+y=60-x$, donc $x+y\leqslant40$ équivaut à $x\geqslant20$. De plus, $x\leqslant25$. Comme ~x~ est entier, il vaut ~20~, ~21~, ~22~, ~23~, ~24~ ou ~25~.

      **Le plus grand bénéfice est ~1800~ €. Il est atteint par six fabrications : $(20\,;20)$, $(21\,;18)$, $(22\,;16)$, $(23\,;14)$, $(24\,;12)$ et $(25\,;10)$.**

      ```figure
      fenetre: 14 ; 31 ; 6 ; 24
      taille: moyenne
      axes: non
      grille: 1
      description: Un agrandissement de la région possible autour du côté qui joint (20 ; 20) à (25 ; 10). Six points à coordonnées entières sont marqués sur ce côté.
      ---
      zone(point(14, 6, visible=faux), point(25, 6, visible=faux), point(25, 10, visible=faux), point(20, 20, visible=faux), point(16, 24, visible=faux), point(14, 24, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
      segment(point(25, 6, visible=faux), point(25, 10, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(20, 20, visible=faux), point(16, 24, visible=faux), couleur="bleu", epaisseur=2)
      droite(point(20, 20, visible=faux), point(25, 10, visible=faux), couleur="orange", epaisseur=3)
      point(20, 20, couleur="noir", etiquette="aucune")
      point(21, 18, couleur="noir", etiquette="aucune")
      point(22, 16, couleur="noir", etiquette="aucune")
      point(23, 14, couleur="noir", etiquette="aucune")
      point(24, 12, couleur="noir", etiquette="aucune")
      point(25, 10, couleur="noir", etiquette="aucune")
      texte(22.2, 20.3, "(20 ; 20)")
      texte(23.2, 18.3, "(21 ; 18)")
      texte(24.2, 16.3, "(22 ; 16)")
      texte(25.2, 14.3, "(23 ; 14)")
      texte(26.2, 12.3, "(24 ; 12)")
      texte(27.2, 10.3, "(25 ; 10)")
      ```

      Les droites de même bénéfice ont ici la même pente que le côté qui joint $(20\,;20)$ à $(25\,;10)$. Le dernier contact est ce côté entier.

5.
   a. L'égalité de la question 3) a) est toujours vraie. Maintenant $x+y\leqslant41$, donc :

      $$\begin{align*} 50x+30y &\leqslant 10\times41+20\times60 \\ 50x+30y &\leqslant 1610 \end{align*}$$

      Pour atteindre ~1610~ €, il faut ~x+y=41~ et ~2x+y=60~. On a alors $-x+41=-2x+60$, donc ~x=19~, puis $y=-19+41=22$. Cette fabrication demande ~41~ h, ~60~ feuilles et ~19~ fermoirs : elle est possible. **Le plus grand bénéfice est ~1610~ €, avec ~19~ grands sacs et ~22~ petits sacs.**

   b. Cette fois, $x+y\leqslant40$ et $2x+y\leqslant61$ :

      $$\begin{align*} 50x+30y &\leqslant 10\times40+20\times61 \\ 50x+30y &\leqslant 1620 \end{align*}$$

      Pour atteindre ~1620~ €, il faut $-x+40=-2x+61$, donc ~x=21~, puis $y=-21+40=19$. Cette fabrication demande ~40~ h, ~61~ feuilles et ~21~ fermoirs : elle est possible. **Le plus grand bénéfice est ~1620~ €, avec ~21~ grands sacs et ~19~ petits sacs.**

   c. **Une heure de plus rapporte ~10~ €, et une feuille de cuir de plus rapporte ~20~ €.** Ce sont les nombres ~10~ et ~20~ de l'égalité de la question 3) a). Ils disent ce que vaut, pour l'atelier, une unité de chaque ressource.

      **Un fermoir de plus ne rapporte rien.** La meilleure fabrication utilise ~20~ fermoirs sur ~25~ : il en reste déjà ~5~.

      Cette méthode s'appelle la **programmation linéaire**. Elle sert à organiser des usines, des transports ou des plannings, avec parfois des milliers d'inconnues : l'ordinateur remplace alors le dessin.
