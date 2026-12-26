L'idée : un phénomène est exponentiel quand son taux d'évolution est constant sur des durées égales. On calcule donc les taux pour savoir si l'oubli l'est vraiment.

1. $f(1)=100\times a^1=100a$. On veut ~100a=33.7~, donc ~a=0.337~. Alors :

   $$\begin{align*} f(2) &= 100\times0.337^2\approx11.4 \\ f(6) &= 100\times0.337^6\approx0.1 \end{align*}$$

   Ebbinghaus a mesuré ~27.8~ % au jour ~2~ et ~25.4~ % au jour ~6~. **Le modèle ne convient pas** : il prévoit que presque tout est oublié au bout de six jours, alors que la mesure est encore d'environ ~25~ %.

   La courbe orange représente ~f~, les points bleus sont les mesures.

   ```courbe
   x: 0 ; 7
   y: 0 ; 110
   grille: 1 ; 10
   axes: x = temps écoulé (jours) ; y = travail économisé (%)
   f(x) = 100*0.337^x sur [0 ; 7]   orange
   données: (1 ; 33.7) ; (2 ; 27.8) ; (6 ; 25.4)
   taille: moyenne
   description: La courbe de f part de 100, passe par 33.7 au jour 1, puis s'écrase presque sur l'axe au jour 6. Les mesures, reliées par des segments, restent entre 34 et 25 du jour 1 au jour 6, loin au-dessus de la courbe.
   ```

2. On calcule chaque fois le coefficient multiplicateur moyen par jour. Il y a ~1~ jour, puis ~4~ jours, puis ~25~ jours :

   $$\begin{align*} \dfrac{27.8}{33.7} &\approx 0.825 \\ \left(\dfrac{25.4}{27.8}\right)^{1/4} &\approx 0.978 \\ \left(\dfrac{21.1}{25.4}\right)^{1/25} &\approx 0.993 \end{align*}$$

   On enlève ~1~ : ~0.825-1=-0.175~, ~0.978-1=-0.022~ et ~0.993-1=-0.007~. **Chaque jour, on oublie environ ~17.5~ % de ce qu'il restait, puis ~2.2~ % en moyenne, puis ~0.7~ % en moyenne.**

   Si l'oubli était exponentiel, le taux par jour serait toujours le même. **Or il diminue : l'oubli ralentit, il n'est pas exponentiel dans cette expérience.**

3.
   a. Comme ~0<0.7<1~, la quantité qui reste est décroissante. On cherche deux durées qui encadrent le passage à ~80~ % :

      $$\begin{align*} 100\times0.7^{0.6} &\approx 80.7 \\ 100\times0.7^{0.7} &\approx 77.9 \end{align*}$$

      **Inès fait sa première révision au bout de ~0.6~ jour environ.**

   b. Le taux d'oubli est divisé par ~2~ à chaque révision : ~15~ %, puis ~7.5~ %, puis ~3.75~ %. Les coefficients multiplicateurs par jour sont donc ~0.85~, ~0.925~ et ~0.9625~. Ils sont entre ~0~ et ~1~ : la quantité est chaque fois décroissante.

      $$\begin{align*} 100\times0.85^{1.3} &\approx 81.0 \\ 100\times0.85^{1.4} &\approx 79.7 \end{align*}$$

      $$\begin{align*} 100\times0.925^{2.8} &\approx 80.4 \\ 100\times0.925^{2.9} &\approx 79.8 \end{align*}$$

      $$\begin{align*} 100\times0.9625^{5.8} &\approx 80.1 \\ 100\times0.9625^{5.9} &\approx 79.8 \end{align*}$$

      **Elle peut attendre environ ~1.3~ jour après la première révision, ~2.8~ jours après la deuxième et ~5.8~ jours après la troisième.**

      ```courbe
      x: 0 ; 11
      y: 0 ; 110
      grille: 1 ; 10
      axes: x = temps depuis la leçon (jours) ; y = ce qu'il reste (%)
      g(x) = 100*0.7^x sur [0 ; 0.6]   bleu
      h(x) = 100*0.85^(x-0.6) sur [0.6 ; 1.9]   orange
      k(x) = 100*0.925^(x-1.9) sur [1.9 ; 4.7]   bleu
      p(x) = 100*0.9625^(x-4.7) sur [4.7 ; 10.5]   orange
      asymptotes: y=80
      taille: moyenne
      description: Une courbe en dents de scie, faite de quatre morceaux. Chaque morceau descend de 100 à environ 80, puis on remonte à 100 à chaque révision. Les morceaux sont de plus en plus longs : 0.6, 1.3, 2.8 et 5.8 jours. Une droite horizontale en pointillé marque 80.
      ```

      **Les durées ~0.6~, ~1.3~, ~2.8~ et ~5.8~ doublent à peu près à chaque fois.** C'est normal : Inès oublie environ deux fois moins vite après chaque révision. **Le conseil : réviser plusieurs fois, en espaçant de plus en plus les révisions.**

4. On remplace ~x~ par ~7~ :

   $$\begin{align*} 100\times0.9625^7 &\approx 76.5 \\ 100\times0.7^7 &\approx 8.2 \end{align*}$$

   **Sept jours après sa troisième révision, il reste à Inès environ ~76.5~ %. Sans révision, il ne lui resterait qu'environ ~8.2~ % sept jours après la leçon.**

   Voici des limites possibles (deux suffisent) :

   - le modèle est inventé : rien ne dit que le taux d'oubli est exactement divisé par ~2~ ;
   - entre deux révisions, il suppose un taux constant, alors que l'oubli réel ralentit tout seul (question 2) ;
   - chacun oublie à son rythme, et une leçon n'est pas une liste de syllabes sans signification.
