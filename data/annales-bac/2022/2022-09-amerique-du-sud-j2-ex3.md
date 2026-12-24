La population d'une espèce en voie de disparition est surveillée de près dans une réserve naturelle.

Les conditions climatiques ainsi que le braconnage font que cette population diminue de $10\,\%$ chaque année.

Afin de compenser ces pertes, on réintroduit dans la réserve $100$ individus à la fin de chaque année.

On souhaite étudier l'évolution de l'effectif de cette population au cours du temps. Pour cela, on modélise l'effectif de la population de l'espèce par la suite $(u_n)$ où $u_n$ représente l'effectif de la population au début de l'année $2020+n$.

On admet que pour tout entier naturel $n$, $u_n\geqslant0.$

Au début de l'année 2020, la population étudiée compte $2\,000$ individus, ainsi $u_0=2\,000.$

1. Justifier que la suite $(u_n)$ vérifie la relation de récurrence :

   $$u_{n+1}=0{,}9u_n+100.$$
2. Calculer $u_1$, puis $u_2$.
3. Démontrer par récurrence que pour tout entier naturel $n$ : $1\,000<u_{n+1}\leqslant u_n$.
4. La suite $(u_n)$ est-elle convergente ? Justifier la réponse.
5. On considère la suite $(v_n)$ définie pour tout entier naturel $n$ par $v_n=u_n-1\,000$.
   1. Montrer que la suite $(v_n)$ est géométrique de raison $0{,}9$.
   2. En déduire que, pour tout entier naturel $n$, $u_n=1\,000\left(1+0{,}9^n\right)$.
   3. Déterminer la limite de la suite $(u_n)$. En donner une interprétation dans le contexte de cet exercice.
6. On souhaite déterminer le nombre d'années nécessaires pour que l'effectif de la population passe en dessous d'un certain seuil $S$ (avec $S>1\,000$).
   1. Déterminer le plus petit entier $n$ tel que $u_n\leqslant1\,020$.

      Justifier la réponse par un calcul.
   2. Dans le programme Python ci-dessous, la variable `n` désigne le nombre d'années écoulées depuis 2020, la variable `u` désigne l'effectif de la population.

      Recopier et compléter ce programme afin qu'il retourne le nombre d'années nécessaires pour que l'effectif de la population passe en dessous du seuil $S$.

      ```python
      def population(S):
          n = 0
          u = 2000

          while ..........:
              u = ...
              n = ...
          return ...
      ```
