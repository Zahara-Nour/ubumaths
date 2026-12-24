*Cet exercice est un questionnaire à choix multiples. Pour chacune des six questions suivantes, une seule des quatre réponses proposées est exacte. Une réponse fausse, une réponse multiple ou l'absence de réponse à une question ne rapporte ni n'enlève de point. Pour répondre, indiquer sur la copie le numéro de la question et la lettre de la réponse choisie. Aucune justification n'est demandée.*

1. On considère la fonction $g$ définie et dérivable sur $]0\,;\,+\infty[$ par :

   $$g(x)=\ln\left(x^2+x+1\right).$$

   Pour tout nombre réel $x$ strictement positif :
   1. $g'(x)=\dfrac{1}{2x+1}$
   2. $g'(x)=\dfrac{1}{x^2+x+1}$
   3. $g'(x)=\ln(2x+1)$
   4. $g'(x)=\dfrac{2x+1}{x^2+x+1}$
2. La fonction $x\mapsto\ln(x)$ admet pour primitive sur $]0\,;\,+\infty[$ la fonction :
   1. $x\mapsto\ln(x)$
   2. $x\mapsto\dfrac{1}{x}$
   3. $x\mapsto x\ln(x)-x$
   4. $x\mapsto\dfrac{\ln(x)}{x}$
3. On considère la suite $(a_n)$ définie pour tout $n$ dans $\mathbb{N}$ par :

   $$a_n=\dfrac{1-3^n}{1+2^n}.$$

   La limite de la suite $(a_n)$ est égale à :
   1. $-\infty$
   2. $-1$
   3. $1$
   4. $+\infty$
4. On considère une fonction $f$ définie et dérivable sur $[-2\,;\,2]$. Le tableau de variations de la fonction $f'$ dérivée de la fonction $f$ sur l'intervalle $[-2\,;\,2]$ est donné par :

   ```variation
   variable: x
   domain: -2, -1, 0, 2

   variation: f'(x)
     -2: 1, top
     -1: 0, center
     0: -2, bottom
     2: -1, top
   ```

   La fonction $f$ est :
   1. convexe sur $[-2\,;\,-1]$
   2. concave sur $[0\,;\,1]$
   3. convexe sur $[-1\,;\,2]$
   4. concave sur $[-2\,;\,0]$
5. On donne ci-dessous la courbe représentative de la dérivée $f'$ d'une fonction $f$ définie sur l'intervalle $[-2\,;\,4]$.

   ```courbe
   x: -2.2 ; 4.2
   y: -3.2 ; 3.2
   grille: 1 ; 1
   g(x) = (x-1)*abs(x-1)-2*(x-1)   bleu
   description: Courbe de la fonction dérivée f'. Elle monte depuis le point (−2 ; −3), coupe l'axe des abscisses en −1, atteint un maximum au point (0 ; 1), redescend en coupant l'axe en 1, atteint un minimum au point (2 ; −1), puis remonte en coupant l'axe en 3, jusqu'au point (4 ; 3).
   ```

   Par lecture graphique de la courbe de $f'$, déterminer l'affirmation correcte pour $f$ :
   1. $f$ est décroissante sur $[0\,;\,2]$
   2. $f$ est décroissante sur $[-1\,;\,0]$
   3. $f$ admet un maximum en $1$ sur $[0\,;\,2]$
   4. $f$ admet un maximum en $3$ sur $[2\,;\,4]$
6. Une action est cotée à 57 €. Sa valeur augmente de 3 % tous les mois.

   La fonction Python `seuil()` qui renvoie le nombre de mois à attendre pour que sa valeur dépasse 200 € est :
   1. ```python
      def seuil():
          m = 0
          v = 57
          while v < 200:
              m = m + 1
              v = v * 1.03
          return m
      ```
   2. ```python
      def seuil():
          m = 0
          v = 57
          while v > 200:
              m = m + 1
              v = v * 1.03
          return m
      ```
   3. ```python
      def seuil():
          v = 57
          for i in range(200):
              v = v * 1.03
          return v
      ```
   4. ```python
      def seuil():
          m = 0
          v = 57
          if v < 200:
              m = m + 1
          else:
              v = v * 1.03
          return m
      ```
