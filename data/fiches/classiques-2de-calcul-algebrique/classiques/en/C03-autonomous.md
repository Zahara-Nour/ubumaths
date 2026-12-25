In 1876 James Garfield, then a member of the US Congress, published a proof of Pythagoras' theorem. He became President of the United States in 1881.

**Rule of the game.** We act as if we did not know Pythagoras' theorem yet: you are not allowed to use it before it has been proved.

Let $T$ be a right-angled triangle. The sides next to its right angle have lengths ~a~ and ~b~, and its hypotenuse has length ~c~.

1. Garfield's proof. The quadrilateral $ABCD$ is a trapezium. The points $A$, $E$ and $D$ lie on a straight line.

   ```figure
   fenetre: -0.8 ; 5.6 ; -0.8 ; 3.6
   taille: moyenne
   description: A trapezium ABCD, with right angles at A and D. The point E is on the side AD. The triangles ABE and DEC are blue, the triangle BEC is orange. Marked lengths: AB = a, AE = b, ED = a, DC = b.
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

   a. Show that ~EB=EC=c~ and that the angle $BEC$ is a right angle.
   b. Work out the area of the trapezium in two ways: with the diagonal $[BD]$, then with the three triangles in the picture. Deduce that ~a^2+b^2=c^2~.
2. Another proof, of your choice. Each picture contains four copies of $T$. In the first one, they are placed in the corners of a square. In the second one, where ~a>b~, they surround a small square.

   ```figure
   fenetre: -0.7 ; 5.5 ; -0.7 ; 5.5
   taille: petite
   description: A large square. In each corner there is a blue right-angled triangle whose sides next to the right angle are a and b. An orange quadrilateral is left in the middle.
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
   description: A square of side c. Four blue right-angled triangles each have one side of the square as their hypotenuse. On the bottom one, which is darker, the sides next to the right angle are marked a and b. A small orange square is left in the middle.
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

   Choose one of the two pictures and use it to prove that ~a^2+b^2=c^2~.
3. Making right-angled triangles. Let ~m~ and ~n~ be two integers, with ~m>n>0~.
   a. Show that ~(m^2-n^2)^2+(2mn)^2=(m^2+n^2)^2~.
   b. Deduce three right-angled triangles whose sides are whole numbers, and which are not enlargements of one another.
