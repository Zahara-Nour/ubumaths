L'idée : des hausses successives ne s'additionnent pas. On multiplie les coefficients multiplicateurs.

1.
   a. Une hausse de ~1~ % multiplie le capital par ~1.01~. Il y a ~12~ hausses en un an, et $1.01^{12}\approx1.1268$. **Le taux annuel de A est d'environ ~12.68~ %. Tom a tort** : les intérêts des premiers mois rapportent eux-mêmes des intérêts.
   b. On note ~c~ le coefficient multiplicateur mensuel cherché, avec ~c>0~. En ~12~ mois, le capital est multiplié par $c^{12}$. On veut une hausse de ~12~ % :

      $$\begin{align*} c^{12} &= 1.12 \\ c &= 1.12^{1/12}\approx1.0095 \end{align*}$$

      **Le taux mensuel qui donne ~12~ % par an est d'environ ~0.95~ %.**

2. Chaque mois, la dette est multipliée par ~1.02~. En un an, elle est multipliée par $1.02^{12}\approx1.2682$. **La dette augmente d'environ ~26.82~ %, et non de ~24~ %.** On paie des intérêts sur les intérêts : l'annonce fait croire que le crédit coûte moins cher.

3.
   a. Six mois font ~0.5~ année.

      $$\begin{align*} f(0.5) &= 1\,000\times1.12^{0.5}\approx1\,058.30 \\ g(0.5) &= 1\,000+120\times0.5=1\,060 \end{align*}$$

      **Au bout de six mois, c'est ~g~ qui donne le plus**, d'environ ~1.70~ € seulement.

      $$\begin{align*} f(5) &= 1\,000\times1.12^5\approx1\,762.34 \\ g(5) &= 1\,000+120\times5=1\,600 \end{align*}$$

      **Au bout de cinq ans, c'est ~f~ qui donne le plus**, d'environ ~162.34~ €.

      ```courbe
      x: 0 ; 5.5
      y: 900 ; 1900
      grille: 1 ; 100
      axes: x = durée (années) ; y = valeur (€)
      f(x) = 1000*1.12^x sur [0 ; 5]   bleu   nom=f
      g(x) = 1000+120*x sur [0 ; 5]   orange pointillé   nom=g
      taille: moyenne
      description: La courbe de f et la droite de g, en pointillé, partent de 1000 et passent toutes les deux par 1120 au bout d'un an. Presque confondues jusque-là, elles s'écartent ensuite. La courbe de f passe au-dessus.
      ```

      Les deux fonctions donnent la même valeur au bout d'un an : $1\,120$ €. Ensuite, ~f~ passe au-dessus et l'écart grandit.

   b. Comme ~1.12>1~, la fonction ~f~ est croissante. On essaie d'abord des nombres entiers d'années :

      $$\begin{align*} f(6) &\approx 1\,973.82 \\ f(7) &\approx 2\,210.68 \end{align*}$$

      Le passage a lieu entre ~6~ et ~7~ ans. On avance mois par mois. Un mois est $\dfrac{1}{12}$ d'année :

      $$\begin{align*} f\left(6+\dfrac{1}{12}\right) &\approx 1\,992.55 \\ f\left(6+\dfrac{2}{12}\right) &\approx 2\,011.46 \end{align*}$$

      **Le placement B dépasse $2\,000$ € au bout de ~6~ ans et ~2~ mois.** Le capital a alors doublé.

4. On multiplie les trois coefficients multiplicateurs :

   $$1.08\times0.95\times1.12=1.14912$$

   Le coefficient multiplicateur annuel moyen est le nombre positif dont le cube vaut ~1.14912~ :

   $$1.14912^{1/3}\approx1.0474$$

   **Le taux annuel moyen est d'environ ~4.74~ %.** La moyenne des trois taux est $\dfrac{8-5+12}{3}=5$. **Ce n'est pas le taux annuel moyen** : avec ~5~ % par an, le capital serait multiplié par $1.05^3\approx1.1576$, ce qui est trop.
