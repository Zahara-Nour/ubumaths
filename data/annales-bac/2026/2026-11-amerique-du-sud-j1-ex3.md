*Cet exercice est un questionnaire à choix multiples. Pour chacune des questions suivantes, une seule des quatre réponses proposées est exacte. Une réponse fausse, une réponse multiple ou l'absence de réponse à une question ne rapporte ni n'enlève de point.*

*Pour répondre, indiquer sur la copie le numéro de la question et la lettre de la réponse choisie. Aucune justification n'est demandée.*

1. On donne ci-dessous, dans un repère orthonormé du plan, la courbe représentative de la fonction dérivée $f'$ d'une fonction $f$ définie et dérivable sur l'intervalle $[-3\,;\,4]$.

   ```figure
   fenetre: -5 ; 5 ; -5 ; 5
   taille: grande
   axes: oui
   grille: 0.5 ; 0.5
   graduations: non
   description: Courbe de la fonction dérivée f′ sur l'intervalle [−3 ; 4], dans un repère orthonormé. Elle part du point (−3 ; 0), monte jusqu'au point (−2 ; 3), descend en coupant l'axe des abscisses en −1 jusqu'au point (0 ; −4), remonte en coupant l'axe des abscisses en 2 jusqu'au point (3 ; 3), puis descend jusqu'au point (4 ; 1).
   ---
   pour k de 0 a 9:
       a = 0.1 * k
       b = a + 0.1
       U = point(-3 + a * (1.5 + a * ((-0.75) + a * 0.25)), 0 + a * (4.5 + a * (0 + a * (-1.5))), visible=faux)
       V = point(-3 + b * (1.5 + b * ((-0.75) + b * 0.25)), 0 + b * (4.5 + b * (0 + b * (-1.5))), visible=faux)
       c = segment(U, V, couleur="bleu")
   pour k de 0 a 9:
       a = 0.1 * k
       b = a + 0.1
       U = point(-2 + a * (0.75 + a * (0 + a * 0.25)), 3 + a * (0 + a * ((-4.5) + a * 1.5)), visible=faux)
       V = point(-2 + b * (0.75 + b * (0 + b * 0.25)), 3 + b * (0 + b * ((-4.5) + b * 1.5)), visible=faux)
       c = segment(U, V, couleur="bleu")
   pour k de 0 a 9:
       a = 0.1 * k
       b = a + 0.1
       U = point(-1 + a * (1.5 + a * ((-1.5) + a * 1)), 0 + a * ((-4.5) + a * ((-3) + a * 3.5)), visible=faux)
       V = point(-1 + b * (1.5 + b * ((-1.5) + b * 1)), 0 + b * ((-4.5) + b * ((-3) + b * 3.5)), visible=faux)
       c = segment(U, V, couleur="bleu")
   pour k de 0 a 9:
       a = 0.1 * k
       b = a + 0.1
       U = point(0 + a * (1.5 + a * (1.5 + a * (-1))), -4 + a * (0 + a * (10.5 + a * (-6.5))), visible=faux)
       V = point(0 + b * (1.5 + b * (1.5 + b * (-1))), -4 + b * (0 + b * (10.5 + b * (-6.5))), visible=faux)
       c = segment(U, V, couleur="bleu")
   pour k de 0 a 9:
       a = 0.1 * k
       b = a + 0.1
       U = point(2 + a * (0.75 + a * (0.75 + a * (-0.5))), 0 + a * (0.75 + a * (7.5 + a * (-5.25))), visible=faux)
       V = point(2 + b * (0.75 + b * (0.75 + b * (-0.5))), 0 + b * (0.75 + b * (7.5 + b * (-5.25))), visible=faux)
       c = segment(U, V, couleur="bleu")
   pour k de 0 a 9:
       a = 0.1 * k
       b = a + 0.1
       U = point(3 + a * (0.75 + a * (0 + a * 0.25)), 3 + a * (0 + a * ((-3) + a * 1)), visible=faux)
       V = point(3 + b * (0.75 + b * (0 + b * 0.25)), 3 + b * (0 + b * ((-3) + b * 1)), visible=faux)
       c = segment(U, V, couleur="bleu")
   g5 = segment(point(-4, -0.08, visible=faux), point(-4, 0.08, visible=faux), couleur="noir")
   h5 = segment(point(-0.08, -4, visible=faux), point(0.08, -4, visible=faux), couleur="noir")
   g6 = segment(point(-3, -0.08, visible=faux), point(-3, 0.08, visible=faux), couleur="noir")
   h6 = segment(point(-0.08, -3, visible=faux), point(0.08, -3, visible=faux), couleur="noir")
   g7 = segment(point(-2, -0.08, visible=faux), point(-2, 0.08, visible=faux), couleur="noir")
   h7 = segment(point(-0.08, -2, visible=faux), point(0.08, -2, visible=faux), couleur="noir")
   g8 = segment(point(-1, -0.08, visible=faux), point(-1, 0.08, visible=faux), couleur="noir")
   h8 = segment(point(-0.08, -1, visible=faux), point(0.08, -1, visible=faux), couleur="noir")
   g10 = segment(point(1, -0.08, visible=faux), point(1, 0.08, visible=faux), couleur="noir")
   h10 = segment(point(-0.08, 1, visible=faux), point(0.08, 1, visible=faux), couleur="noir")
   g11 = segment(point(2, -0.08, visible=faux), point(2, 0.08, visible=faux), couleur="noir")
   h11 = segment(point(-0.08, 2, visible=faux), point(0.08, 2, visible=faux), couleur="noir")
   g12 = segment(point(3, -0.08, visible=faux), point(3, 0.08, visible=faux), couleur="noir")
   h12 = segment(point(-0.08, 3, visible=faux), point(0.08, 3, visible=faux), couleur="noir")
   g13 = segment(point(4, -0.08, visible=faux), point(4, 0.08, visible=faux), couleur="noir")
   h13 = segment(point(-0.08, 4, visible=faux), point(0.08, 4, visible=faux), couleur="noir")
   texte(-4, -0.4, "−4")
   texte(-0.62, -4, "−4")
   texte(-3, -0.4, "−3")
   texte(-0.82, -3, "−3")
   texte(-2, -0.4, "−2")
   texte(0.4, -2, "−2")
   texte(-1.3, -0.4, "−1")
   texte(0.4, -1, "−1")
   texte(1, -0.4, "1")
   texte(-0.35, 1, "1")
   texte(2.2, -0.4, "2")
   texte(-0.35, 2, "2")
   texte(3, -0.4, "3")
   texte(-0.35, 3, "3")
   texte(4, -0.4, "4")
   texte(-0.35, 4, "4")
   texte(4.75, -0.4, "x")
   texte(-0.35, 4.75, "y")
   texte(3.85, 2.8, "𝒞", couleur="bleu")
   texte(4.2, 2.6, "f′", couleur="bleu")
   ```

   Par lecture graphique, déterminer l'affirmation correcte pour la fonction $f$ :

   1. La fonction $f$ est convexe sur l'intervalle $[-2\,;\,-1]$
   2. La fonction $f$ est concave sur l'intervalle $[-1\,;\,2]$
   3. La fonction $f$ est concave sur l'intervalle $[-2\,;\,0]$
   4. La fonction $f$ admet exactement deux points d'inflexion sur l'intervalle $[-3\,;\,4]$
