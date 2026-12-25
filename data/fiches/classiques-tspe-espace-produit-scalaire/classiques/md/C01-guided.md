Les catadioptres des vélos et des voitures renvoient la lumière vers sa source, d'où qu'elle vienne. Ils sont faits de petits coins formés de trois miroirs plans, deux à deux perpendiculaires.

**Loi de la réflexion** : un rayon de vecteur directeur $\vec{u}$ touche un miroir de vecteur normal unitaire $\vec{n}$. On écrit $\vec{u}=(\vec{u}\cdot\vec{n})\,\vec{n}+\vec{t}$. Le miroir garde $\vec{t}$ et change le signe de l'autre terme. Le rayon réfléchi a donc pour vecteur directeur :

$$\vec{r}=\vec{u}-2(\vec{u}\cdot\vec{n})\,\vec{n}$$

Le repère $(O\,;\vec{i},\vec{j},\vec{k})$ est orthonormé.

1. Étudier la loi de la réflexion.
   a. Montrer que $\vec{t}$ est orthogonal à $\vec{n}$.
   b. Montrer que $\vec{r}\cdot\vec{n}=-\vec{u}\cdot\vec{n}$ et que $\|\vec{r}\|=\|\vec{u}\|$.
2. Les trois miroirs sont les plans $(O\,;\vec{i},\vec{j})$, $(O\,;\vec{j},\vec{k})$ et $(O\,;\vec{k},\vec{i})$. Un rayon arrive avec le vecteur directeur $\vec{u}\begin{pmatrix}a\\b\\c\end{pmatrix}$.
   a. Il touche le miroir $(O\,;\vec{i},\vec{j})$. Donner les coordonnées du vecteur directeur du rayon réfléchi.
   b. Le rayon touche les trois miroirs, l'un après l'autre. Quelle est sa direction à la sortie ? L'ordre des miroirs compte-t-il ?
   c. Les deux miroirs $(O\,;\vec{j},\vec{k})$ et $(O\,;\vec{k},\vec{i})$ suffiraient-ils ?
3. L'unité est le centimètre. Un rayon part de $A(5\,;4\,;6)$ avec le vecteur directeur $\vec{u}\begin{pmatrix}-1\\-1\\-2\end{pmatrix}$. Il touche les miroirs en $P(2\,;1\,;0)$, $Q(1\,;0\,;2)$ et $R(0\,;1\,;4)$, puis passe par $S(1\,;2\,;6)$.

   ```figure
   fenetre: -1.7 ; 4.3 ; -2.9 ; 5.7
   taille: grande
   description: Le coin formé de trois miroirs, en bleu : le sol et deux murs. Le rayon, en orange, part de A, touche le sol en P, un mur en Q, l'autre mur en R, puis passe par S.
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

   a. Vérifier que $\overrightarrow{AP}=3\vec{u}$. Calculer les coordonnées de $\overrightarrow{PQ}$, $\overrightarrow{QR}$ et $\overrightarrow{RS}$.
   b. Sur quel miroir se trouve chacun des points ~P~, ~Q~ et ~R~ ? Vérifier que la direction change à chaque fois comme prévu.
4. Le rayon ressort parallèle au rayon d'entrée, mais un peu à côté.
   a. Déterminer les coordonnées du projeté orthogonal ~H~ de ~R~ sur la droite $(AP)$. En déduire la distance entre les droites $(AP)$ et $(RS)$.
   b. De même, calculer la distance du coin ~O~ à la droite $(AP)$. Que remarque-t-on ?
5. Le coin est maintenant placé de travers. Ses miroirs ont pour vecteurs normaux unitaires $\vec{n}_1$, $\vec{n}_2$ et $\vec{n}_3$, deux à deux orthogonaux.
   a. Justifier l'égalité suivante :

      $$\vec{u}=(\vec{u}\cdot\vec{n}_1)\,\vec{n}_1+(\vec{u}\cdot\vec{n}_2)\,\vec{n}_2+(\vec{u}\cdot\vec{n}_3)\,\vec{n}_3$$

   b. Que devient $\vec{u}$ après le premier miroir ? Après les trois ? Conclure.
6. En 1969, la mission Apollo 11 a déposé sur la Lune un panneau de catadioptres. Un éclair laser envoyé de la Terre en revient après ~2.56~ s. La lumière parcourt $299\,792\,458$ mètres par seconde. Calculer la distance de la Terre à la Lune, arrondie au millier de kilomètres.
