On caractérise le point $G$ par une égalité vectorielle où les quatre sommets jouent le même rôle : il est alors sur les quatre médianes à la fois.

1.
   a. On a $\overrightarrow{A'B}=-\overrightarrow{BA'}=-\dfrac{2}{3}\overrightarrow{BI}$. Comme $I$ est le milieu de $[CD]$, $\overrightarrow{IC}+\overrightarrow{ID}=\vec{0}$, donc, avec la relation de Chasles :

      $$\begin{align*} \overrightarrow{A'C}+\overrightarrow{A'D} &= 2\overrightarrow{A'I}+\overrightarrow{IC}+\overrightarrow{ID} \\ &= 2\overrightarrow{A'I} \end{align*}$$

      Or $\overrightarrow{A'I}=\overrightarrow{BI}-\overrightarrow{BA'}=\dfrac{1}{3}\overrightarrow{BI}$, donc $\overrightarrow{A'C}+\overrightarrow{A'D}=\dfrac{2}{3}\overrightarrow{BI}$. La somme des trois vecteurs est $-\dfrac{2}{3}\overrightarrow{BI}+\dfrac{2}{3}\overrightarrow{BI}$ : **$\overrightarrow{A'B}+\overrightarrow{A'C}+\overrightarrow{A'D}=\vec{0}$**.
   b. On écrit $\overrightarrow{A'B}=\overrightarrow{A'A}+\overrightarrow{AB}$, et de même pour $C$ et $D$. L'égalité devient :

      $$3\overrightarrow{A'A}+\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}=\vec{0}$$

      Donc $3\overrightarrow{AA'}=\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}$, c'est-à-dire **$\overrightarrow{AA'}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right)$**.

2.
   a. On remplace $\overrightarrow{AA'}$ : $\dfrac{3}{4}\times\dfrac{1}{3}=\dfrac{1}{4}$, donc **$\overrightarrow{AG}=\dfrac{1}{4}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right)$**.
   b. On décompose chaque vecteur en passant par $A$ :

      $$\begin{align*} &\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD} \\ &= 4\overrightarrow{GA}+\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD} \\ &= 4\overrightarrow{GA}+4\overrightarrow{AG}=\vec{0} \end{align*}$$

      **L'égalité est démontrée.**

3.
   a. On décompose en passant par $G$ :

      $$\begin{align*} &\overrightarrow{PA}+\overrightarrow{PB}+\overrightarrow{PC}+\overrightarrow{PD} \\ &= 4\overrightarrow{PG}+\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD} \\ &= 4\overrightarrow{PG} \end{align*}$$

      Cette somme est nulle, donc $\overrightarrow{PG}=\vec{0}$ : **$P=G$**. Un seul point de l'espace vérifie l'égalité.
   b. Les calculs des questions 1) et 2) sont valables pour n'importe quel sommet. En partant de $B$, on obtient $\overrightarrow{HA}+\overrightarrow{HB}+\overrightarrow{HC}+\overrightarrow{HD}=\vec{0}$ : c'est la même égalité, car elle ne privilégie aucun sommet. D'après la question 3) a), **$H=G$** : $G$ est sur la médiane $[BB']$.

      Le même raisonnement, en partant de $C$ puis de $D$, montre que $G$ est aussi sur les deux autres médianes. **Les quatre médianes passent par $G$, situé aux trois quarts de chacune en partant du sommet.** Dans un triangle, c'était aux deux tiers.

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

   c. Le point $A$ n'est pas dans le plan $(BCD)$, donc la droite $(AB)$ coupe ce plan au seul point $B$. Or $A'$ est dans ce plan et $A'\neq B$ : **$A'$ n'est pas sur $(AB)$**.

      Si les droites $(AA')$ et $(BB')$ étaient confondues, cette droite passerait par $A$ et $B$ : ce serait $(AB)$, et $A'$ serait sur $(AB)$. C'est impossible. Les deux droites sont donc distinctes et ont au plus un point commun. **Les quatre médianes sont concourantes, et $G$ est leur seul point commun.**

