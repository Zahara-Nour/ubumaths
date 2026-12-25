Trois droites tracées au hasard ne passent presque jamais par un même point. Trois points placés au hasard ne sont presque jamais alignés. Dans un triangle, un même petit calcul permet de reconnaître ces deux situations.

Le premier résultat porte le nom de Giovanni Ceva, mathématicien italien du XVIIᵉ siècle. Le second porte celui de Ménélaüs d'Alexandrie, mathématicien grec qui vivait vers l'an 100.

Soit $ABC$ un triangle non aplati. Le point $P$ est sur la droite $(BC)$, le point $Q$ sur la droite $(CA)$ et le point $R$ sur la droite $(AB)$. Ces trois points sont différents de $A$, $B$ et $C$. On dit que des droites sont **concourantes** quand elles passent toutes par un même point.

**Un outil nouveau : le nombre d'un point.** Les points $B$, $P$ et $C$ sont alignés. Les vecteurs $\overrightarrow{BP}$ et $\overrightarrow{PC}$ sont donc colinéaires, et $\overrightarrow{PC}$ n'est pas nul. Il existe alors un seul nombre ~p~ tel que :

$$\overrightarrow{BP}=p\,\overrightarrow{PC}$$

On l'appelle ici le **nombre de $P$**, de $B$ vers $C$.

*Exemples.*

- Si $P$ est le milieu de $[BC]$, alors $\overrightarrow{BP}=\overrightarrow{PC}$, donc ~p=1~.
- Si $\overrightarrow{BP}=\dfrac{2}{3}\overrightarrow{BC}$, alors $\overrightarrow{PC}=\dfrac{1}{3}\overrightarrow{BC}$. Donc $\overrightarrow{BP}=2\,\overrightarrow{PC}$ et ~p=2~.
- Si $B$ est le milieu de $[PC]$, alors $\overrightarrow{PB}=\dfrac{1}{2}\overrightarrow{PC}$. Donc $\overrightarrow{BP}=-\dfrac{1}{2}\overrightarrow{PC}$ et $p=-\dfrac{1}{2}$.

*Le signe.* Si ~p>0~, les vecteurs $\overrightarrow{BP}$ et $\overrightarrow{PC}$ ont le même sens : $P$ est entre $B$ et $C$. Dans ce cas, ~p~ est le quotient des longueurs : $p=\dfrac{BP}{PC}$. Si ~p<0~, les deux vecteurs sont de sens contraires : $P$ est sur la droite $(BC)$, mais en dehors du segment $[BC]$.

Le nombre ~p~ n'est jamais égal à ~0~, car $P$ n'est pas en $B$. Il n'est jamais égal à ~-1~ : sinon on aurait $\overrightarrow{BP}+\overrightarrow{PC}=\vec{0}$, c'est-à-dire $\overrightarrow{BC}=\vec{0}$, et $B$ et $C$ seraient confondus.

*Le nombre fixe le point.* On remplace $\overrightarrow{PC}$ par $\overrightarrow{BC}-\overrightarrow{BP}$ :

$$\begin{align*} \overrightarrow{BP} &= p\,\overrightarrow{BC}-p\,\overrightarrow{BP} \\ (1+p)\,\overrightarrow{BP} &= p\,\overrightarrow{BC} \\ \overrightarrow{BP} &= \dfrac{p}{1+p}\,\overrightarrow{BC} \end{align*}$$

On a pu diviser par ~1+p~, car ~p~ n'est pas égal à ~-1~. Le nombre ~p~ donne donc la position de $P$ : **deux points de $(BC)$ qui ont le même nombre sont confondus**.

*Les trois nombres.* On tourne toujours dans le même sens : de $A$ vers $B$, de $B$ vers $C$, puis de $C$ vers $A$. On note ~p~, ~q~ et ~r~ les nombres des points $P$, $Q$ et $R$ :

$$\begin{align*} \overrightarrow{BP} &= p\,\overrightarrow{PC} \\ \overrightarrow{CQ} &= q\,\overrightarrow{QA} \\ \overrightarrow{AR} &= r\,\overrightarrow{RB} \end{align*}$$

Comme pour $P$, on a $\overrightarrow{CQ}=\dfrac{q}{1+q}\,\overrightarrow{CA}$ et $\overrightarrow{AR}=\dfrac{r}{1+r}\,\overrightarrow{AB}$.

Dans l'autre sens, le nombre devient son inverse. Par exemple, $\overrightarrow{BP}=2\,\overrightarrow{PC}$ donne $\overrightarrow{CP}=\dfrac{1}{2}\overrightarrow{PB}$. De même, $\overrightarrow{BP}=p\,\overrightarrow{PC}$ donne $\overrightarrow{CP}=\dfrac{1}{p}\,\overrightarrow{PB}$.

