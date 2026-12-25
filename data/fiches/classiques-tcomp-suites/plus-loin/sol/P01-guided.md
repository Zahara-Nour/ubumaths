La formule des probabilités totales transforme chaque chaîne en suites arithmético-géométriques, que l'on sait étudier.

1.
   a. Les flèches qui partent d'un même état ont pour somme ~1~. Après un jour sec, il pleut donc avec la probabilité ~1-0.8=0.2~ ; après un jour de pluie, il pleut avec la probabilité ~1-0.4=0.6~.

      ```figure
      fenetre: -4.3 ; 4.3 ; -1.08 ; 1.08
      taille: moyenne
      description: Deux ronds, « sec » et « pluie ». Flèche de sec vers pluie : 0.2. Flèche de pluie vers sec : 0.4. Boucle sur sec : 0.8. Boucle sur pluie : 0.6.
      ---
      cercle(point(-1.85, 0, visible=faux), rayon=0.9, couleur="bleu")
      cercle(point(1.85, 0, visible=faux), rayon=0.9, couleur="orange")
      texte(-1.85, 0, "sec")
      texte(1.85, 0, "pluie")
      vecteur(point(-0.985, 0.25, visible=faux), point(0.985, 0.25, visible=faux), couleur="bleu")
      vecteur(point(0.985, -0.25, visible=faux), point(-0.985, -0.25, visible=faux), couleur="orange")
      texte(0, 0.5, "0.2", couleur="bleu")
      texte(0, -0.5, "0.4", couleur="orange")
      arc(point(-3, 0, visible=faux), rayon=0.55, debut=49.889, fin=288.111, couleur="bleu")
      vecteur(point(-2.829, -0.523, visible=faux), point(-2.646, -0.421, visible=faux), couleur="bleu")
      texte(-3.97, 0, "0.8", couleur="bleu")
      arc(point(3, 0, visible=faux), rayon=0.55, debut=229.889, fin=468.111, couleur="orange")
      vecteur(point(2.829, 0.523, visible=faux), point(2.646, 0.421, visible=faux), couleur="orange")
      texte(3.97, 0, "0.6", couleur="orange")
      ```

      $$T=\begin{pmatrix} 0.8 & 0.2 \\ 0.4 & 0.6 \end{pmatrix}$$

   b. Aujourd'hui, il fait sec, donc **~s_1=0.8~**. La distribution de demain est $\begin{pmatrix} 0.8 & 0.2 \end{pmatrix}$. On la multiplie par la colonne 1 de ~T~ :

      $$s_2=0.8\times0.8+0.2\times0.4=0.72$$

   c. Dans ~n~ jours, il fait sec avec la probabilité ~s_n~ et il pleut avec la probabilité ~1-s_n~. D'après la formule des probabilités totales :

      $$\begin{align*} s_{n+1} &= 0.8s_n+0.4(1-s_n) \\ &= 0.4s_n+0.4 \end{align*}$$

   d. La suite constante égale à ~k~ vérifie la relation si ~k=0.4k+0.4~, c'est-à-dire ~0.6k=0.4~, donc $k=\dfrac{2}{3}$.

      On soustrait les égalités ~s_{n+1}=0.4s_n+0.4~ et ~k=0.4k+0.4~ :

      $$s_{n+1}-k=0.4(s_n-k)$$

      La suite ~(s_n-k)~ est donc géométrique, de raison ~0.4~ et de premier terme $1-\dfrac{2}{3}=\dfrac{1}{3}$. Pour tout entier naturel ~n~ :

      $$s_n=\dfrac{2}{3}+\dfrac{1}{3}\times0.4^n$$

      Comme ~0<0.4<1~, $\lim\limits_{n \to +\infty} 0.4^n=0$. Donc $\lim\limits_{n \to +\infty} s_n=\dfrac{2}{3}$.

   e. Le calcul de la question 1) c) n'utilise pas le temps d'aujourd'hui : il ne dépend que des probabilités de passage. Donc ~r_{n+1}=0.4r_n+0.4~, et :

      $$\begin{align*} r_1 &= 0.4\times0+0.4=0.4 \\ r_2 &= 0.4\times0.4+0.4=0.56 \\ r_3 &= 0.4\times0.56+0.4=0.624 \end{align*}$$

      Comme à la question 1) d), la suite de terme général $r_n-\dfrac{2}{3}$ est géométrique de raison ~0.4~. Son premier terme est $0-\dfrac{2}{3}=-\dfrac{2}{3}$. Donc :

      $$r_n=\dfrac{2}{3}-\dfrac{2}{3}\times0.4^n$$

      On obtient $\lim\limits_{n \to +\infty} r_n=\dfrac{2}{3}$. **Les deux limites sont égales** : à long terme, la probabilité d'un jour sec est proche de $\dfrac{2}{3}$, quel que soit le temps d'aujourd'hui. La chaîne « oublie » son état de départ.

   f. Les lignes $\begin{pmatrix} 0.8 & 0.2 \end{pmatrix}$ et $\begin{pmatrix} 0.4 & 0.6 \end{pmatrix}$ sont les distributions de demain, après un jour sec et après un jour de pluie. Leur produit par ~T~ donne donc les distributions d'après-demain. Pour la première ligne :

      $$\begin{align*} 0.8\times0.8+0.2\times0.4 &= 0.72 \\ 0.8\times0.2+0.2\times0.6 &= 0.28 \end{align*}$$

      Pour la seconde ligne :

      $$\begin{align*} 0.4\times0.8+0.6\times0.4 &= 0.56 \\ 0.4\times0.2+0.6\times0.6 &= 0.44 \end{align*}$$

      Donc :

      $$T^2=\begin{pmatrix} 0.72 & 0.28 \\ 0.56 & 0.44 \end{pmatrix}$$

      Le nombre ~0.56~ est la **probabilité qu'il fasse sec dans deux jours, sachant qu'il pleut aujourd'hui**. On retrouve ~r_2~. La matrice ~T^2~ contient les probabilités de passage en deux jours.

