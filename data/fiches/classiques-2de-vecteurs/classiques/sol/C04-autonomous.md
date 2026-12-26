L'idée est de traduire le parchemin avec des vecteurs, puis de regarder si les coordonnées du puits disparaissent du résultat.

1. Le vecteur $\overrightarrow{AM}$ est le quart de tour à droite de $\overrightarrow{GA}$, et $\overrightarrow{BN}$ est le quart de tour à gauche de $\overrightarrow{GB}$. Voici deux exemples.

   - Pour $G(2\,;-4)$ : $\overrightarrow{GA}(-2\,;4)$ donne $\overrightarrow{AM}(4\,;2)$, donc $M(4\,;2)$. Et $\overrightarrow{GB}(8\,;4)$ donne $\overrightarrow{BN}(-4\,;8)$, donc $N(6\,;8)$. Le milieu de $[MN]$ est $T(5\,;5)$.
   - Pour $G(6\,;2)$ : $\overrightarrow{GA}(-6\,;-2)$ donne $\overrightarrow{AM}(-2\,;6)$, donc $M(-2\,;6)$. Et $\overrightarrow{GB}(4\,;-2)$ donne $\overrightarrow{BN}(2\,;4)$, donc $N(12\,;4)$. Le milieu de $[MN]$ est encore $T(5\,;5)$.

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

   **On conjecture que le trésor est toujours en $T(5\,;5)$, quelle que soit la position du puits.**

2.
   a. On a $\overrightarrow{GA}(-x\,;-y)$. Un quart de tour à droite donne $\overrightarrow{AM}(-y\,;x)$, donc $M(-y\,;x)$.

      On a $\overrightarrow{GB}(10-x\,;-y)$. Un quart de tour à gauche donne $\overrightarrow{BN}(y\,;10-x)$, donc $N(10+y\,;10-x)$. Les coordonnées du milieu de $[MN]$ sont :

      $$\begin{align*} \dfrac{-y+(10+y)}{2} &= \dfrac{10}{2}=5 \\ \dfrac{x+(10-x)}{2} &= \dfrac{10}{2}=5 \end{align*}$$

      Les nombres ~x~ et ~y~ ont disparu : **le trésor est en $T(5\,;5)$, quelle que soit la position du puits.**

      Un trajet possible : partir du chêne, faire ~50~ pas vers le pin, tourner d'un quart de tour à gauche, puis faire encore ~50~ pas.

   b. On a $\overrightarrow{AT}(5\,;5)$, $\overrightarrow{BT}(-5\,;5)$ et $\overrightarrow{AB}(10\,;0)$, donc $AT^2=BT^2=50$ et $AB^2=100$. On a $AT=BT$ et $AT^2+BT^2=AB^2$. D'après la réciproque du théorème de Pythagore, **$ATB$ est un triangle rectangle isocèle en $T$**.

      De plus, $AT=\sqrt{50}=5\sqrt{2}\approx7.07$, et une unité représente ~10~ pas. **Le trésor est à environ ~71~ pas du chêne.**

3.
   a. Au chêne, $\overrightarrow{GA}(-x\,;-y)$ donne $\overrightarrow{AM}(y\,;-x)$, donc $M(y\,;-x)$. Au pin, $\overrightarrow{GB}(10-x\,;-y)$ donne $\overrightarrow{BN}(-y\,;x-10)$, donc $N(10-y\,;x-10)$. Les coordonnées du milieu sont :

      $$\begin{align*} \dfrac{y+(10-y)}{2} &= 5 \\ \dfrac{-x+(x-10)}{2} &= -5 \end{align*}$$

      **On arrive toujours au point $T'(5\,;-5)$**, symétrique de $T$ par rapport à $(AB)$. Si l'on hésite entre droite et gauche, il suffit donc de creuser à deux endroits.

   b. On a cette fois $M(-y\,;x)$ et $N(10-y\,;x-10)$. Les coordonnées du milieu sont :

      $$\begin{align*} \dfrac{-y+(10-y)}{2} &= 5-y \\ \dfrac{x+(x-10)}{2} &= x-5 \end{align*}$$

      Le milieu a pour coordonnées $(5-y\,;x-5)$ : il change avec le puits. **Non, on ne peut plus le trouver.**