4.
   a. Dans le triangle $ACD$, $I$ est le milieu de $[CD]$, donc $\overrightarrow{AI}=\dfrac{1}{2}\left(\overrightarrow{AC}+\overrightarrow{AD}\right)$. Comme $\overrightarrow{AB'}=\dfrac{2}{3}\overrightarrow{AI}$, on obtient **$\overrightarrow{AB'}=\dfrac{1}{3}\left(\overrightarrow{AC}+\overrightarrow{AD}\right)$**. Donc :

      $$\begin{align*} \overrightarrow{A'B'} &= \overrightarrow{AB'}-\overrightarrow{AA'} \\ &= \dfrac{1}{3}\left(\overrightarrow{AC}+\overrightarrow{AD}\right)-\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right) \\ &= -\dfrac{1}{3}\overrightarrow{AB} \end{align*}$$

   b. Aucun sommet ne joue de rôle particulier : chaque arête du petit tétraèdre se calcule de la même façon, par exemple $\overrightarrow{A'C'}=-\dfrac{1}{3}\overrightarrow{AC}$ ou $\overrightarrow{C'D'}=-\dfrac{1}{3}\overrightarrow{CD}$. **Chaque arête de $A'B'C'D'$ est parallèle à une arête de $ABCD$, et trois fois plus courte.**

      Le petit tétraèdre est donc une réduction du grand, de rapport $\dfrac{1}{3}$. Comme $\left(\dfrac{1}{3}\right)^3=\dfrac{1}{27}$, **le volume est divisé par $27$**.

      ```figure
      fenetre: -0.55 ; 6.55 ; -2.55 ; 4.95
      taille: moyenne
      description: Le tétraèdre ABCD, en gris, et à l'intérieur le petit tétraèdre A'B'C'D', en bleu. Le petit a la tête en bas : A' est en bas, et ses arêtes sont parallèles à celles du grand.
      ---
      segment(point(2.4, 4.4, visible=faux), point(0, 0, visible=faux), couleur="gris")
      segment(point(2.4, 4.4, visible=faux), point(1.2, -2, visible=faux), couleur="gris")
      segment(point(2.4, 4.4, visible=faux), point(6, 0, visible=faux), couleur="gris")
      segment(point(0, 0, visible=faux), point(1.2, -2, visible=faux), couleur="gris")
      segment(point(0, 0, visible=faux), point(6, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(1.2, -2, visible=faux), point(6, 0, visible=faux), couleur="gris")
      segment(point(2.4, -0.667, visible=faux), point(3.2, 0.8, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(2.4, -0.667, visible=faux), point(2.8, 1.467, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(2.4, -0.667, visible=faux), point(1.2, 0.8, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(3.2, 0.8, visible=faux), point(2.8, 1.467, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(3.2, 0.8, visible=faux), point(1.2, 0.8, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(2.8, 1.467, visible=faux), point(1.2, 0.8, visible=faux), couleur="bleu", epaisseur=2)
      A = point(2.4, 4.4, couleur="noir", etiquette="haut-gauche")
      B = point(0, 0, couleur="noir", etiquette="bas-gauche")
      C = point(1.2, -2, couleur="noir", etiquette="bas-gauche")
      D = point(6, 0, couleur="noir", etiquette="bas-droite")
      A' = point(2.4, -0.667, couleur="bleu", etiquette="bas-gauche")
      B' = point(3.2, 0.8, couleur="bleu", etiquette="haut-droite")
      C' = point(2.8, 1.467, couleur="bleu", etiquette="haut-droite")
      D' = point(1.2, 0.8, couleur="bleu", etiquette="bas-gauche")
      ```

   c. On a $\overrightarrow{AG}=\dfrac{3}{4}\overrightarrow{AA'}$, donc $\overrightarrow{GA'}=\dfrac{1}{4}\overrightarrow{AA'}$. Ainsi $\overrightarrow{GA'}=\dfrac{1}{3}\overrightarrow{AG}$, c'est-à-dire **$\overrightarrow{GA'}=-\dfrac{1}{3}\overrightarrow{GA}$**. On démontre de même que $\overrightarrow{GB'}=-\dfrac{1}{3}\overrightarrow{GB}$, $\overrightarrow{GC'}=-\dfrac{1}{3}\overrightarrow{GC}$ et $\overrightarrow{GD'}=-\dfrac{1}{3}\overrightarrow{GD}$. On ajoute :

      $$\begin{align*} &\overrightarrow{GA'}+\overrightarrow{GB'}+\overrightarrow{GC'}+\overrightarrow{GD'} \\ &= -\dfrac{1}{3}\left(\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD}\right)=\vec{0} \end{align*}$$

      D'après la question 3), appliquée au tétraèdre $A'B'C'D'$, le point qui vérifie cette égalité est celui où se coupent ses médianes. **Les médianes du petit tétraèdre se coupent aussi en $G$.**