1. Le théorème de Ceva. On suppose que $P$, $Q$ et $R$ sont entre les sommets : ~p~, ~q~ et ~r~ sont positifs. On suppose aussi que les droites $(AP)$, $(BQ)$ et $(CR)$ se coupent en un même point $O$. On admet que $O$ est entre $A$ et $P$, entre $B$ et $Q$, et entre $C$ et $R$.

   ```figure
   fenetre: -0.9 ; 9.9 ; -0.9 ; 6.8
   taille: moyenne
   description: Un triangle ABC. Le point P est sur le côté [BC], Q sur [CA] et R sur [AB]. Les segments [AP], [BQ] et [CR], en orange, se coupent en un même point O, à l'intérieur du triangle.
   ---
   segment(point(3, 6, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0, 0, visible=faux), point(9, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(9, 0, visible=faux), point(3, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(3, 6, visible=faux), point(5.5, 0, visible=faux), couleur="orange", epaisseur=2)
   segment(point(0, 0, visible=faux), point(7.258, 1.742, visible=faux), couleur="orange", epaisseur=2)
   segment(point(9, 0, visible=faux), point(1.174, 2.348, visible=faux), couleur="orange", epaisseur=2)
   A = point(3, 6, couleur="noir", etiquette="haut")
   B = point(0, 0, couleur="noir", etiquette="bas-gauche")
   C = point(9, 0, couleur="noir", etiquette="bas-droite")
   P = point(5.5, 0, couleur="noir", etiquette="bas")
   Q = point(7.258, 1.742, couleur="noir", etiquette="haut-droite")
   R = point(1.174, 2.348, couleur="noir", etiquette="haut-gauche")
   O = point(5, 1.2, couleur="noir", etiquette="haut-droite")
   ```

   **Comparer deux aires.** Quand deux triangles ont la même hauteur, le rapport de leurs aires est égal au rapport de leurs bases.

   *Exemple.* Deux triangles ont une hauteur de ~4~ cm. Leurs bases mesurent ~6~ cm et ~3~ cm. Leurs aires sont ~12~ cm² et ~6~ cm². Le rapport des aires est ~2~, comme celui des bases.

   En général, l'aire est la moitié du produit de la base par la hauteur. Dans le quotient des deux aires, la moitié et la hauteur se simplifient : il reste le quotient des bases. C'est ce qui arrive quand deux triangles ont un sommet commun et que leurs bases sont sur une même droite.

   a. Démontrer que ~p~ est le rapport de l'aire du triangle $OAB$ à celle du triangle $OCA$. On pourra comparer d'abord les triangles $ABP$ et $ACP$, puis les triangles $OBP$ et $OCP$.
   b. Écrire de même ~q~ et ~r~ comme des quotients d'aires. En déduire que ~pqr=1~. C'est le **théorème de Ceva**.
2. La réciproque. On suppose toujours que $P$, $Q$ et $R$ sont entre les sommets. On sait maintenant que ~pqr=1~, mais on ne sait pas si les trois droites sont concourantes. On admet que $(AP)$ et $(BQ)$ se coupent en un point $O$ à l'intérieur du triangle, et que $(CO)$ coupe le segment $[AB]$ en un point $S$, différent de $A$ et de $B$. Démontrer que $S$ et $R$ sont confondus, puis conclure.
3. Deux conséquences.
   a. Une médiane d'un triangle joint un sommet au milieu du côté opposé. Démontrer que les trois médianes sont concourantes.
   b. Le **cercle inscrit** est le cercle, à l'intérieur du triangle, qui touche chaque côté en un seul point. On note $I$ son centre. Dans cette question, $P$, $Q$ et $R$ sont les points où il touche $[BC]$, $[CA]$ et $[AB]$ ; ils sont entre les sommets. *Rappel :* le rayon qui aboutit à l'un de ces points est perpendiculaire au côté. Démontrer que les longueurs $AR$ et $AQ$ sont égales. En raisonnant de même en $B$ et en $C$, démontrer que les droites $(AP)$, $(BQ)$ et $(CR)$ sont concourantes.
