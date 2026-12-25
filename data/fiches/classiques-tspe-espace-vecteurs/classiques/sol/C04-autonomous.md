On décompose tout sur les trois arêtes issues de $A$ : les vecteurs $\overrightarrow{AB}$, $\overrightarrow{AD}$ et $\overrightarrow{AE}$ forment une base de l'espace.

1. On a $\overrightarrow{AG}=\overrightarrow{AC}+\overrightarrow{CG}$, avec $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}$ et $\overrightarrow{CG}=\overrightarrow{AE}$ : $\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}$. Le point $P$ vérifie $\overrightarrow{PB}+\overrightarrow{PD}+\overrightarrow{PE}=\vec{0}$. En passant par $A$ :

   $$\begin{align*} \vec{0} &= 3\overrightarrow{PA}+\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE} \\ &= -3\overrightarrow{AP}+\overrightarrow{AG} \end{align*}$$

   **Donc $\overrightarrow{AP}=\dfrac{1}{3}\overrightarrow{AG}$.** Le point $P$ est ainsi sur la droite $(AG)$. Centre de gravité de $BDE$, il est aussi dans le plan $(BDE)$. Enfin, $\overrightarrow{AB}$, $\overrightarrow{AD}$ et $\overrightarrow{AE}$ ne sont pas coplanaires, donc $A$ n'est pas dans $(BDE)$ : la droite $(AG)$ n'est pas contenue dans ce plan. **$P$ est le seul point commun à $(AG)$ et à $(BDE)$.**

2.
   a. On lit sur le cube $\overrightarrow{GC}=-\overrightarrow{AE}$, $\overrightarrow{GF}=-\overrightarrow{AD}$ et $\overrightarrow{GH}=-\overrightarrow{AB}$ : leur somme est $\overrightarrow{GA}$. Le point $Q$ vérifie $\overrightarrow{QC}+\overrightarrow{QF}+\overrightarrow{QH}=\vec{0}$. En passant par $G$, on obtient $3\overrightarrow{QG}+\overrightarrow{GA}=\vec{0}$, donc $\overrightarrow{GQ}=\dfrac{1}{3}\overrightarrow{GA}$.

      Le point $Q$ est donc sur $(AG)$ et dans $(CFH)$. Comme $\overrightarrow{GC}$, $\overrightarrow{GF}$ et $\overrightarrow{GH}$ ne sont pas coplanaires, $G$ n'est pas dans $(CFH)$, et $Q$ est le seul point commun à $(AG)$ et à $(CFH)$. Enfin :

      $$\begin{align*} \overrightarrow{PQ} &= \overrightarrow{PA}+\overrightarrow{AG}+\overrightarrow{GQ} \\ &= -\dfrac{1}{3}\overrightarrow{AG}+\overrightarrow{AG}-\dfrac{1}{3}\overrightarrow{AG} \\ &= \dfrac{1}{3}\overrightarrow{AG} \end{align*}$$

      Les vecteurs $\overrightarrow{AP}$, $\overrightarrow{PQ}$ et $\overrightarrow{QG}$ sont égaux. **Donc $AP=PQ=QG$ : la diagonale est coupée en trois segments de même longueur.**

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

   b. $BDHF$ et $CDEF$ sont des parallélogrammes, donc $\overrightarrow{FH}=\overrightarrow{BD}$ et $\overrightarrow{CF}=\overrightarrow{DE}$. Les vecteurs $\overrightarrow{BD}$ et $\overrightarrow{DE}$ ne sont pas colinéaires : ils forment une base de la direction de chacun des deux plans, qui sont donc parallèles. S'ils étaient confondus, ils couperaient $(AG)$ au même point. Or $P\neq Q$. **Les deux plans sont strictement parallèles.**

3. **Oui** : on n'a utilisé que des égalités de vecteurs et des vecteurs non coplanaires, jamais l'égalité des longueurs des arêtes. Tout cela reste vrai dans un pavé droit.

   Le triangle $ABC$ est rectangle en $B$ : $AC^2=3^2+4^2=25$. L'arête $[CG]$ est perpendiculaire à la face $ABCD$, donc le triangle $ACG$ est rectangle en $C$ : $AG^2=25+12^2=169$. **Donc $AG=13$ cm et $AP=\dfrac{13}{3}$ cm, soit environ $4.3$ cm.**

4.
   a. De même, dans le cube, $AG^2=2a^2+a^2=3a^2$, donc **$AP=\dfrac{1}{3}AG=\dfrac{a\sqrt{3}}{3}$**.

      Les côtés de $BDE$ sont des diagonales de faces, de longueur $a\sqrt{2}$ : ce triangle est équilatéral. Ses médianes sont aussi des hauteurs, de longueur $\dfrac{\sqrt{3}}{2}\times a\sqrt{2}=\dfrac{a\sqrt{6}}{2}$. Le point $P$ est aux deux tiers de la médiane issue de $B$, donc **$BP=\dfrac{a\sqrt{6}}{3}$**. Ainsi :

      $$\begin{align*} AP^2+BP^2 &= \dfrac{3a^2}{9}+\dfrac{6a^2}{9} \\ &= a^2=AB^2 \end{align*}$$

      D'après la réciproque du théorème de Pythagore, **les droites $(AP)$ et $(BP)$ sont perpendiculaires**.
   b. Le plan $(BDE)$ détache le tétraèdre $ABDE$, de base $ABD$, d'aire $\dfrac{a^2}{2}$, et de hauteur $AE=a$. Son volume est :

      $$\dfrac{1}{3}\times\dfrac{a^2}{2}\times a=\dfrac{a^3}{6}$$

      De même, le plan $(CFH)$ détache le tétraèdre $GCFH$, de volume $\dfrac{a^3}{6}$. Il reste $a^3-2\times\dfrac{a^3}{6}=\dfrac{2a^3}{3}$ entre les deux plans. **Les trois morceaux ont pour volumes $\dfrac{a^3}{6}$, $\dfrac{2a^3}{3}$ et $\dfrac{a^3}{6}$.**
