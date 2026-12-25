Soustraire les équations de deux sphères fait disparaître les carrés : il reste l'équation d'un plan. On remplace ainsi un problème de sphères par un problème de plans et de droites.

1. **Les trois sphères.** Le signal parcourt $300\,000\times\dfrac{1}{15}=20\,000$ km en $\dfrac{1}{15}$ s et $300\,000\times\dfrac{1}{12}=25\,000$ km en $\dfrac{1}{12}$ s. Dans l'unité choisie, les distances sont $20$, $20$ et $25$ :

   $$\begin{align*} (x-1)^2+(y-2)^2+(z-20)^2 &= 400 \\ (x-17)^2+(y-2)^2+(z-12)^2 &= 400 \\ (x-1)^2+(y-17)^2+(z-20)^2 &= 625 \end{align*}$$

   **Les soustractions.** Première équation moins deuxième : les termes en $y$ s'éliminent, et

   $$\begin{align*} (x-1)^2-(x-17)^2 &= 32x-288 \\ (z-20)^2-(z-12)^2 &= -16z+256 \end{align*}$$

   Donc $32x-16z-32=0$, c'est-à-dire $2x-z-2=0$.

   Troisième équation moins première : $(y-17)^2-(y-2)^2=625-400$, donc $-30y+285=225$, et $y=2$.

   **La droite.** Le récepteur est dans les plans d'équations $2x-z-2=0$ et $y=2$. Leurs vecteurs normaux $\begin{pmatrix}2\\0\\-1\end{pmatrix}$ et $\begin{pmatrix}0\\1\\0\end{pmatrix}$ ne sont pas colinéaires : ces plans se coupent selon une droite. En posant $x=1+t$, on obtient $z=2x-2=2t$. **Le récepteur est sur la droite de représentation paramétrique, avec $t$ réel :**

   $$\begin{align*} x &= 1+t \\ y &= 2 \\ z &= 2t \end{align*}$$

   **La position.** On remplace dans l'équation de la première sphère :

   $$\begin{align*} t^2+0^2+(2t-20)^2 &= 400 \\ 5t^2-80t+400 &= 400 \\ 5t(t-16) &= 0 \end{align*}$$

   Donc $t=0$ ou $t=16$, ce qui donne les points $(1\,;2\,;0)$ et $(17\,;2\,;32)$. Le second est à $32\,000$ km d'altitude environ, bien au-dessus du sol. **Le récepteur est en $M(1\,;2\,;0)$.** On vérifie : ses distances à $S_1$, $S_2$ et $S_3$ ont pour carrés $400$, $256+144=400$ et $225+400=625$.

2. **L'erreur.** En un millionième de seconde, la lumière parcourt $300\,000\times10^{-6}=0.3$ km. **On se trompe de $300$ m.**

   **Les quatre équations.** Les distances réelles sont $23-b$, $23-b$, $28-b$ et $28-b$ :

   $$\begin{align*} (x-1)^2+(y-2)^2+(z-20)^2 &= (23-b)^2 \\ (x-17)^2+(y-2)^2+(z-12)^2 &= (23-b)^2 \\ (x-1)^2+(y-17)^2+(z-20)^2 &= (28-b)^2 \\ (x+14)^2+(y-2)^2+(z-20)^2 &= (28-b)^2 \end{align*}$$

   **Les soustractions.** Les deux premières équations ont le même second membre : comme à la question 1), on obtient $2x-z-2=0$. Pour les autres, on calcule :

   $$\begin{align*} & (28-b)^2-(23-b)^2 \\ &= 784-56b-529+46b \\ &= 255-10b \end{align*}$$

   Troisième équation moins première : $-30y+285=255-10b$, donc $30y=30+10b$.

   Quatrième équation moins première : $(x+14)^2-(x-1)^2=30x+195$, donc $30x+195=255-10b$ et $30x=60-10b$.

   Enfin $z=2x-2$. **On obtient :**

   $$\begin{align*} x &= 2-\dfrac{b}{3} \\ y &= 1+\dfrac{b}{3} \\ z &= 2-\dfrac{2b}{3} \end{align*}$$

3. **L'équation.** Avec $b=3s$, on a $x=2-s$, $y=1+s$ et $z=2-2s$. On remplace dans la première équation. Le premier membre devient :

   $$\begin{align*} & (1-s)^2+(s-1)^2+(-18-2s)^2 \\ &= 2(s-1)^2+4(s+9)^2 \\ &= 6s^2+68s+326 \end{align*}$$

   Le second membre est $(23-3s)^2=9s^2-138s+529$. En soustrayant le premier membre au second, on obtient $3s^2-206s+203=0$. Le nombre $1$ est une solution, car $3-206+203=0$. Le produit des deux solutions est $\dfrac{203}{3}$ : l'autre solution est $\dfrac{203}{3}$.

   **Le choix.** Pour $s=\dfrac{203}{3}$, on aurait $b=203$, et la distance réelle $23-b$ serait négative : c'est impossible. Donc $s=1$ et $b=3$. **Le récepteur est en $M(1\,;2\,;0)$.** On vérifie avec le quatrième satellite : $15^2+0^2+20^2=625=(28-3)^2$.

   **Le décalage.** Le nombre $b=3$ représente $3\,000$ km, que la lumière parcourt en $\dfrac{3\,000}{300\,000}=0.01$ s. Les distances affichées sont trop grandes, donc les durées mesurées aussi : **l'horloge du récepteur avance de $0.01$ s**.

   **Le quatrième satellite.** Il y a quatre inconnues : $x$, $y$, $z$ et $b$. Avec trois satellites, on n'a que trois équations. Sans celle de $S_4$, d'autres solutions restent possibles. Par exemple, avec $b=0$, les trois autres donnent $y=1$, $z=2x-2$ et $5x^2-90x-43=0$. Le discriminant $8960$ est strictement positif : d'autres points conviendraient, et rien ne permettrait de choisir. Avec quatre satellites, le récepteur connaît sa position et l'heure exacte.
