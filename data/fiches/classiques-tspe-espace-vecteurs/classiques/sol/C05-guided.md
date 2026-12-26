Une direction de plan est connue dès qu'on en a deux vecteurs non colinéaires. Deux plans sécants ne peuvent donc pas en partager deux.

1.
   a. Les droites $d_1$ et $\Delta$ sont dans $P_1$, donc $\vec{u}$ et $\vec{w}$ sont dans la direction de $P_1$. Ils ne sont pas colinéaires : ils en forment une base. De même, $d_2$ et $\Delta$ sont dans $P_2$, et $\vec{u}$ dirige aussi $d_2$. **$(\vec{u}\,;\vec{w})$ est donc une base des deux directions.**
   b. Les plans $P_1$ et $P_2$ ont la même direction : ils sont parallèles. Or ils sont sécants : c'est une contradiction. Les vecteurs $\vec{u}$ et $\vec{w}$ sont donc colinéaires : **$\Delta$ est parallèle à $d_1$ et à $d_2$**.

2.
   a. Les plans $(SAB)$ et $(SCD)$ ont le point $S$ en commun. Ils sont distincts : sinon, $S$ serait dans le plan $(ABC)$. **Ils sont donc sécants**, suivant une droite qui passe par $S$.

      La droite $(AB)$ est dans $(SAB)$, la droite $(CD)$ est dans $(SCD)$, et elles sont parallèles, car $ABCD$ est un parallélogramme. D'après le théorème du toit, **l'intersection est la parallèle à $(AB)$ et à $(CD)$ passant par $S$**.
   b. On raisonne de même avec $(AD)$ et $(BC)$, qui sont parallèles. **L'intersection des plans $(SAD)$ et $(SBC)$ est la parallèle à $(AD)$ et à $(BC)$ passant par $S$.**

3.
   a. Le point $M$ est dans les deux plans. Le point $B$ est dans $(BCM)$, mais pas dans $(SAD)$ : les plans sont distincts, donc sécants suivant une droite qui passe par $M$. La droite $(BC)$ est dans $(BCM)$, la droite $(AD)$ est dans $(SAD)$, et elles sont parallèles. D'après le théorème du toit, **l'intersection est la parallèle à $(AD)$ passant par $M$**.
   b. Avec la relation de Chasles :

      $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{SN}-\overrightarrow{SM} \\ &= \dfrac{1}{3}\overrightarrow{SD}-\dfrac{1}{3}\overrightarrow{SA} \\ &= \dfrac{1}{3}\overrightarrow{AD} \end{align*}$$

      Donc $N$ est sur la parallèle à $(AD)$ passant par $M$. Il est aussi sur $[SD]$, par définition. Or $M$ n'est pas sur $(SD)$ : cette parallèle et $(SD)$ sont distinctes et n'ont qu'un point commun. **La droite de la question 3) a) coupe donc $[SD]$ en $N$.**
   c. Le plan $(BCM)$ coupe la base suivant $[BC]$, la face $SCD$ suivant $[CN]$, la face $SAD$ suivant $[NM]$ et la face $SAB$ suivant $[MB]$. La section est le quadrilatère $BCNM$.

      Comme $\overrightarrow{AD}=\overrightarrow{BC}$, on a $\overrightarrow{MN}=\dfrac{1}{3}\overrightarrow{BC}$. Les côtés $[MN]$ et $[BC]$ sont parallèles, mais n'ont pas la même longueur : **la section est un trapèze**. Pour $BC=6$ cm, **$MN=2$ cm**.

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

4.
   a. Le point $O$ est sur $a_2$, donc dans $Q_1$ et dans $Q_3$. Il est aussi sur $a_3$, donc dans $Q_1$ et dans $Q_2$. Ainsi, $O$ est à la fois dans $Q_2$ et dans $Q_3$ : il est sur leur intersection $a_1$. **Les trois droites sont concourantes en $O$.**
   b. Les droites $a_2$ et $a_3$ sont toutes les deux dans le plan $Q_1$. Deux droites d'un même plan qui ne se coupent pas sont parallèles.

      Les plans $Q_2$ et $Q_3$ sont sécants suivant $a_1$. La droite $a_3$ est dans $Q_2$, la droite $a_2$ est dans $Q_3$, et elles sont parallèles. D'après le théorème du toit, **$a_1$ est parallèle à $a_2$ et à $a_3$**.
   c. Dans un tétraèdre, les plans des trois faces qui ont un sommet commun se coupent deux à deux suivant trois arêtes **concourantes** en ce sommet. Dans un prisme droit à base triangulaire, les plans des trois faces latérales se coupent deux à deux suivant trois arêtes **parallèles**.
