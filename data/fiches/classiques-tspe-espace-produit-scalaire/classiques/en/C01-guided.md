The retroreflectors on bicycles and cars send light back towards its source, wherever it comes from. They are made of small corners formed by three plane mirrors, each perpendicular to the other two.

**Law of reflection**: a ray with direction vector $\vec{u}$ hits a mirror with unit normal vector $\vec{n}$. We write $\vec{u}=(\vec{u}\cdot\vec{n})\,\vec{n}+\vec{t}$. The mirror keeps $\vec{t}$ and changes the sign of the other term. So the reflected ray has direction vector:

$$\vec{r}=\vec{u}-2(\vec{u}\cdot\vec{n})\,\vec{n}$$

The coordinate system $(O\,;\vec{i},\vec{j},\vec{k})$ is orthonormal.

1. Study the law of reflection.
   a. Show that $\vec{t}$ is orthogonal to $\vec{n}$.
   b. Show that $\vec{r}\cdot\vec{n}=-\vec{u}\cdot\vec{n}$ and that $\|\vec{r}\|=\|\vec{u}\|$.
2. The three mirrors are the planes $(O\,;\vec{i},\vec{j})$, $(O\,;\vec{j},\vec{k})$ and $(O\,;\vec{k},\vec{i})$. A ray arrives with direction vector $\vec{u}\begin{pmatrix}a\\b\\c\end{pmatrix}$.
   a. It hits the mirror $(O\,;\vec{i},\vec{j})$. Give the coordinates of the direction vector of the reflected ray.
   b. The ray hits the three mirrors, one after the other. What is its direction when it leaves? Does the order of the mirrors matter?
   c. Would the two mirrors $(O\,;\vec{j},\vec{k})$ and $(O\,;\vec{k},\vec{i})$ be enough?
3. The unit is the centimetre. A ray starts from $A(5\,;4\,;6)$ with direction vector $\vec{u}\begin{pmatrix}-1\\-1\\-2\end{pmatrix}$. It hits the mirrors at $P(2\,;1\,;0)$, $Q(1\,;0\,;2)$ and $R(0\,;1\,;4)$, then passes through $S(1\,;2\,;6)$.

   ```figure
   fenetre: -1.7 ; 4.3 ; -2.9 ; 5.7
   taille: grande
   description: The corner formed by three mirrors, in blue: the floor and two walls. The ray, in orange, starts from A, hits the floor at P, one wall at Q, the other wall at R, then passes through S.
   ---
   polygone(point(0, 0, visible=faux), point(-1.294, -2.041, visible=faux), point(2.57, -2.479, visible=faux), point(3.864, -0.438, visible=faux), couleur="gris", remplissage="bleu", opacite_fond=0.3, epaisseur=1)
   polygone(point(0, 0, visible=faux), point(-1.294, -2.041, visible=faux), point(-1.294, 3.397, visible=faux), point(0, 5.438, visible=faux), couleur="gris", remplissage="bleu", opacite_fond=0.18, epaisseur=1)
   polygone(point(0, 0, visible=faux), point(3.864, -0.438, visible=faux), point(3.864, 5, visible=faux), point(0, 5.438, visible=faux), couleur="gris", remplissage="bleu", opacite_fond=0.08, epaisseur=1)
   O = point(0, 0, etiquette="haut-gauche")
   A = point(2.57, 2.959, etiquette="droite")
   P = point(0.448, -0.926, etiquette="bas-droite")
   Q = point(-0.259, 1.404, etiquette="gauche")
   R = point(0.966, 3.516, etiquette="haut-gauche")
   S = point(1.673, 4.811, etiquette="haut-droite")
   segment(point(2.57, 2.959, visible=faux), point(2.57, -2.479, visible=faux), couleur="gris", trait="tirets")
   segment(A, P, couleur="orange", epaisseur=2)
   vecteur(A, point(1.297, 0.628, visible=faux), couleur="orange", epaisseur=2)
   segment(P, Q, couleur="orange", epaisseur=2)
   vecteur(P, point(0.024, 0.472, visible=faux), couleur="orange", epaisseur=2)
   segment(Q, R, couleur="orange", epaisseur=2)
   vecteur(Q, point(0.476, 2.671, visible=faux), couleur="orange", epaisseur=2)
   segment(R, S, couleur="orange", epaisseur=2)
   vecteur(R, point(1.39, 4.293, visible=faux), couleur="orange", epaisseur=2)
   vecteur(O, point(-0.259, -0.408, visible=faux), couleur="noir", epaisseur=2)
   texte(-0.309, -0.658, "i⃗")
   vecteur(O, point(0.966, -0.109, visible=faux), couleur="noir", epaisseur=2)
   texte(1.166, -0.389, "j⃗")
   vecteur(O, point(0, 0.906, visible=faux), couleur="noir", epaisseur=2)
   texte(-0.25, 0.906, "k⃗")
   ```

   a. Check that $\overrightarrow{AP}=3\vec{u}$. Calculate the coordinates of $\overrightarrow{PQ}$, $\overrightarrow{QR}$ and $\overrightarrow{RS}$.
   b. On which mirror does each of the points ~P~, ~Q~ and ~R~ lie? Check that the direction changes as expected each time.
4. The ray leaves parallel to the incoming ray, but slightly to one side.
   a. Find the coordinates of the orthogonal projection ~H~ of ~R~ onto the line $(AP)$. Deduce the distance between the lines $(AP)$ and $(RS)$.
   b. In the same way, calculate the distance from the corner ~O~ to the line $(AP)$. What do you notice?
5. The corner is now tilted. Its mirrors have unit normal vectors $\vec{n}_1$, $\vec{n}_2$ and $\vec{n}_3$, each orthogonal to the other two.
   a. Justify the following equality:

      $$\vec{u}=(\vec{u}\cdot\vec{n}_1)\,\vec{n}_1+(\vec{u}\cdot\vec{n}_2)\,\vec{n}_2+(\vec{u}\cdot\vec{n}_3)\,\vec{n}_3$$

   b. What does $\vec{u}$ become after the first mirror? After all three? Conclude.
6. In 1969, the Apollo 11 mission placed a panel of retroreflectors on the Moon. A laser flash sent from the Earth comes back after ~2.56~ s. Light travels $299\,792\,458$ metres per second. Calculate the distance from the Earth to the Moon, to the nearest thousand kilometres.
