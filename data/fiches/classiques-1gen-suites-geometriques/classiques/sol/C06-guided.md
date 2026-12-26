L'idée : tout dépend du nombre moyen de personnes qu'un malade contamine. S'il est plus grand que ~1~, l'épidémie grandit. S'il est plus petit que ~1~, elle recule.

1.
   a. Chaque malade en contamine ~3~ : d'une génération à la suivante, on multiplie par ~3~. **On trouve ~c(1)=30~, ~c(2)=90~ et ~c(3)=270~.**
   b. On passe d'un terme au suivant en multipliant toujours par ~3~. **La suite ~c~ est géométrique, de raison ~3~.** Son premier terme est ~c(0)=10~. **Donc $c(n)=10\times3^n$.**

      ```courbe
      x: 0 ; 5
      y: 0 ; 900
      grille: 1 ; 100
      axes: x = génération ; y = nouveaux malades
      c(n) = 10*3^n pour n de 0 à 4   bleu
      taille: moyenne
      description: Cinq points non reliés, qui montent de plus en plus vite : (0 ; 10), (1 ; 30), (2 ; 90), (3 ; 270) et (4 ; 810).
      ```

      Les points montent de plus en plus vite : c'est une croissance exponentielle.

   c. $30\div5=6$ : c'est la génération ~6~. Or $c(6)=10\times3^6=7\,290$. **Au bout de ~30~ jours, il y a $7\,290$ nouveaux malades.**

2.
   a. La suite ~c~ est croissante, car ses termes sont strictement positifs et sa raison ~3~ est plus grande que ~1~. À la calculatrice, $c(10)=590\,490$ et $c(11)=1\,771\,470$. Donc $c(10)<1\,000\,000$ et $c(11)>1\,000\,000$. **C'est la génération ~11~. Comme $11\times5=55$, c'est au bout de ~55~ jours.**
   b. $c(15)=10\times3^{15}=143\,489\,070$. **Cela ferait plus de ~143~ millions de nouveaux malades, environ le double de la population de la France.** C'est impossible dans ce pays.
   c. Au début, toutes les personnes rencontrées peuvent tomber malades. Ensuite, un malade rencontre de plus en plus de personnes déjà touchées, donc protégées. Il en contamine moins de ~3~. Les gens changent aussi leurs habitudes. **Le nombre de malades n'est plus multiplié par ~3~ à chaque génération : le modèle n'est bon qu'au début.**

3.
   a. $10\times0.8=8$. **Cela veut dire que ~10~ malades en contaminent ~8~ en moyenne.** Certains n'en contaminent aucun, d'autres un ou plusieurs.
   b. On passe d'un terme au suivant en multipliant toujours par ~0.8~ : la suite ~d~ est géométrique, de raison ~0.8~. Son premier terme est $d(0)=1\,000$. **Donc $d(n)=1\,000\times0.8^n$.** Ses termes sont strictement positifs et sa raison est plus petite que ~1~ : **la suite ~d~ est décroissante, l'épidémie recule**.

      Si chaque malade contaminait exactement ~1~ personne, la raison serait ~1~. **La suite serait constante : il y aurait toujours $1\,000$ nouveaux malades.** Le nombre ~1~ est la frontière entre une épidémie qui grandit et une épidémie qui recule.

   c. À la calculatrice, $d(20)\approx11.5$ et $d(21)\approx9.2$. Donc $d(20)>10$ et $d(21)<10$. La suite ~d~ est décroissante. **C'est la génération ~21~. Comme $21\times5=105$, c'est au bout de ~105~ jours.**

4.
   a. ~50~ % s'écrit ~0.5~ et ~70~ % s'écrit ~0.7~ :

      $$\begin{align*} 3\times(1-0.5) &= 1.5 \\ 3\times(1-0.7) &= 0.9 \end{align*}$$

      **Avec ~50~ % de personnes protégées, un malade en contamine ~1.5~ en moyenne : l'épidémie continue de grandir. Avec ~70~ %, il en contamine ~0.9~ : elle recule.**

   b. L'épidémie recule quand ce nombre est plus petit que ~1~ :

      $$\begin{align*} 3(1-x) &< 1 \\ 3-3x &< 1 \\ 2 &< 3x \\ \dfrac{2}{3} &< x \end{align*}$$

      Or $\dfrac{2}{3}\approx0.667$. **L'épidémie recule dès que plus des deux tiers de la population sont protégés.** Deux tiers, c'est un peu moins de ~67~ %.

   c. On remplace ~3~ par ~15~ :

      $$\begin{align*} 15(1-x) &< 1 \\ 15-15x &< 1 \\ 14 &< 15x \\ \dfrac{14}{15} &< x \end{align*}$$

      Or $\dfrac{14}{15}\approx0.933$. **Pour la rougeole, il faut plus de ~93.3~ % de personnes protégées.**

      Plus la maladie est contagieuse, plus il faut de personnes protégées. Celles qui sont protégées protègent aussi celles qui ne peuvent pas l'être : c'est l'immunité collective.