2.
   a. Le nombre ~0.7~ est sur la ligne de B et dans la colonne de B : c'est la probabilité qu'un client de B reste chez B l'année suivante.

      On multiplie la ligne de départ par chaque colonne de ~K~ :

      $$\begin{align*} a_1 &= 0.2\times0.8+0.3\times0.2+0.5\times0.2 \\ &= 0.32 \\ b_1 &= 0.2\times0.1+0.3\times0.7+0.5\times0.2 \\ &= 0.33 \\ c_1 &= 0.2\times0.1+0.3\times0.1+0.5\times0.6 \\ &= 0.35 \end{align*}$$

      Après un an, la distribution est $\begin{pmatrix} 0.32 & 0.33 & 0.35 \end{pmatrix}$. La somme est bien ~1~.

   b. On utilise la colonne 1 de ~K~, puis ~b_n+c_n=1-a_n~ :

      $$\begin{align*} a_{n+1} &= 0.8a_n+0.2b_n+0.2c_n \\ &= 0.8a_n+0.2(1-a_n) \\ &= 0.6a_n+0.2 \end{align*}$$

      On utilise de même la colonne 3, puis ~a_n+b_n=1-c_n~ :

      $$\begin{align*} c_{n+1} &= 0.1a_n+0.1b_n+0.6c_n \\ &= 0.1(1-c_n)+0.6c_n \\ &= 0.5c_n+0.1 \end{align*}$$

   c. **Pour ~a_n~.** La suite constante solution vérifie ~x=0.6x+0.2~, donc ~0.4x=0.2~ et ~x=0.5~. Par soustraction, ~a_{n+1}-0.5=0.6(a_n-0.5)~ : la suite ~(a_n-0.5)~ est géométrique, de raison ~0.6~ et de premier terme ~0.2-0.5=-0.3~. Donc :

      $$a_n=0.5-0.3\times0.6^n$$

      **Pour ~c_n~.** La suite constante solution vérifie ~x=0.5x+0.1~, donc ~0.5x=0.1~ et ~x=0.2~. La suite ~(c_n-0.2)~ est géométrique, de raison ~0.5~ et de premier terme ~0.5-0.2=0.3~. Donc :

      $$c_n=0.2+0.3\times0.5^n$$

      **Pour ~b_n~.** Comme ~b_n=1-a_n-c_n~ :

      $$b_n=0.3+0.3\times0.6^n-0.3\times0.5^n$$

   d. Comme ~0<0.6<1~ et ~0<0.5<1~, les suites ~(0.6^n)~ et ~(0.5^n)~ ont pour limite ~0~. Donc :

      $$\begin{align*} \lim\limits_{n \to +\infty} a_n &= 0.5 \\ \lim\limits_{n \to +\infty} b_n &= 0.3 \\ \lim\limits_{n \to +\infty} c_n &= 0.2 \end{align*}$$

      La somme de ces limites est ~1~. On multiplie la ligne $\begin{pmatrix} 0.5 & 0.3 & 0.2 \end{pmatrix}$ par chaque colonne de ~K~ :

      $$\begin{align*} 0.5\times0.8+0.3\times0.2+0.2\times0.2 &= 0.5 \\ 0.5\times0.1+0.3\times0.7+0.2\times0.2 &= 0.3 \\ 0.5\times0.1+0.3\times0.1+0.2\times0.6 &= 0.2 \end{align*}$$

      On retrouve la même ligne : **cette distribution est invariante**.

   e. Un client de A part avec la probabilité ~0.1+0.1=0.2~. La moitié des clients sont chez A, donc la part de l'ensemble des clients qui quitte A est :

      $$0.5\times0.2=0.1$$

      Les clients de B et ceux de C rejoignent A avec la probabilité ~0.2~. La part qui arrive chez A est :

      $$0.3\times0.2+0.2\times0.2=0.1$$

      Chaque année, ~10~ % de l'ensemble des clients quittent A et ~10~ % y arrivent : les départs et les arrivées se compensent. **Les parts de marché sont figées, mais pas les clients** : ils continuent à changer d'opérateur.

3.
   a. Chaque changement d'état a la probabilité ~1~ :

      $$L=\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$

      Les deux colonnes donnent $0.5\times0+0.5\times1=0.5$ et $0.5\times1+0.5\times0=0.5$. On retrouve $\begin{pmatrix} 0.5 & 0.5 \end{pmatrix}$ : cette distribution est **invariante**.

   b. À chaque seconde, la lampe change d'état. Les quatre distributions suivantes sont :

      $$\begin{pmatrix} 0 & 1 \end{pmatrix},\ \begin{pmatrix} 1 & 0 \end{pmatrix},\ \begin{pmatrix} 0 & 1 \end{pmatrix},\ \begin{pmatrix} 1 & 0 \end{pmatrix}$$

      La probabilité que la lampe soit allumée vaut ~1~ si ~n~ est pair et ~0~ si ~n~ est impair. Elle ne se rapproche d'aucun nombre : **elle n'a pas de limite**.

   c. **Non.** La lampe a une distribution invariante, $\begin{pmatrix} 0.5 & 0.5 \end{pmatrix}$, mais, si elle est allumée au départ, sa distribution alterne sans fin et ne s'en approche pas.
