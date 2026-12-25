James Garfield, alors élu au Congrès américain, a publié en 1876 une démonstration du théorème de Pythagore. Il est devenu président des États-Unis en 1881.

**Règle du jeu.** On fait comme si on ne connaissait pas encore le théorème de Pythagore : il est interdit de l'utiliser avant de l'avoir démontré.

On appelle $T$ un triangle rectangle. Les côtés de son angle droit mesurent ~a~ et ~b~, et son hypoténuse mesure ~c~.

1. La démonstration de Garfield. Le quadrilatère $ABCD$ est un trapèze. Les points $A$, $E$ et $D$ sont alignés.

   ```figure
   fenetre: -0.8 ; 5.6 ; -0.8 ; 3.6
   taille: moyenne
   description: Un trapèze ABCD, avec des angles droits en A et en D. Le point E est sur le côté AD. Les triangles ABE et DEC sont en bleu, le triangle BEC en orange. Longueurs marquées : AB = a, AE = b, ED = a, DC = b.
   ---
   polygone(point(0, 0, visible=faux), point(1.8, 0, visible=faux), point(0, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   polygone(point(1.8, 0, visible=faux), point(4.8, 0, visible=faux), point(4.8, 1.8, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   polygone(point(1.8, 0, visible=faux), point(4.8, 1.8, visible=faux), point(0, 3, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.2, epaisseur=2)
   angle(point(1.8, 0, visible=faux), point(0, 0, visible=faux), point(0, 3, visible=faux), marque="carre", couleur="noir")
   angle(point(1.8, 0, visible=faux), point(4.8, 0, visible=faux), point(4.8, 1.8, visible=faux), marque="carre", couleur="noir")
   A = point(0, 0, etiquette="bas-gauche")
   E = point(1.8, 0, etiquette="bas")
   D = point(4.8, 0, etiquette="bas-droite")
   B = point(0, 3, etiquette="haut-gauche")
   C = point(4.8, 1.8, etiquette="haut-droite")
   texte(-0.3, 1.5, "a")
   texte(0.9, -0.32, "b")
   texte(3.3, -0.32, "a")
   texte(5.1, 0.9, "b")
   ```

   a. Montrer que ~EB=EC=c~ et que l'angle $BEC$ est droit.
   b. Calculer l'aire du trapèze de deux façons : avec la diagonale $[BD]$, puis avec les trois triangles de la figure. En déduire que ~a^2+b^2=c^2~.
2. Une autre démonstration, au choix. Chaque figure contient quatre copies de $T$. Dans la première, elles sont placées dans les coins d'un carré. Dans la seconde, où ~a>b~, elles entourent un petit carré.

   ```figure
   fenetre: -0.7 ; 5.5 ; -0.7 ; 5.5
   taille: petite
   description: Un grand carré. Dans chaque coin, un triangle rectangle bleu dont les côtés de l'angle droit mesurent a et b. Au centre reste un quadrilatère orange.
   ---
   polygone(point(0, 0, visible=faux), point(1.8, 0, visible=faux), point(0, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   polygone(point(1.8, 0, visible=faux), point(4.8, 0, visible=faux), point(4.8, 1.8, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   polygone(point(4.8, 1.8, visible=faux), point(4.8, 4.8, visible=faux), point(3, 4.8, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   polygone(point(3, 4.8, visible=faux), point(0, 4.8, visible=faux), point(0, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
   polygone(point(1.8, 0, visible=faux), point(4.8, 1.8, visible=faux), point(3, 4.8, visible=faux), point(0, 3, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.2, epaisseur=2)
   angle(point(1.8, 0, visible=faux), point(0, 0, visible=faux), point(0, 3, visible=faux), marque="carre", couleur="noir")
   angle(point(1.8, 0, visible=faux), point(4.8, 0, visible=faux), point(4.8, 1.8, visible=faux), marque="carre", couleur="noir")
   angle(point(4.8, 1.8, visible=faux), point(4.8, 4.8, visible=faux), point(3, 4.8, visible=faux), marque="carre", couleur="noir")
   angle(point(3, 4.8, visible=faux), point(0, 4.8, visible=faux), point(0, 3, visible=faux), marque="carre", couleur="noir")
   texte(0.9, -0.3, "b")
   texte(3.3, -0.3, "a")
   texte(5.1, 0.9, "b")
   texte(5.1, 3.3, "a")
   texte(1.5, 5.1, "a")
   texte(3.9, 5.1, "b")
   texte(-0.3, 1.5, "a")
   texte(-0.3, 3.9, "b")
   ```

   ```figure
   fenetre: -0.8 ; 5.6332 ; -0.8 ; 5.6332
   taille: petite
   description: Un carré de côté c. Quatre triangles rectangles bleus ont chacun un côté du carré comme hypoténuse. Sur celui du bas, plus foncé, les côtés de l'angle droit sont marqués a et b. Au centre reste un petit carré orange.
   ---
   polygone(point(4.0056, 1.8207, visible=faux), point(3.0125, 4.0056, visible=faux), point(0.8276, 3.0125, visible=faux), point(1.8207, 0.8276, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=2)
   polygone(point(4.8332, 0, visible=faux), point(4.8332, 4.8332, visible=faux), point(3.0125, 4.0056, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.2, epaisseur=2)
   polygone(point(4.8332, 4.8332, visible=faux), point(0, 4.8332, visible=faux), point(0.8276, 3.0125, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.2, epaisseur=2)
   polygone(point(0, 4.8332, visible=faux), point(0, 0, visible=faux), point(1.8207, 0.8276, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.2, epaisseur=2)
   polygone(point(0, 0, visible=faux), point(4.8332, 0, visible=faux), point(4.0056, 1.8207, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.45, epaisseur=2)
   angle(point(0, 0, visible=faux), point(4.0056, 1.8207, visible=faux), point(4.8332, 0, visible=faux), marque="carre", couleur="noir")
   angle(point(4.8332, 0, visible=faux), point(3.0125, 4.0056, visible=faux), point(4.8332, 4.8332, visible=faux), marque="carre", couleur="noir")
   angle(point(4.8332, 4.8332, visible=faux), point(0.8276, 3.0125, visible=faux), point(0, 4.8332, visible=faux), marque="carre", couleur="noir")
   angle(point(0, 4.8332, visible=faux), point(1.8207, 0.8276, visible=faux), point(0, 0, visible=faux), marque="carre", couleur="noir")
   texte(2.4166, -0.35, "c")
   texte(5.1832, 2.4166, "c")
   texte(2.4166, 5.1832, "c")
   texte(-0.35, 2.4166, "c")
   texte(2.1328, 0.6404, "a")
   texte(4.1494, 0.7904, "b")
   ```

   Choisir une des deux figures et s'en servir pour démontrer que ~a^2+b^2=c^2~.
3. Fabriquer des triangles rectangles. Soit ~m~ et ~n~ deux entiers, avec ~m>n>0~.
   a. Montrer que ~(m^2-n^2)^2+(2mn)^2=(m^2+n^2)^2~.
   b. En déduire trois triangles rectangles dont les côtés sont des entiers, et qui ne sont pas des agrandissements l'un de l'autre.
