L'idée est de traduire le parchemin avec des vecteurs, puis de regarder si les coordonnées du puits disparaissent du résultat.

1.
   a. On a **$\overrightarrow{GA}(-2\,;4)$**. Le quart de tour à droite de $(a\,;b)$ est $(b\,;-a)$, donc **$\overrightarrow{AM}(4\,;2)$**. Comme $A$ est l'origine, **$M(4\,;2)$**.
   b. On a **$\overrightarrow{GB}(8\,;4)$**. Le quart de tour à gauche de $(a\,;b)$ est $(-b\,;a)$, donc **$\overrightarrow{BN}(-4\,;8)$**. On ajoute ces coordonnées à celles de $B$ : $N(10-4\,;0+8)$, soit **$N(6\,;8)$**.
   c. $T$ est le milieu de $[MN]$ : $T\left(\dfrac{4+6}{2}\,;\dfrac{2+8}{2}\right)$, soit **$T(5\,;5)$**.

      ```figure
      fenetre: -2 ; 12 ; -5 ; 9
      taille: moyenne
      axes: oui
      grille: 1
      graduations: 2
      description: Le puits G(2 ; -4), le chêne A, le pin B. Les vecteurs GA et GB sont bleus. Les vecteurs AM et BN, en orange, leur sont perpendiculaires, avec M(4 ; 2) et N(6 ; 8). Le trésor T(5 ; 5), en rouge, est le milieu de MN.
      ---
      segment(point(4, 2, visible=faux), point(6, 8, visible=faux), couleur="gris", trait="tirets")
      angle(point(2, -4, visible=faux), point(0, 0, visible=faux), point(4, 2, visible=faux), marque="carre", couleur="gris")
      angle(point(2, -4, visible=faux), point(10, 0, visible=faux), point(6, 8, visible=faux), marque="carre", couleur="gris")
      vecteur(point(2, -4, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
      vecteur(point(2, -4, visible=faux), point(10, 0, visible=faux), couleur="bleu", epaisseur=2)
      vecteur(point(0, 0, visible=faux), point(4, 2, visible=faux), couleur="orange", epaisseur=2)
      vecteur(point(10, 0, visible=faux), point(6, 8, visible=faux), couleur="orange", epaisseur=2)
      A = point(0, 0, couleur="noir", etiquette="haut-gauche")
      B = point(10, 0, couleur="noir", etiquette="haut-droite")
      G = point(2, -4, couleur="bleu", etiquette="bas")
      M = point(4, 2, couleur="noir", etiquette="droite")
      N = point(6, 8, couleur="noir", etiquette="haut")
      T = point(5, 5, couleur="rouge", etiquette="gauche")
      ```

2. On a $\overrightarrow{GA}(-6\,;-2)$, donc $\overrightarrow{AM}(-2\,;6)$ et **$M(-2\,;6)$**. On a $\overrightarrow{GB}(4\,;-2)$, donc $\overrightarrow{BN}(2\,;4)$ et **$N(12\,;4)$**.

   Le milieu de $[MN]$ est $T\left(\dfrac{-2+12}{2}\,;\dfrac{6+4}{2}\right)$, soit **$T(5\,;5)$**. Le puits a changé, les piquets aussi, mais **le trésor est au même endroit**.

3.
   a. On a $\overrightarrow{GA}(-x\,;-y)$. Le quart de tour à droite est $(b\,;-a)$ avec $a=-x$ et $b=-y$. Donc $\overrightarrow{AM}(-y\,;x)$, et **$M(-y\,;x)$**.
   b. On a $\overrightarrow{GB}(10-x\,;-y)$. Le quart de tour à gauche est $(-b\,;a)$ avec $a=10-x$ et $b=-y$. Donc $\overrightarrow{BN}(y\,;10-x)$, et **$N(10+y\,;10-x)$**.
   c. On calcule les coordonnées du milieu de $[MN]$ :

      $$\begin{align*} \dfrac{-y+(10+y)}{2} &= \dfrac{10}{2}=5 \\ \dfrac{x+(10-x)}{2} &= \dfrac{10}{2}=5 \end{align*}$$

      Les nombres ~x~ et ~y~ ont disparu : **le trésor est en $T(5\,;5)$, quelle que soit la position du puits**. Le puits ne sert à rien.

      Un trajet possible : partir du chêne, faire ~50~ pas vers le pin, tourner d'un quart de tour à gauche, puis faire encore ~50~ pas.

4.
   a. On a $\overrightarrow{AT}(5\,;5)$, $\overrightarrow{BT}(-5\,;5)$ et $\overrightarrow{AB}(10\,;0)$. Donc **$AT^2=25+25=50$, $BT^2=50$ et $AB^2=100$**.

      D'abord, $AT=BT$. Ensuite, $AT^2+BT^2=100=AB^2$ : d'après la réciproque du théorème de Pythagore, le triangle est rectangle en $T$. **$ATB$ est un triangle rectangle isocèle en $T$.**

   b. $AT=\sqrt{50}=5\sqrt{2}\approx7.07$. Une unité représente ~10~ pas. **Le trésor est à environ ~71~ pas du chêne.**

5.
   a. Au chêne, on tourne à gauche : $\overrightarrow{GA}(-x\,;-y)$ donne $\overrightarrow{AM}(y\,;-x)$, donc **$M(y\,;-x)$**. Au pin, on tourne à droite : $\overrightarrow{GB}(10-x\,;-y)$ donne $\overrightarrow{BN}(-y\,;x-10)$, donc **$N(10-y\,;x-10)$**.

      $$\begin{align*} \dfrac{y+(10-y)}{2} &= 5 \\ \dfrac{-x+(x-10)}{2} &= -5 \end{align*}$$

      **On obtient $T'(5\,;-5)$, qui ne dépend pas du puits.** C'est le symétrique de $T$ par rapport à la droite $(AB)$.

   b. On a cette fois $M(-y\,;x)$, comme à la question 3), et $N(10-y\,;x-10)$, comme à la question a). Le milieu de $[MN]$ a pour coordonnées :

      $$\begin{align*} \dfrac{-y+(10-y)}{2} &= 5-y \\ \dfrac{x+(x-10)}{2} &= x-5 \end{align*}$$

      **Le milieu est le point de coordonnées $(5-y\,;x-5)$ : il dépend du puits. Sans le puits, on ne peut pas le trouver.**

   c. Le trésor est en $T(5\,;5)$ ou en $T'(5\,;-5)$. **Il faut creuser à deux endroits, au plus.**
