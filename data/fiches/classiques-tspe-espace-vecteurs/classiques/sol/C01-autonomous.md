On caractérise le point $G$ par une égalité vectorielle où les quatre sommets jouent le même rôle : il est alors sur les quatre médianes à la fois.

1. On a $\overrightarrow{A'B}=-\dfrac{2}{3}\overrightarrow{BI}$ et $\overrightarrow{A'I}=\overrightarrow{BI}-\overrightarrow{BA'}=\dfrac{1}{3}\overrightarrow{BI}$. Comme $I$ est le milieu de $[CD]$ :

   $$\overrightarrow{A'C}+\overrightarrow{A'D}=2\overrightarrow{A'I}=\dfrac{2}{3}\overrightarrow{BI}$$

   En ajoutant $\overrightarrow{A'B}$, on obtient **$\overrightarrow{A'B}+\overrightarrow{A'C}+\overrightarrow{A'D}=\vec{0}$**.

   On décompose chaque vecteur en passant par $A$ : $3\overrightarrow{A'A}+\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}=\vec{0}$. Donc :

   $$\overrightarrow{AA'}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right)$$

2. On remplace $\overrightarrow{AA'}$ : $\overrightarrow{AG}=\dfrac{1}{4}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right)$. Donc :

   $$\begin{align*} &\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD} \\ &= 4\overrightarrow{GA}+\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD} \\ &= 4\overrightarrow{GA}+4\overrightarrow{AG}=\vec{0} \end{align*}$$

   Soit $P$ un point qui vérifie la même égalité. On décompose en passant par $G$ :

   $$\begin{align*} \vec{0} &= \overrightarrow{PA}+\overrightarrow{PB}+\overrightarrow{PC}+\overrightarrow{PD} \\ &= 4\overrightarrow{PG}+\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD} \\ &= 4\overrightarrow{PG} \end{align*}$$

   Donc $P=G$. **$G$ vérifie l'égalité, et c'est le seul point de l'espace qui la vérifie.**

3. Soit $H$ le point défini à partir de $B$ comme $G$ à partir de $A$ : $\overrightarrow{BH}=\dfrac{3}{4}\overrightarrow{BB'}$. Les calculs des questions 1) et 2) sont valables pour n'importe quel sommet, donc $\overrightarrow{HA}+\overrightarrow{HB}+\overrightarrow{HC}+\overrightarrow{HD}=\vec{0}$. D'après la question 2), $H=G$ : $G$ est sur la médiane $[BB']$. De même, $G$ est sur $[CC']$ et sur $[DD']$.

   Ce point commun est unique. En effet, si les droites $(AA')$ et $(BB')$ étaient confondues, $A'$ serait sur $(AB)$. Or $A$ n'est pas dans le plan $(BCD)$, donc $(AB)$ coupe ce plan au seul point $B$, et $A'\neq B$ : c'est impossible.

   **Les quatre médianes sont concourantes en $G$, leur seul point commun, situé aux trois quarts de chacune en partant du sommet.** Dans un triangle, c'était aux deux tiers.

   ```figure
   fenetre: -0.55 ; 6.55 ; -2.55 ; 4.95
   taille: moyenne
   description: Le tétraèdre ABCD, en gris. Ses quatre médianes [AA'], [BB'], [CC'] et [DD'], en tirets orange, se coupent au point G, à l'intérieur du solide.
   ---
   segment(point(2.4, 4.4, visible=faux), point(0, 0, visible=faux), couleur="gris")
   segment(point(2.4, 4.4, visible=faux), point(1.2, -2, visible=faux), couleur="gris")
   segment(point(2.4, 4.4, visible=faux), point(6, 0, visible=faux), couleur="gris")
   segment(point(0, 0, visible=faux), point(1.2, -2, visible=faux), couleur="gris")
   segment(point(0, 0, visible=faux), point(6, 0, visible=faux), couleur="gris", trait="tirets")
   segment(point(1.2, -2, visible=faux), point(6, 0, visible=faux), couleur="gris")
   segment(point(2.4, 4.4, visible=faux), point(2.4, -0.667, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
   segment(point(0, 0, visible=faux), point(3.2, 0.8, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
   segment(point(1.2, -2, visible=faux), point(2.8, 1.467, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
   segment(point(6, 0, visible=faux), point(1.2, 0.8, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
   A = point(2.4, 4.4, couleur="noir", etiquette="haut-gauche")
   B = point(0, 0, couleur="noir", etiquette="bas-gauche")
   C = point(1.2, -2, couleur="noir", etiquette="bas-gauche")
   D = point(6, 0, couleur="noir", etiquette="bas-droite")
   A' = point(2.4, -0.667, couleur="bleu", etiquette="bas-droite")
   B' = point(3.2, 0.8, couleur="bleu", etiquette="haut-droite")
   C' = point(2.8, 1.467, couleur="bleu", etiquette="haut-droite")
   D' = point(1.2, 0.8, couleur="bleu", etiquette="haut")
   G = point(2.4, 0.6, couleur="noir", etiquette="haut-gauche")
   ```

4. Comme $I$ est le milieu de $[CD]$, $\overrightarrow{AB'}=\dfrac{2}{3}\overrightarrow{AI}=\dfrac{1}{3}\left(\overrightarrow{AC}+\overrightarrow{AD}\right)$. Donc :

   $$\begin{align*} \overrightarrow{A'B'} &= \overrightarrow{AB'}-\overrightarrow{AA'} \\ &= \dfrac{1}{3}\left(\overrightarrow{AC}+\overrightarrow{AD}\right)-\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right) \\ &= -\dfrac{1}{3}\overrightarrow{AB} \end{align*}$$

   Aucun sommet ne joue de rôle particulier : les cinq autres arêtes se calculent de la même façon. **Chaque arête de $A'B'C'D'$ est parallèle à une arête de $ABCD$, et trois fois plus courte.** Le petit tétraèdre est donc une réduction du grand, de rapport $\dfrac{1}{3}$. Comme $\left(\dfrac{1}{3}\right)^3=\dfrac{1}{27}$, **le volume est divisé par $27$**.

   Enfin, $\overrightarrow{GA'}=\dfrac{1}{4}\overrightarrow{AA'}=\dfrac{1}{3}\overrightarrow{AG}=-\dfrac{1}{3}\overrightarrow{GA}$, et de même pour les trois autres sommets. On ajoute :

   $$\begin{align*} &\overrightarrow{GA'}+\overrightarrow{GB'}+\overrightarrow{GC'}+\overrightarrow{GD'} \\ &= -\dfrac{1}{3}\left(\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD}\right)=\vec{0} \end{align*}$$

   D'après les questions 2) et 3), appliquées au tétraèdre $A'B'C'D'$, **ses médianes se coupent aussi en $G$**.
