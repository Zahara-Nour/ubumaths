Une grandeur ~y~ dépend du temps ~t~ et grandit d'autant plus vite qu'elle est grande : sa vitesse de croissance est égale à son carré. On étudie donc l'équation différentielle $(E)$ : $y'=y^2$. Une solution est une fonction dérivable sur un intervalle ~I~, et elle vérifie l'égalité en tout ~t~ de ~I~.


1. Résoudre l'équation $(E)$. Soit ~y~ une solution qui ne s'annule pas sur ~I~. On pose $z=\dfrac{1}{y}$.
   a. Justifier que ~z~ est dérivable sur ~I~ et montrer que $z'=-1$.
   b. En déduire qu'il existe un réel ~C~ tel que, pour tout ~t~ de ~I~, $y(t)=\dfrac{1}{C-t}$.
   c. Réciproquement, soit ~C~ un réel. Vérifier que la fonction $t\mapsto\dfrac{1}{C-t}$ est une solution de $(E)$ sur tout intervalle qui ne contient pas ~C~. La fonction nulle est-elle aussi une solution ?
2. Une explosion.
   a. Déterminer la solution ~f~ de $(E)$ qui ne s'annule pas, définie sur $]-\infty\,;1[$ et telle que ~f(0)=1~.
   b. Déterminer la limite de ~f(t)~ quand ~t~ tend vers ~1~, avec ~t<1~. Interpréter graphiquement. On dit que la solution explose à l'instant ~1~.
   c. Soit ~g~ la solution sur $\mathbb{R}$ de l'équation $y'=y$ telle que ~g(0)=1~. Déterminer ~g~. Dépasse-t-elle tout nombre fixé d'avance ? Explose-t-elle à un certain instant ?
3. Une solution pour toujours ? On suppose qu'il existe une solution ~y~ de $(E)$ sur $[0\,;+\infty[$ telle que ~y(0)=1~.
   a. Déterminer le sens de variation de ~y~. En déduire que ~y~ ne s'annule pas.
   b. Soit $z=\dfrac{1}{y}$. Calculer ~z(t)~ pour tout $t\geqslant0$, puis ~z(1)~. Conclure.
4. Changer la valeur de départ.
   a. Soit ~A>0~. À quel instant explose la solution qui ne s'annule pas et qui vaut ~A~ à l'instant ~0~ ? Que devient cet instant quand on double ~A~ ?
   b. Déterminer la solution sur $[0\,;+\infty[$ qui ne s'annule pas et qui vaut ~-1~ à l'instant ~0~. Déterminer sa limite en $+\infty$. Explose-t-elle ?
5. Ce que voit un programme. Quand ~h~ est petit, $y(t+h)$ est proche de $y(t)+h\,y'(t)$, c'est-à-dire de $y(t)+h\,y(t)^2$. La méthode d'Euler part de ~y(0)=1~ et répète ce calcul ~n~ fois avec le pas $h=\dfrac{1}{n}$, pour aller de l'instant ~0~ à l'instant ~1~.
   a. Recopier et compléter la fonction, qui renvoie la valeur obtenue à l'instant ~1~.

      ```python
      def euler(n):
          y = 1
          for i in range(n):
              y = ...
          return y
      ```

   b. `euler(10)` renvoie environ ~6.13~, `euler(100)` environ ~30.4~ et `euler(1000)` environ ~193~. Le programme signale-t-il l'explosion ? Qu'est-ce qui la trahit ?
6. La « fin du monde ». En 1960, dans la revue Science, les chercheurs von Foerster, Mora et Amiot la placent au 13 novembre 2026 : ils ont remarqué que la population mondiale suit presque une équation du type $y'=ky^2$. Voici un modèle simplifié. Pour l'année ~t~, avec ~t<2027~, la population, en milliards d'habitants, est $P(t)=\dfrac{200}{2027-t}$.
   a. Vérifier que ~P~ est solution de l'équation $y'=\dfrac{1}{200}y^2$ sur $]-\infty\,;2027[$.
   b. Recopier et compléter le tableau. Arrondir au centième. Jusqu'à quand le modèle est-il bon ?

      | Année | Modèle | Observé |
      | --- | --- | --- |
      | $1700$ | $0.61$ | $0.6$ |
      | $1800$ | … | $1.0$ |
      | $1900$ | … | $1.6$ |
      | $1960$ | … | $3.0$ |
      | $2000$ | … | $6.1$ |
      | $2020$ | … | $7.8$ |

   c. Montrer que, dans ce modèle, la population de l'année ~t~ a doublé au bout de $\dfrac{2027-t}{2}$ années. Calculer cette durée à partir de 1700, puis de 1960. Quelle différence avec une croissance exponentielle ?
