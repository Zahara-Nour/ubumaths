*Cet exercice est un questionnaire à choix multiples. Pour chaque question, une seule des quatre propositions est exacte. Indiquer sur la copie le numéro de la question et la lettre de la proposition choisie. Aucune justification n'est demandée. Pour chaque question, une réponse exacte rapporte un point. Une réponse fausse, une réponse multiple ou l'absence de réponse ne rapporte ni n'enlève de point. Les questions sont indépendantes.*

On considère le prisme droit $ABFEDCGH$ tel que $AB=AD$.

Sa base $ABFE$ est un trapèze rectangle en $A$, vérifiant $\overrightarrow{BF}\,=\dfrac{1}{2}\overrightarrow{AE}$.

On note $I$ le milieu du segment $[EF]$.

On note $J$ le milieu du segment $[AE]$.

On associe à ce prisme le repère orthonormé $(A\,;\vec{i},\vec{j},\vec{k})$ tel que :

$$\vec{i}=\,\overrightarrow{AB}\ ;\quad\vec{j}=\,\overrightarrow{AD}\ ;\quad\vec{k}=\,\overrightarrow{AJ}$$

```figure
fenetre: -0.9 ; 7.1 ; -1.5 ; 10.5
taille: moyenne
description: Prisme droit en perspective. La face avant ABFE est un trapèze : A en bas à gauche, B en bas à droite, F au-dessus de B, E au-dessus de A, deux fois plus haut que F. La face arrière DCGH est la même, décalée vers la droite et vers le haut. Les arêtes [AD], [DC] et [DH] sont cachées, en tirets. J est le milieu de [AE] et I est le milieu de [EF].
---
A = point(0, 0, etiquette="bas-gauche", visible=faux)
B = point(3.644, -0.643, etiquette="bas-droite", visible=faux)
C = point(6.147, 0.369, etiquette="haut-droite", visible=faux)
D = point(2.503, 1.011, etiquette="haut-droite", visible=faux)
E = point(0, 8.6, etiquette="haut-gauche", visible=faux)
F = point(3.644, 3.657, etiquette="haut", visible=faux)
G = point(6.147, 4.669, etiquette="haut-droite", visible=faux)
H = point(2.503, 9.611, etiquette="haut-gauche", visible=faux)
I = point(1.822, 6.129, couleur="noir", etiquette="aucune")
texte(1.822, 6.6, "I")
J = point(0, 4.3, couleur="noir", etiquette="aucune")
texte(0.35, 4.3, "J")
s1 = segment(A, B, couleur="noir")
s2 = segment(B, C, couleur="noir")
s3 = segment(C, G, couleur="noir")
s4 = segment(G, H, couleur="noir")
s5 = segment(H, E, couleur="noir")
s6 = segment(E, A, couleur="noir")
s7 = segment(E, F, couleur="noir")
s8 = segment(F, B, couleur="noir")
s9 = segment(F, G, couleur="noir")
t1 = segment(A, D, couleur="noir", trait="tirets")
t2 = segment(D, H, couleur="noir", trait="tirets")
t3 = segment(D, C, couleur="noir", trait="tirets")
texte(-0.45, -0.35, "A")
texte(3.8, -1.1, "B")
texte(6.55, 0.55, "C")
texte(2.9, 1.35, "D")
texte(-0.4, 8.9, "E")
texte(3.75, 4.15, "F")
texte(6.55, 4.95, "G")
texte(2.2, 9.95, "H")
```

1. On donne les coordonnées de quatre vecteurs dans la base $(\vec{i},\vec{j},\vec{k})$. Lequel est un vecteur normal au plan $(ABG)$ ?
   1. $\begin{pmatrix}1\\1\\1\end{pmatrix}$
   2. $\begin{pmatrix}-1\\1\\1\end{pmatrix}$
   3. $\begin{pmatrix}0\\-1\\1\end{pmatrix}$
   4. $\begin{pmatrix}0\\0\\1\end{pmatrix}$
2. Parmi les droites suivantes, laquelle est parallèle à la droite $(IJ)$ ?
   1. $(DG)$
   2. $(BD)$
   3. $(AG)$
   4. $(FG)$
3. Quels vecteurs forment une base de l'espace ?
   1. $\left(\overrightarrow{AB}\,;\,\overrightarrow{CG}\right)$
   2. $\left(\overrightarrow{AB}\,;\,\overrightarrow{AC}\,;\,\overrightarrow{AD}\right)$
   3. $\left(\overrightarrow{DA}\,;\,\overrightarrow{DC}\,;\,\overrightarrow{DG}\right)$
   4. $\left(\overrightarrow{CA}\,;\,\overrightarrow{CG}\,;\,\overrightarrow{CE}\right)$
4. Une décomposition du vecteur $\overrightarrow{AG}$ comme somme de plusieurs vecteurs **deux à deux orthogonaux** est :
   1. $\overrightarrow{AG}\,=\,\overrightarrow{AB}\,+\overrightarrow{HG}$
   2. $\overrightarrow{AG}\,=\,\overrightarrow{AB}\,+\overrightarrow{AD}\,+\overrightarrow{AJ}$
   3. $\overrightarrow{AG}\,=\,\overrightarrow{AB}\,+\overrightarrow{BJ}\,+\overrightarrow{JG}$
   4. $\overrightarrow{AG}\,=\,\overrightarrow{AD}\,+\overrightarrow{DH}\,+\overrightarrow{HG}$
5. Le volume du prisme droit $ABFEDCGH$ est égal à :
   1. $\dfrac{5}{8}$
   2. $\dfrac{8}{5}$
   3. $\dfrac{3}{2}$
   4. $2$
