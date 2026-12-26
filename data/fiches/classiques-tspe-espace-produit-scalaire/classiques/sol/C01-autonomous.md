On décompose le vecteur directeur selon les normales des trois miroirs : chaque miroir change le signe d'un seul terme.

1. Les vecteurs $\vec{n}_1$, $\vec{n}_2$ et $\vec{n}_3$ sont unitaires et deux à deux orthogonaux : ils forment une base orthonormée de l'espace. On peut donc écrire $\vec{u}=x\,\vec{n}_1+y\,\vec{n}_2+z\,\vec{n}_3$, avec ~x~, ~y~ et ~z~ réels.

   On calcule $\vec{u}\cdot\vec{n}_1=x$. Le miroir de normale $\vec{n}_1$ transforme donc $\vec{u}$ en $\vec{u}-2x\,\vec{n}_1$ : il change ~x~ en ~-x~ et garde ~y~ et ~z~. De même, le miroir de normale $\vec{n}_2$ ne change que le signe de ~y~, et celui de normale $\vec{n}_3$ que le signe de ~z~.

   Après les trois miroirs, dans n'importe quel ordre, le vecteur directeur est $-x\,\vec{n}_1-y\,\vec{n}_2-z\,\vec{n}_3$, c'est-à-dire $-\vec{u}$. **Le rayon repart parallèlement à lui-même, en sens contraire.**

   Avec deux miroirs seulement, de normales $\vec{n}_1$ et $\vec{n}_2$, on obtient $-x\,\vec{n}_1-y\,\vec{n}_2+z\,\vec{n}_3$. Ce vecteur est égal à $-\vec{u}$ seulement si ~z=0~. **Deux miroirs ne suffisent pas**, sauf pour les rayons orthogonaux à $\vec{n}_3$.

2. Un point ~M~ du rayon vérifie $\overrightarrow{AM}=t\,\vec{u}$ avec $t\geqslant0$, donc $M(5-t\,;4-t\,;6-2t)$. Les coordonnées s'annulent pour ~t=5~, ~t=4~ et ~t=3~. La troisième s'annule la première, pour ~t=3~ : **$P(2\,;1\,;0)$**, sur le miroir $(O\,;\vec{i},\vec{j})$. La troisième coordonnée du vecteur directeur change de signe.

   Le rayon repart de ~P~ avec le vecteur $\begin{pmatrix}-1\\-1\\2\end{pmatrix}$, et passe par les points $(2-t\,;1-t\,;2t)$. La deuxième coordonnée s'annule la première, pour ~t=1~ : **$Q(1\,;0\,;2)$**, sur le miroir $(O\,;\vec{k},\vec{i})$.

   Le rayon repart de ~Q~ avec le vecteur $\begin{pmatrix}-1\\1\\2\end{pmatrix}$, et passe par les points $(1-t\,;t\,;2+2t)$. La première coordonnée s'annule pour ~t=1~ : **$R(0\,;1\,;4)$**, sur le miroir $(O\,;\vec{j},\vec{k})$.

   Le rayon sort de ~R~ avec **le vecteur directeur $\begin{pmatrix}1\\1\\2\end{pmatrix}$, qui est bien $-\vec{u}$**. Il passe par exemple par $S(1\,;2\,;6)$.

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

3. **Distance entre les deux droites.** Elles sont parallèles : c'est la distance de ~R~ à $(AP)$. On note ~H~ le projeté orthogonal de ~R~ sur $(AP)$, avec $\overrightarrow{PH}=\lambda\vec{u}$. Comme $\overrightarrow{HR}=\overrightarrow{PR}-\lambda\vec{u}$ est orthogonal à $\vec{u}$ :

   $$\lambda=\dfrac{\overrightarrow{PR}\cdot\vec{u}}{\|\vec{u}\|^2}$$

   Avec $\overrightarrow{PR}\begin{pmatrix}-2\\0\\4\end{pmatrix}$, on trouve $\lambda=\dfrac{2-8}{6}=-1$. Donc $H(3\,;2\,;2)$ et $\overrightarrow{HR}\begin{pmatrix}-3\\-1\\2\end{pmatrix}$ : **la distance est $\sqrt{14}$ cm, soit environ ~3.74~ cm**.

   **Distance de ~O~ à la droite $(AP)$.** On note ~G~ le projeté orthogonal de ~O~. Comme $\overrightarrow{PO}\begin{pmatrix}-2\\-1\\0\end{pmatrix}$, on a $\overrightarrow{PO}\cdot\vec{u}=3$. Donc $\overrightarrow{PG}=\dfrac{1}{2}\vec{u}$ et $G(1.5\,;0.5\,;-1)$. Ainsi :

   $$\begin{align*} OG &= \sqrt{2.25+0.25+1} \\ &= \sqrt{3.5} \\ &= \dfrac{\sqrt{14}}{2} \end{align*}$$

   **Le décalage est le double de la distance de ~O~ à $(AP)$.**

   **Explication.** À chaque miroir, la droite du rayon réfléchi est la symétrique de celle du rayon d'arrivée par rapport au plan du miroir. Ces symétries changent chacune le signe d'une coordonnée. L'une après l'autre, elles envoient le point $(x\,;y\,;z)$ sur $(-x\,;-y\,;-z)$. La droite de sortie est donc la symétrique de $(AP)$ par rapport à ~O~. **Le point ~O~ est à mi-chemin entre les deux droites**, d'où le facteur ~2~.