2. Une école de rugby compte 20 joueurs. Les matchs auxquels peut participer cette école se jouent à 10. Combien d'équipes différentes cette école peut-elle former ?
   1. $\dbinom{20}{10}$
   2. $20^{10}$
   3. $20\times19\times18\times\cdots\times11$
   4. $10^{20}$
3. On considère la suite $(u_n)$ définie par $u_0=1$ et $u_{n+1}=\dfrac{3}{2}u_n+3$.

   La fonction Python suivante, dont la ligne 4 est incomplète, doit renvoyer la plus petite valeur de l'entier $n$ tel que $u_n\geqslant100$.

   ```python
   def suite():
       u = 1
       n = 0
       while ..........:   # ligne 4
           u = 1.5*u + 3
           n = n + 1
       return n
   ```

   La ligne 4 doit être complétée par :

   1. `u <= 100`
   2. `u >= 100`
   3. `u < 100`
   4. `n <= 100`
4. La solution de l'équation différentielle $y'+3y=\dfrac{9}{2}$ qui vérifie $f(1)=0$ est la fonction $f$ définie sur $\mathbb{R}$ par :
   1. $f(x)=\dfrac{3}{2}$
   2. $f(x)=\mathrm{e}^{-3x}+\dfrac{3}{2}$
   3. $f(x)=\dfrac{3}{2}\,\mathrm{e}^{3(1-x)}-\dfrac{3}{2}$
   4. $f(x)=-\dfrac{3}{2}\,\mathrm{e}^{3(1-x)}+\dfrac{3}{2}$
