L'idée : des hausses successives ne s'additionnent pas. On multiplie les coefficients multiplicateurs.

1.
   a. Une hausse de ~1~ % multiplie le capital par ~1.01~. Il y a ~12~ hausses en un an :

      $$1\,000\times1.01^{12}\approx1\,126.83$$

      **Au bout d'un an, le placement A vaut environ $1\,126.83$ €.**

   b. En un an, le capital est multiplié par $1.01^{12}\approx1.1268$. **Le taux annuel du placement A est d'environ ~12.68~ %.**
   c. Chaque mois, le taux de ~1~ % s'applique au capital de départ **et** aux intérêts déjà gagnés. **Les intérêts des premiers mois rapportent eux-mêmes des intérêts.** Les deux placements ne sont donc pas pareils : A rapporte plus que B.

2.
   a. En ~12~ mois, le capital est multiplié ~12~ fois par ~c~, donc par $c^{12}$. Une hausse de ~12~ % le multiplie par ~1.12~. Donc $c^{12}=1.12$.

      Le nombre ~c~ est le nombre positif dont la puissance ~12~ vaut ~1.12~. **Donc $c=1.12^{1/12}$.**

   b. $1.12^{1/12}\approx1.0095$. **Le taux mensuel cherché est d'environ ~0.95~ %**, un peu moins que ~1~ %.
   c. On multiplie les exposants :

      $$\left(1.12^{1/12}\right)^{12}=1.12^1=1.12$$

      **En un an, le capital est bien multiplié par ~1.12~ : il augmente de ~12~ %.**

3.
   a. Six mois font ~0.5~ année. Un an et trois mois font ~1.25~ année.

      $$\begin{align*} f(0.5) &= 1\,000\times1.12^{0.5}\approx1\,058.30 \\ f(1.25) &= 1\,000\times1.12^{1.25}\approx1\,152.19 \end{align*}$$

      **B vaut environ $1\,058.30$ € au bout de six mois, et $1\,152.19$ € au bout d'un an et trois mois.**

   b. On utilise la propriété $a^{x+y}=a^x\times a^y$ :

      $$\begin{align*} f(x+1) &= 1\,000\times1.12^{x+1} \\ &= 1\,000\times1.12^x\times1.12 \\ &= 1.12\times f(x) \end{align*}$$

      **Le placement gagne ~12~ % sur n'importe quelle durée d'un an, quelle que soit la date de départ.** Le coefficient multiplicateur est le même sur des durées égales : c'est la marque d'une évolution exponentielle.

   c. Comme ~1.12>1~, la fonction $x\mapsto1.12^x$ est croissante. Multiplier par $1\,000$, un nombre positif, ne change pas le sens de variation. **La fonction ~f~ est croissante** : la valeur du placement augmente tout le temps.

4.
   a. On obtient :

      | $x$ | $f(x)$ | $g(x)$ |
      | --- | --- | --- |
      | $0$ | $1\,000$ | $1\,000$ |
      | $0.5$ | $1\,058.30$ | $1\,060$ |
      | $1$ | $1\,120$ | $1\,120$ |
      | $2$ | $1\,254.40$ | $1\,240$ |
      | $3$ | $1\,404.93$ | $1\,360$ |
      | $5$ | $1\,762.34$ | $1\,600$ |

   b. La fonction ~g~ est affine : sa courbe est une droite. Celle de ~f~ monte de plus en plus vite.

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

   c. Avant un an, les deux tracés sont presque confondus : c'est le tableau qui aide. Au bout de six mois, Tom annonce $1\,060$ € au lieu de $1\,058.30$ €, soit ~1.70~ € de trop. **Tom annonce un peu trop entre ~0~ et ~1~ an.**

      Au bout d'un an, les deux valeurs sont égales. **Ensuite, Tom n'annonce pas assez, et l'écart grandit.** Au bout de ~5~ ans, il manque déjà plus de ~160~ €. Tom oublie les intérêts des intérêts.

5.
   a. On essaie plusieurs nombres entiers d'années :

      $$\begin{align*} f(6) &\approx 1\,973.82 \\ f(7) &\approx 2\,210.68 \end{align*}$$

      La fonction ~f~ est croissante : avant ~6~ ans, la valeur est encore plus petite. **Le placement B dépasse $2\,000$ € pour la première fois au bout de ~7~ années entières.**

   b. Le passage a lieu pendant la septième année. On avance mois par mois à partir de ~6~ ans :

      $$\begin{align*} f\left(6+\dfrac{1}{12}\right) &\approx 1\,992.55 \\ f\left(6+\dfrac{2}{12}\right) &\approx 2\,011.46 \end{align*}$$

      Comme ~f~ est croissante, **B dépasse $2\,000$ € au bout de ~6~ ans et ~2~ mois.** Le capital a alors doublé.

6.
   a. Une hausse de ~8~ % multiplie par ~1.08~, une baisse de ~5~ % par ~0.95~, une hausse de ~12~ % par ~1.12~.

      $$1.08\times0.95\times1.12=1.14912$$

      **En trois ans, le capital est multiplié par ~1.14912~**, soit une hausse d'environ ~14.9~ %.

   b. Le coefficient multiplicateur annuel moyen est le nombre positif dont le cube vaut ~1.14912~ :

      $$1.14912^{1/3}\approx1.0474$$

      **Le taux annuel moyen est d'environ ~4.74~ %.**

   c. Avec ~5~ % chaque année, le capital serait multiplié par $1.05^3\approx1.1576$. Or il est multiplié par ~1.14912~, qui est plus petit. **Le taux annuel moyen n'est donc pas ~5~ %.** On ne fait pas la moyenne des taux : on passe par les coefficients multiplicateurs.
