On décompose tout sur les trois arêtes issues de $A$ : les vecteurs $\overrightarrow{AB}$, $\overrightarrow{AD}$ et $\overrightarrow{AE}$ forment une base de l'espace.

1. $ABCD$ est un carré, donc $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}$. De plus, $\overrightarrow{CG}=\overrightarrow{AE}$. Avec la relation de Chasles, $\overrightarrow{AG}=\overrightarrow{AC}+\overrightarrow{CG}$ : **$\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}$**.

2.
   a. On décompose chaque vecteur en passant par $A$ :

      $$\begin{align*} \overrightarrow{PB}+\overrightarrow{PD}+\overrightarrow{PE} &= 3\overrightarrow{PA}+\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE} \\ &= -3\overrightarrow{AP}+\overrightarrow{AG} \end{align*}$$

      Or $3\overrightarrow{AP}=\overrightarrow{AG}$, donc $\overrightarrow{PB}+\overrightarrow{PD}+\overrightarrow{PE}=\vec{0}$. **$P$ est le centre de gravité du triangle $BDE$.**
   b. Dans l'égalité précédente, on passe par $B$ : $3\overrightarrow{PB}+\overrightarrow{BD}+\overrightarrow{BE}=\vec{0}$, donc **$\overrightarrow{BP}=\dfrac{1}{3}\left(\overrightarrow{BD}+\overrightarrow{BE}\right)$**. Le vecteur $\overrightarrow{BP}$ est une combinaison linéaire de $\overrightarrow{BD}$ et $\overrightarrow{BE}$, qui ne sont pas colinéaires : **$P$ est dans le plan $(BDE)$**.
   c. Les vecteurs $\overrightarrow{AB}$, $\overrightarrow{AD}$ et $\overrightarrow{AE}$ ne sont pas coplanaires, donc $A$ n'est pas dans le plan $(BDE)$. La droite $(AG)$ n'est pas contenue dans ce plan : elle a au plus un point commun avec lui. Or $P$ est sur $(AG)$ et dans $(BDE)$. **$P$ est donc le seul point commun.**

3.
   a. On lit sur le cube **$\overrightarrow{GC}=-\overrightarrow{AE}$, $\overrightarrow{GF}=-\overrightarrow{AD}$ et $\overrightarrow{GH}=-\overrightarrow{AB}$**. Leur somme est :

      $$\overrightarrow{GC}+\overrightarrow{GF}+\overrightarrow{GH}=-\left(\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}\right)$$

      C'est $-\overrightarrow{AG}$, donc **$\overrightarrow{GC}+\overrightarrow{GF}+\overrightarrow{GH}=\overrightarrow{GA}$**.
   b. En passant par $G$, on obtient :

      $$\begin{align*} \overrightarrow{QC}+\overrightarrow{QF}+\overrightarrow{QH} &= 3\overrightarrow{QG}+\overrightarrow{GC}+\overrightarrow{GF}+\overrightarrow{GH} \\ &= -3\overrightarrow{GQ}+\overrightarrow{GA}=\vec{0} \end{align*}$$

      Donc **$Q$ est le centre de gravité du triangle $CFH$**, et il est dans le plan $(CFH)$. Il est aussi sur $(AG)$. Enfin, $\overrightarrow{GC}$, $\overrightarrow{GF}$ et $\overrightarrow{GH}$ ne sont pas coplanaires, donc $G$ n'est pas dans $(CFH)$ : la droite $(AG)$ n'est pas contenue dans ce plan. **$Q$ est le seul point commun à $(AG)$ et à $(CFH)$.**
   c. On calcule $\overrightarrow{PQ}$ :

      $$\begin{align*} \overrightarrow{PQ} &= \overrightarrow{PA}+\overrightarrow{AG}+\overrightarrow{GQ} \\ &= -\dfrac{1}{3}\overrightarrow{AG}+\overrightarrow{AG}-\dfrac{1}{3}\overrightarrow{AG} \\ &= \dfrac{1}{3}\overrightarrow{AG} \end{align*}$$

      Les vecteurs $\overrightarrow{AP}$, $\overrightarrow{PQ}$ et $\overrightarrow{QG}$ sont tous égaux à $\dfrac{1}{3}\overrightarrow{AG}$. **Donc $AP=PQ=QG$ : les deux plans coupent la diagonale en trois segments de même longueur.**

      ```figure
      fenetre: -2.23 ; 4.55 ; -1.99 ; 4.55
      taille: moyenne
      description: Le même cube, où les triangles BDE et CFH sont colorés. La diagonale [AG] traverse le triangle bleu en P et le triangle orange en Q. Ces deux points la coupent en trois parts égales.
      ---
      polygone(point(2.32, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), point(4, 4, visible=faux), couleur="orange", epaisseur=0, remplissage="orange", opacite_fond=0.15)
      polygone(point(-1.68, -1.44, visible=faux), point(4, 0, visible=faux), point(0, 4, visible=faux), couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.15)
      segment(point(0, 0, visible=faux), point(-1.68, -1.44, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 0, visible=faux), point(0, 4, visible=faux), couleur="gris", trait="tirets")
      segment(point(-1.68, -1.44, visible=faux), point(2.32, -1.44, visible=faux), couleur="gris")
      segment(point(-1.68, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="gris")
      segment(point(2.32, -1.44, visible=faux), point(4, 0, visible=faux), couleur="gris")
      segment(point(2.32, -1.44, visible=faux), point(2.32, 2.56, visible=faux), couleur="gris")
      segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="gris")
      segment(point(0, 4, visible=faux), point(-1.68, 2.56, visible=faux), couleur="gris")
      segment(point(0, 4, visible=faux), point(4, 4, visible=faux), couleur="gris")
      segment(point(-1.68, 2.56, visible=faux), point(2.32, 2.56, visible=faux), couleur="gris")
      segment(point(2.32, 2.56, visible=faux), point(4, 4, visible=faux), couleur="gris")
      segment(point(-1.68, -1.44, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
      segment(point(4, 0, visible=faux), point(0, 4, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
      segment(point(-1.68, -1.44, visible=faux), point(0, 4, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
      segment(point(2.32, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="orange", epaisseur=2)
      segment(point(-1.68, 2.56, visible=faux), point(4, 4, visible=faux), couleur="orange", epaisseur=2)
      segment(point(2.32, -1.44, visible=faux), point(4, 4, visible=faux), couleur="orange", epaisseur=2)
      segment(point(0, 0, visible=faux), point(2.32, 2.56, visible=faux), couleur="noir", epaisseur=2, trait="tirets")
      A = point(0, 0, couleur="noir", etiquette="haut-gauche")
      B = point(-1.68, -1.44, couleur="noir", etiquette="bas-gauche")
      C = point(2.32, -1.44, couleur="noir", etiquette="bas-droite")
      D = point(4, 0, couleur="noir", etiquette="bas-droite")
      E = point(0, 4, couleur="noir", etiquette="haut-gauche")
      F = point(-1.68, 2.56, couleur="noir", etiquette="haut-gauche")
      G = point(2.32, 2.56, couleur="noir", etiquette="haut-gauche")
      H = point(4, 4, couleur="noir", etiquette="haut-droite")
      P = point(0.773, 0.853, couleur="noir", etiquette="haut-gauche")
      Q = point(1.547, 1.707, couleur="noir", etiquette="haut-gauche")
      ```

   d. $BDHF$ et $CDEF$ sont des parallélogrammes, donc $\overrightarrow{FH}=\overrightarrow{BD}$ et $\overrightarrow{CF}=\overrightarrow{DE}$. Les vecteurs $\overrightarrow{BD}$ et $\overrightarrow{DE}$ ne sont pas colinéaires : ils forment une base de la direction de chacun des deux plans. Les plans $(BDE)$ et $(CFH)$ sont donc parallèles.

      S'ils étaient confondus, ils couperaient $(AG)$ au même point. Or $P\neq Q$. **Ils sont strictement parallèles.**

