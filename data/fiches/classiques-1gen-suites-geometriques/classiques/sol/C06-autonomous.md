L'idée : tout dépend du nombre moyen de personnes qu'un malade contamine. S'il est plus grand que ~1~, l'épidémie grandit. S'il est plus petit que ~1~, elle recule.

1.
   a. On passe d'un terme au suivant en multipliant toujours par ~3~. **La suite ~c~ est géométrique, de raison ~3~.** Son premier terme est ~c(0)=10~. **Donc $c(n)=10\times3^n$.**

      ```courbe
      x: 0 ; 5
      y: 0 ; 900
      grille: 1 ; 100
      axes: x = génération ; y = nouveaux malades
      c(n) = 10*3^n pour n de 0 à 4   bleu
      taille: moyenne
      description: Cinq points non reliés, qui montent de plus en plus vite : (0 ; 10), (1 ; 30), (2 ; 90), (3 ; 270) et (4 ; 810).
      ```

   b. $30\div5=6$ : c'est la génération ~6~. Or $c(6)=10\times3^6=7\,290$. **Au bout de ~30~ jours, il y a $7\,290$ nouveaux malades.**
   c. La suite ~c~ est croissante, car ses termes sont strictement positifs et sa raison ~3~ est plus grande que ~1~. À la calculatrice, $c(10)=590\,490$ et $c(11)=1\,771\,470$. Donc $c(10)<1\,000\,000$ et $c(11)>1\,000\,000$. **C'est la génération ~11~. Comme $11\times5=55$, c'est au bout de ~55~ jours.**

2. $c(15)=10\times3^{15}=143\,489\,070$. **Cela ferait plus de ~143~ millions de nouveaux malades, environ le double de la population de la France.** C'est impossible dans ce pays.

   Au début, toutes les personnes rencontrées peuvent tomber malades. Ensuite, un malade rencontre de plus en plus de personnes déjà touchées, donc protégées. Il en contamine moins de ~3~. Les gens changent aussi leurs habitudes. **Le nombre de malades n'est plus multiplié par ~3~ à chaque génération : le modèle n'est bon qu'au début.**

3. On passe d'un terme au suivant en multipliant toujours par ~0.8~ : la suite ~d~ est géométrique, de raison ~0.8~. Son premier terme est $d(0)=1\,000$. Donc $d(n)=1\,000\times0.8^n$. Ses termes sont strictement positifs et sa raison est plus petite que ~1~ : elle est décroissante, l'épidémie recule.

   À la calculatrice, $d(20)\approx11.5$ et $d(21)\approx9.2$. Donc $d(20)>10$ et $d(21)<10$. C'est la génération ~21~, et $21\times5=105$. **Il y a moins de ~10~ nouveaux malades pour la première fois au bout de ~105~ jours.**

4.
   a. On résout :

      $$\begin{align*} 3(1-x) &< 1 \\ 3-3x &< 1 \\ 2 &< 3x \\ \dfrac{2}{3} &< x \end{align*}$$

      Or $\dfrac{2}{3}\approx0.667$. **L'épidémie recule dès que plus des deux tiers de la population sont protégés.** Deux tiers, c'est un peu moins de ~67~ %.

   b. On remplace ~3~ par ~15~ :

      $$\begin{align*} 15(1-x) &< 1 \\ 15-15x &< 1 \\ 14 &< 15x \\ \dfrac{14}{15} &< x \end{align*}$$

      Or $\dfrac{14}{15}\approx0.933$. **Pour la rougeole, il faut plus de ~93.3~ % de personnes protégées.**

      Plus la maladie est contagieuse, plus il faut de personnes protégées. Celles qui sont protégées protègent aussi celles qui ne peuvent pas l'être : c'est l'immunité collective.
