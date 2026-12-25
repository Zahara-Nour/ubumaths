Une direction de plan est connue dès qu'on en a deux vecteurs non colinéaires. Deux plans sécants ne peuvent donc pas en partager deux.

1. On suppose que $\vec{u}$ et $\vec{w}$ ne sont pas colinéaires. Les droites $d_1$ et $\Delta$ sont dans $P_1$, donc $\vec{u}$ et $\vec{w}$ sont dans la direction de $P_1$ : ils en forment une base. De même, $d_2$ et $\Delta$ sont dans $P_2$ : $\vec{u}$ et $\vec{w}$ forment aussi une base de la direction de $P_2$. Les deux plans ont donc la même direction : ils sont parallèles. Or ils sont sécants : c'est une contradiction.

   Donc $\vec{u}$ et $\vec{w}$ sont colinéaires : **$\Delta$ est parallèle à $d_1$ et à $d_2$**.

2. Les plans $(SAB)$ et $(SCD)$ ont le point $S$ en commun. Ils sont distincts : sinon, $S$ serait dans le plan $(ABC)$. Ils sont donc sécants suivant une droite qui passe par $S$. De plus, $(AB)$ est dans $(SAB)$, $(CD)$ est dans $(SCD)$, et ces droites sont parallèles, car $ABCD$ est un parallélogramme. D'après le théorème du toit, **l'intersection de $(SAB)$ et $(SCD)$ est la parallèle à $(AB)$ passant par $S$**.

   On raisonne de même avec $(AD)$ et $(BC)$ : **l'intersection de $(SAD)$ et $(SBC)$ est la parallèle à $(AD)$ passant par $S$**.

3. Le point $M$ est dans les plans $(BCM)$ et $(SAD)$. Le point $B$ n'est pas dans $(SAD)$ : les deux plans sont distincts, donc sécants suivant une droite qui passe par $M$. Comme $(BC)$ et $(AD)$ sont parallèles, le théorème du toit montre que cette droite est la parallèle à $(AD)$ passant par $M$.

   Soit $N$ le point de $[SD]$ tel que $\overrightarrow{SN}=\dfrac{1}{3}\overrightarrow{SD}$. Alors :

   $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{SN}-\overrightarrow{SM} \\ &= \dfrac{1}{3}\overrightarrow{SD}-\dfrac{1}{3}\overrightarrow{SA} \\ &= \dfrac{1}{3}\overrightarrow{AD} \end{align*}$$

   Donc $N$ est sur cette parallèle. Comme $M$ n'est pas sur $(SD)$, c'est le seul point commun à la parallèle et à $(SD)$. **Le quatrième sommet de la section est $N$, au tiers de $[SD]$ en partant de $S$.**

   Les côtés de la section sont $[BC]$ dans la base, $[CN]$ dans la face $SCD$, $[NM]$ dans la face $SAD$ et $[MB]$ dans la face $SAB$. Comme $\overrightarrow{AD}=\overrightarrow{BC}$, on a $\overrightarrow{MN}=\dfrac{1}{3}\overrightarrow{BC}$. **La section $BCNM$ est un trapèze, et $MN=\dfrac{1}{3}BC$.**

   ```figure
   fenetre: -1.9 ; 5.15 ; -1.75 ; 4.93
   taille: moyenne
   description: La même pyramide. La section BCNM, un trapèze, est orange : [MN] est parallèle à [BC] et plus court. Deux droites en tirets bleus passent par S, l'une parallèle à (AD), l'autre parallèle à (AB).
   ---
   polygone(point(0, 0, visible=faux), point(4.6, 0, visible=faux), point(1.797, 2.16, visible=faux), point(0.263, 2.16, visible=faux), couleur="orange", epaisseur=0, remplissage="orange", opacite_fond=0.18)
   segment(point(1.07, 3.84, visible=faux), point(-1.35, -1.2, visible=faux), couleur="gris")
   segment(point(1.07, 3.84, visible=faux), point(0, 0, visible=faux), couleur="gris", trait="tirets")
   segment(point(1.07, 3.84, visible=faux), point(4.6, 0, visible=faux), couleur="gris")
   segment(point(1.07, 3.84, visible=faux), point(3.25, -1.2, visible=faux), couleur="gris")
   segment(point(-1.35, -1.2, visible=faux), point(0, 0, visible=faux), couleur="gris", trait="tirets")
   segment(point(-1.35, -1.2, visible=faux), point(3.25, -1.2, visible=faux), couleur="gris")
   segment(point(0, 0, visible=faux), point(4.6, 0, visible=faux), couleur="gris", trait="tirets")
   segment(point(4.6, 0, visible=faux), point(3.25, -1.2, visible=faux), couleur="gris")
   segment(point(0, 0, visible=faux), point(4.6, 0, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
   segment(point(4.6, 0, visible=faux), point(1.797, 2.16, visible=faux), couleur="orange", epaisseur=3)
   segment(point(1.797, 2.16, visible=faux), point(0.263, 2.16, visible=faux), couleur="orange", epaisseur=3)
   segment(point(0.263, 2.16, visible=faux), point(0, 0, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
   segment(point(3.14, 3.84, visible=faux), point(-1, 3.84, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
   segment(point(1.677, 4.38, visible=faux), point(0.462, 3.3, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
   S = point(1.07, 3.84, couleur="noir", etiquette="haut-gauche")
   A = point(-1.35, -1.2, couleur="noir", etiquette="bas-gauche")
   B = point(0, 0, couleur="noir", etiquette="haut-gauche")
   C = point(4.6, 0, couleur="noir", etiquette="bas-droite")
   D = point(3.25, -1.2, couleur="noir", etiquette="bas-droite")
   M = point(0.263, 2.16, couleur="noir", etiquette="haut-gauche")
   N = point(1.797, 2.16, couleur="noir", etiquette="bas-gauche")
   ```

   Les deux droites tracées en tirets bleus et passant par $S$ sont celles de la question 2).

4. On note $Q_1$, $Q_2$ et $Q_3$ les trois plans, $a_1$ l'intersection de $Q_2$ et $Q_3$, $a_2$ celle de $Q_1$ et $Q_3$, $a_3$ celle de $Q_1$ et $Q_2$. Les droites $a_2$ et $a_3$ sont toutes les deux dans $Q_1$ : elles se coupent ou elles sont parallèles.

   Si elles se coupent en un point $O$, ce point est dans $Q_3$, car il est sur $a_2$, et dans $Q_2$, car il est sur $a_3$. Il est donc sur $a_1$ : **les trois droites sont concourantes**.

   Si elles sont parallèles, on applique le théorème du toit aux plans $Q_2$ et $Q_3$, sécants suivant $a_1$ : $a_3$ est dans $Q_2$, $a_2$ est dans $Q_3$, et elles sont parallèles. Donc $a_1$ leur est parallèle : **les trois droites sont parallèles**.

   Premier cas : les trois faces d'un tétraèdre qui ont un sommet commun. Second cas : les trois faces latérales d'un prisme droit à base triangulaire.