4. Le théorème de Ménélaüs. Une droite $d$ ne passe par aucun sommet du triangle. Elle coupe $(BC)$ en $P$, $(CA)$ en $Q$ et $(AB)$ en $R$.

   ```figure
   fenetre: -3.4 ; 5.2 ; -1 ; 4.4
   taille: moyenne
   description: Un triangle ABC. Une droite d, en rouge, coupe le côté [BC] en P et le côté [CA] en Q. Elle coupe la droite (AB) en R, en dehors du segment [AB], du côté de A.
   ---
   segment(point(-3.2, 0, visible=faux), point(5, 0, visible=faux), couleur="bleu", epaisseur=1)
   segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(4, 0, visible=faux), point(1, 3.5, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(1, 3.5, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-3.2, -0.6, visible=faux), point(3.8, 2.9, visible=faux), couleur="rouge", epaisseur=2)
   A = point(0, 0, couleur="noir", etiquette="bas")
   B = point(4, 0, couleur="noir", etiquette="bas")
   C = point(1, 3.5, couleur="noir", etiquette="haut")
   P = point(2.2, 2.1, couleur="noir", etiquette="aucune")
   Q = point(0.333, 1.167, couleur="noir", etiquette="haut-gauche")
   R = point(-2, 0, couleur="noir", etiquette="bas-droite")
   texte(4.05, 3.1, "d", couleur="rouge")
   texte(2.95, 1.9, "P")
   ```

   **Le théorème de Thalès avec des vecteurs.** Deux droites se coupent en $E$. Les points $F$ et $G$ sont sur la première, les points $H$ et $J$ sur la seconde. Ils sont différents de $E$, et $F$ et $G$ sont différents. On suppose que les droites $(FH)$ et $(GJ)$ sont parallèles.

   ```figure
   fenetre: -0.7 ; 6.9 ; -0.8 ; 3.8
   taille: petite
   description: Deux droites bleues se coupent en E. F et G sont sur la première, H et J sur la seconde. Les droites (FH) et (GJ), en rouge, sont parallèles.
   ---
   segment(point(-0.4, -0.24, visible=faux), point(5.5, 3.3, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-0.4, 0, visible=faux), point(6.6, 0, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(2, 1.2, visible=faux), point(2.4, 0, visible=faux), couleur="rouge", epaisseur=2)
   segment(point(5, 3, visible=faux), point(6, 0, visible=faux), couleur="rouge", epaisseur=2)
   E = point(0, 0, couleur="noir", etiquette="bas")
   F = point(2, 1.2, couleur="noir", etiquette="haut-gauche")
   G = point(5, 3, couleur="noir", etiquette="haut-gauche")
   H = point(2.4, 0, couleur="noir", etiquette="bas")
   J = point(6, 0, couleur="noir", etiquette="bas")
   ```

   Le théorème de Thalès dit que les longueurs vérifient $\dfrac{EF}{EG}=\dfrac{EH}{EJ}$. De plus, si $F$ et $G$ sont du même côté de $E$, alors $H$ et $J$ aussi ; si $E$ est entre $F$ et $G$, il est aussi entre $H$ et $J$. Un même nombre ~k~ convient donc sur les deux droites :

   $$\begin{align*} \overrightarrow{EF} &= k\,\overrightarrow{EG} \\ \overrightarrow{EH} &= k\,\overrightarrow{EJ} \end{align*}$$

   *Exemple.* Si $\overrightarrow{EF}=\dfrac{2}{5}\overrightarrow{EG}$, alors $\overrightarrow{EH}=\dfrac{2}{5}\overrightarrow{EJ}$. Il reste $\overrightarrow{FG}=\dfrac{3}{5}\overrightarrow{EG}$ et $\overrightarrow{HJ}=\dfrac{3}{5}\overrightarrow{EJ}$. Donc $\overrightarrow{EF}=\dfrac{2}{3}\overrightarrow{FG}$ et $\overrightarrow{EH}=\dfrac{2}{3}\overrightarrow{HJ}$ : le nombre de $F$, de $E$ vers $G$, est aussi celui de $H$, de $E$ vers $J$.

   C'est vrai en général. On a $\overrightarrow{FG}=(1-k)\,\overrightarrow{EG}$ et $\overrightarrow{HJ}=(1-k)\,\overrightarrow{EJ}$. Le nombre de $F$ et celui de $H$ sont donc tous les deux égaux à $\dfrac{k}{1-k}$. On retient, avec le même nombre ~m~ :

   $$\begin{align*} \text{si } \overrightarrow{EF} &= m\,\overrightarrow{FG} \\ \text{alors } \overrightarrow{EH} &= m\,\overrightarrow{HJ} \end{align*}$$

   a. On trace la parallèle à $d$ qui passe par $C$. Démontrer qu'elle coupe la droite $(AB)$ en un point $D$, différent de $A$ et de $B$.
   b. Avec le théorème de Thalès, exprimer $\overrightarrow{BR}$ en fonction de $\overrightarrow{RD}$, puis $\overrightarrow{DR}$ en fonction de $\overrightarrow{RA}$. En déduire que ~pqr=-1~. C'est le **théorème de Ménélaüs**.