4.
   a. **Non.** On a seulement utilisé des égalités de vecteurs, comme $\overrightarrow{CG}=\overrightarrow{AE}$ ou $\overrightarrow{FH}=\overrightarrow{BD}$, et des vecteurs non coplanaires. Tout cela reste vrai dans un pavé droit. **Dans tout pavé droit, les plans $(BDE)$ et $(CFH)$ coupent la diagonale $[AG]$ en trois segments de même longueur.**
   b. Le triangle $ABC$ est rectangle en $B$ : $AC^2=3^2+4^2=25$. L'arête $[CG]$ est perpendiculaire à la face $ABCD$, donc le triangle $ACG$ est rectangle en $C$ : $AG^2=25+12^2=169$. **Donc $AG=13$ cm et $AP=\dfrac{13}{3}$ cm, soit environ $4.3$ cm.**

5.
   a. De même, $AC^2=2a^2$ et $AG^2=2a^2+a^2=3a^2$, donc $AG=a\sqrt{3}$. Comme $AP=\dfrac{1}{3}AG$, **$AP=\dfrac{a\sqrt{3}}{3}$**.
   b. Les côtés de $BDE$ sont des diagonales de faces : ils mesurent tous $a\sqrt{2}$. **$BDE$ est équilatéral.** Ses médianes sont aussi des hauteurs, de longueur :

      $$\dfrac{\sqrt{3}}{2}\times a\sqrt{2}=\dfrac{a\sqrt{6}}{2}$$

      Le centre de gravité $P$ est aux deux tiers de la médiane issue de $B$ : $BP=\dfrac{2}{3}\times\dfrac{a\sqrt{6}}{2}$, donc **$BP=\dfrac{a\sqrt{6}}{3}$**.
   c. On calcule $AP^2+BP^2$ :

      $$\begin{align*} AP^2+BP^2 &= \dfrac{3a^2}{9}+\dfrac{6a^2}{9} \\ &= a^2=AB^2 \end{align*}$$

      D'après la réciproque du théorème de Pythagore, le triangle $ABP$ est rectangle en $P$ : **les droites $(AP)$ et $(BP)$ sont perpendiculaires**. Comme $DP=EP=BP$ et $AD=AE=a$, le même calcul montre que **$(AP)$ est aussi perpendiculaire à $(DP)$ et à $(EP)$**.

      Remarque : quand on regarde le cube dans l'axe de la diagonale $[AG]$, son contour paraît hexagonal.

6. Le plan $(BDE)$ détache le tétraèdre $ABDE$. Sa base $ABD$ est un triangle rectangle d'aire $\dfrac{a^2}{2}$ et sa hauteur est $AE=a$. Son volume est :

   $$\dfrac{1}{3}\times\dfrac{a^2}{2}\times a=\dfrac{a^3}{6}$$

   De même, le plan $(CFH)$ détache le tétraèdre $GCFH$, de base $GFH$ et de hauteur $GC=a$ : son volume est aussi $\dfrac{a^3}{6}$. Il reste entre les deux plans :

   $$a^3-2\times\dfrac{a^3}{6}=\dfrac{2a^3}{3}$$

   **Les trois morceaux ont pour volumes $\dfrac{a^3}{6}$, $\dfrac{2a^3}{3}$ et $\dfrac{a^3}{6}$.** La diagonale est partagée en trois parts égales, mais pas le cube.
