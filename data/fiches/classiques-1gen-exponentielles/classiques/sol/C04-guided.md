L'idée : un phénomène est exponentiel quand son taux d'évolution est constant sur des durées égales. On calcule donc les taux pour savoir si l'oubli l'est vraiment.

1.
   a. Au bout d'une heure, il reste ~44.2~ %. Or ~100-44.2=55.8~. **On a perdu ~55.8~ points en une heure : c'est plus de la moitié.**
   b. ~25.4-21.1=4.3~. **Entre le jour ~6~ et le jour ~31~, on ne perd que ~4.3~ points.**
   c. **On oublie très vite au début, puis de plus en plus lentement.**

2.
   a. $f(1)=100\times a^1=100a$. On veut ~100a=33.7~. **Donc ~a=0.337~.**
   b. On remplace ~x~ par ~2~, puis par ~6~ :

      $$\begin{align*} f(2) &= 100\times0.337^2\approx11.4 \\ f(6) &= 100\times0.337^6\approx0.1 \end{align*}$$

      **Le modèle prévoit environ ~11.4~ % au jour ~2~ et ~0.1~ % au jour ~6~.**

   c. Ebbinghaus a mesuré ~27.8~ % au jour ~2~ et ~25.4~ % au jour ~6~. **Le modèle ne convient pas** : il prévoit que presque tout est oublié au bout de six jours, alors que la mesure est encore d'environ ~25~ %.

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

3.
   a. On calcule le coefficient multiplicateur :

      $$\dfrac{27.8}{33.7}\approx0.825$$

      Or ~0.825-1=-0.175~. **Entre le jour ~1~ et le jour ~2~, on oublie environ ~17.5~ % de ce qu'il restait.**

   b. Du jour ~2~ au jour ~6~, il y a ~4~ jours. Le coefficient multiplicateur moyen par jour est donc le nombre positif dont la puissance ~4~ vaut $\dfrac{25.4}{27.8}$. Du jour ~6~ au jour ~31~, il y a ~25~ jours.

      $$\begin{align*} \left(\dfrac{25.4}{27.8}\right)^{1/4} &\approx 0.978 \\ \left(\dfrac{21.1}{25.4}\right)^{1/25} &\approx 0.993 \end{align*}$$

      Or ~0.978-1=-0.022~ et ~0.993-1=-0.007~. **On oublie en moyenne environ ~2.2~ % par jour entre les jours ~2~ et ~6~, puis environ ~0.7~ % par jour entre les jours ~6~ et ~31~.**

   c. Si l'oubli était exponentiel, le taux par jour serait toujours le même. Or il passe de ~17.5~ % à ~2.2~ %, puis à ~0.7~ %. **L'oubli ralentit : dans cette expérience, il n'est pas exponentiel.**

4.
   a. On remplace ~x~ par ~7~ dans la première ligne : $100\times0.7^7\approx8.2$. **Sans révision, il ne reste à Inès qu'environ ~8.2~ % au bout de ~7~ jours.**
   b. On calcule :

      $$\begin{align*} 100\times0.7^{0.6} &\approx 80.7 \\ 100\times0.7^{0.7} &\approx 77.9 \end{align*}$$

      Comme ~0<0.7<1~, la quantité qui reste est décroissante. Au bout de ~0.6~ jour, Inès est encore au-dessus de ~80~ % ; au bout de ~0.7~ jour, elle est au-dessous. **Elle fait donc sa première révision au bout de ~0.6~ jour environ.**

      On fait de même après chaque révision. Les nombres ~0.85~, ~0.925~ et ~0.9625~ sont eux aussi entre ~0~ et ~1~ : la quantité est chaque fois décroissante.

      $$\begin{align*} 100\times0.85^{1.3} &\approx 81.0 \\ 100\times0.85^{1.4} &\approx 79.7 \end{align*}$$

      $$\begin{align*} 100\times0.925^{2.8} &\approx 80.4 \\ 100\times0.925^{2.9} &\approx 79.8 \end{align*}$$

      $$\begin{align*} 100\times0.9625^{5.8} &\approx 80.1 \\ 100\times0.9625^{5.9} &\approx 79.8 \end{align*}$$

      **Inès peut attendre environ ~1.3~ jour après la première révision, ~2.8~ jours après la deuxième et ~5.8~ jours après la troisième.**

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

      Sur la figure, on voit les quatre attentes l'une après l'autre. À chaque révision, on remonte à ~100~ %.

   c. Les durées sont ~0.6~, ~1.3~, ~2.8~ et ~5.8~ jours. **Elles doublent à peu près à chaque fois.** C'est normal : Inès oublie environ deux fois moins vite après chaque révision. **Le conseil : réviser plusieurs fois, en espaçant de plus en plus les révisions.**

5.
   a. On utilise la dernière ligne du tableau : $100\times0.9625^7\approx76.5$. **Sept jours après sa troisième révision, il reste à Inès environ ~76.5~ %.** Sans révision, il ne restait qu'environ ~8.2~ % sept jours après la leçon. Dans ce modèle, réviser change tout.
   b. Voici des limites possibles (deux suffisent) :

      - le modèle est inventé : rien ne dit que le taux d'oubli est exactement divisé par ~2~ ;
      - entre deux révisions, il suppose un taux constant, alors que l'oubli réel ralentit tout seul (question 3) ;
      - chacun oublie à son rythme, et une leçon n'est pas une liste de syllabes sans signification.
