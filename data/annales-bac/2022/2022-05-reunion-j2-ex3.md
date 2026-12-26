*Cet exercice est un questionnaire à choix multiples. Pour chacune des questions suivantes, une seule des quatre réponses proposées est exacte. Une réponse fausse, une réponse multiple ou l'absence de réponse à une question ne rapporte ni n'enlève de point. Pour répondre, indiquer sur la copie le numéro de la question et la lettre de la réponse choisie. Aucune justification n'est demandée.*

1. Soit $g$ la fonction définie sur $\mathbb{R}$ par $g(x)=x^{1000}+x$.

   On peut affirmer que :
   1. la fonction $g$ est concave sur $\mathbb{R}$.
   2. la fonction $g$ est convexe sur $\mathbb{R}$.
   3. la fonction $g$ possède exactement un point d'inflexion.
   4. la fonction $g$ possède exactement deux points d'inflexion.
2. On considère une fonction $f$ définie et dérivable sur $\mathbb{R}$. On note $f'$ sa fonction dérivée.

   On note $\mathcal{C}$ la courbe représentative de $f$.

   On note $\Gamma$ la courbe représentative de $f'$.

   On a tracé ci-dessous la courbe $\Gamma$.

   ```figure
   fenetre: -1.7 ; 3.4 ; -1.6 ; 1.5
   taille: grande
   axes: oui
   grille: 1 ; 1
   graduations: non
   description: Courbe Gamma de la fonction dérivée f'. Elle monte, coupe l'axe des abscisses en -1, atteint son point le plus haut au point de coordonnées (0 ; 1), puis redescend vers l'axe des abscisses en restant au-dessus.
   ---
   pour k de 0 a 50:
       a = -1.4 + 0.1 * k
       b = a + 0.1
       U = point(a, (a + 1) * exp(-a), visible=faux)
       V = point(b, (b + 1) * exp(-b), visible=faux)
       c = segment(U, V, couleur="rouge")
   texte(-1.2, 0.2, "−1")
   texte(1, -0.12, "1", ancre="haut")
   texte(2, -0.12, "2", ancre="haut")
   texte(3, -0.12, "3", ancre="haut")
   texte(-0.12, 1.15, "1", ancre="droite")
   texte(-0.12, -1, "−1", ancre="droite")
   texte(1.65, 0.8, "Γ", couleur="rouge")
   ```

   On note $T$ la tangente à la courbe $\mathcal{C}$ au point d'abscisse $0$.

   On peut affirmer que la tangente $T$ est parallèle à la droite d'équation :
   1. $y=x$
   2. $y=0$
   3. $y=1$
   4. $x=0$
3. On considère la suite $(u_n)$ définie pour tout entier naturel $n$ par $u_n=\dfrac{(-1)^n}{n+1}$.

   On peut affirmer que la suite $(u_n)$ est :
   1. majorée et non minorée.
   2. minorée et non majorée.
   3. bornée.
   4. non majorée et non minorée.
4. Soit $k$ un nombre réel non nul.

   Soit $(v_n)$ une suite définie pour tout entier naturel $n$.

   On suppose que $v_0=k$ et que pour tout $n$, on a $v_n\times v_{n+1}<0$.

   On peut affirmer que $v_{10}$ est :
   1. positif.
   2. négatif.
   3. du signe de $k$.
   4. du signe de $-k$.
5. On considère la suite $(w_n)$ définie pour tout entier naturel $n$ par :

   $$w_{n+1}=2w_n-4\quad\text{et}\quad w_2=8$$

   On peut affirmer que :
   1. $w_0=0$.
   2. $w_0=5$.
   3. $w_0=10$.
   4. Il n'est pas possible de calculer $w_0$.
6. Une cellule se reproduit en se divisant en deux cellules identiques, qui se divisent à leur tour, et ainsi de suite. On appelle *temps de génération* le temps nécessaire pour qu'une cellule donnée se divise en deux cellules. On a mis en culture 1 cellule. Au bout de 4 heures, il y a environ $4\,000$ cellules.

   On peut affirmer que le temps de génération est environ égal à :
   1. moins d'une minute.
   2. 12 minutes.
   3. 20 minutes.
   4. 1 heure.
