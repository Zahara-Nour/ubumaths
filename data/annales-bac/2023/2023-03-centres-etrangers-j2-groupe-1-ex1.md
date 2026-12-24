*Cet exercice est un questionnaire à choix multiples. Pour chaque question, une seule des quatre propositions est exacte. Indiquer sur la copie le numéro de la question et la lettre de la proposition choisie. Aucune justification n'est demandée.*

*Pour chaque question, une réponse exacte rapporte un point. Une réponse fausse, une réponse multiple ou l'absence de réponse ne rapporte ni n'enlève de point.*

1. Soit $f$ la fonction définie sur $\mathbb{R}$ par $f(x)=x\,\mathrm{e}^x$.

   Une primitive $F$ sur $\mathbb{R}$ de la fonction $f$ est définie par :
   1. $F(x)=\dfrac{x^2}{2}\,\mathrm{e}^x$
   2. $F(x)=(x-1)\,\mathrm{e}^x$
   3. $F(x)=(x+1)\,\mathrm{e}^x$
   4. $F(x)=\dfrac{1}{2}x\,\mathrm{e}^{x^2}$
2. La courbe $\mathcal{C}$ ci-dessous représente une fonction $f$ définie et deux fois dérivable sur $]0\,;\,+\infty[$. On sait que :

   - le maximum de la fonction $f$ est atteint au point d'abscisse $3$ ;
   - le point $P$ d'abscisse $5$ est l'unique point d'inflexion de la courbe $\mathcal{C}$.

   ```figure
   fenetre: -1 ; 14 ; -3 ; 6.2
   taille: grande
   axes: oui
   grille: 1
   graduations: 1
   description: La courbe C monte de très bas, tout près de l'axe des ordonnées, coupe l'axe des abscisses en x = 1, atteint son maximum, environ 4,5, pour x = 3, puis redescend en restant au-dessus de l'axe des abscisses, dont elle se rapproche. En pointillés, la tangente au point P d'abscisse 5 : la courbe est sous cette tangente avant P et au-dessus après P. Une petite flèche double horizontale marque la tangente au maximum.
   ---
   pour k de 0 a 34:
     segment(point(0.57 + 0.1*k, 10*(k*0.1 - 0.43)*exp(-0.285 - 0.05*k), visible=faux), point(0.67 + 0.1*k, 10*(k*0.1 - 0.33)*exp(-0.335 - 0.05*k), visible=faux), couleur="rouge", epaisseur=2)
   pour k de 0 a 49:
     segment(point(4.07 + 0.2*k, 10*(3.07 + 0.2*k)*exp(-2.035 - 0.1*k), visible=faux), point(4.27 + 0.2*k, 10*(3.27 + 0.2*k)*exp(-2.135 - 0.1*k), visible=faux), couleur="rouge", epaisseur=2)
   t = segment(point(1.447, 6.2, visible=faux), point(12.655, -3, visible=faux), couleur="noir", trait="tirets", epaisseur=1)
   v1 = vecteur(0.6, 0, ancre=(3, 4.463), couleur="noir")
   v2 = vecteur(-0.6, 0, ancre=(3, 4.463), couleur="noir")
   P = point(5, 3.283, etiquette="haut-droite", forme="croix")
   texte(1.35, -2, "C", couleur="rouge")
   ```

   On a :
   1. pour tout $x\in\,]0\,;\,5[$, $f(x)$ et $f'(x)$ sont de même signe ;
   2. pour tout $x\in\,]5\,;\,+\infty[$, $f(x)$ et $f'(x)$ sont de même signe ;
   3. pour tout $x\in\,]0\,;\,5[$, $f'(x)$ et $f''(x)$ sont de même signe ;
   4. pour tout $x\in\,]5\,;\,+\infty[$, $f(x)$ et $f''(x)$ sont de même signe.
3. On considère la fonction $g$ définie sur $[0\,;\,+\infty[$ par $g(t)=\dfrac{a}{b+\mathrm{e}^{-t}}$ où $a$ et $b$ sont deux nombres réels.

   On sait que $g(0)=2$ et $\lim\limits_{t\to+\infty}g(t)=3$.

   Les valeurs de $a$ et $b$ sont :
   1. $a=2$ et $b=3$
   2. $a=4$ et $b=\dfrac{4}{3}$
   3. $a=4$ et $b=1$
   4. $a=6$ et $b=2$
4. Alice dispose de deux urnes A et B contenant chacune quatre boules indiscernables au toucher. L'urne A contient deux boules vertes et deux boules rouges. L'urne B contient trois boules vertes et une boule rouge.

   Alice choisit au hasard une urne puis une boule dans cette urne. Elle obtient une boule verte.

   La probabilité qu'elle ait choisi l'urne B est :
   1. $\dfrac{3}{8}$
   2. $\dfrac{1}{2}$
   3. $\dfrac{3}{5}$
   4. $\dfrac{5}{8}$
5. On pose $S=1+\dfrac{1}{2}+\dfrac{1}{3}+\dfrac{1}{4}+\cdots+\dfrac{1}{100}$.

   Parmi les scripts Python ci-dessous, celui qui permet de calculer la somme $S$ est :
   1. ```python
      def somme_a():
          S=0
          for k in range(100):
              S=1/(k+1)
          return S
      ```
   2. ```python
      def somme_b():
          S=0
          for k in range(100):
              S=S+1/(k+1)
          return S
      ```
   3. ```python
      def somme_c():
          k=0
          while S<100:
              S=S+1/(k+1)
          return S
      ```
   4. ```python
      def somme_d():
          k=0
          while k<100:
              S=S+1/(k+1)
          return S
      ```
