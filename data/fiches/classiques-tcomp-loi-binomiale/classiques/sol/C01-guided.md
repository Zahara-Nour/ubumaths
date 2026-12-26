On compare ce que l'on observe à ce qu'un modèle prévoit. Si le modèle rend l'observation presque impossible, on le rejette. Il reste alors à en chercher un meilleur.

1.
   a. Chaque naissance donne un garçon ou une fille avec la même probabilité. Si l'on échange les mots « garçon » et « fille », le modèle ne change pas : les deux évènements ont donc **la même probabilité ~r~**. Il reste le cas d'égalité, de probabilité positive ou nulle. Le total vaut ~1~, donc $2r\leqslant1$, c'est-à-dire **$r\leqslant\dfrac{1}{2}$**.
   b. On répète ~82~ fois la même épreuve, « observer une année », de façon indépendante. Elle a deux issues : l'année est masculine (succès, de probabilité ~r~) ou non. ~S~ compte les succès, donc **~S~ suit la loi $\mathcal{B}(82\,;r)$**. L'évènement $\{S=82\}$ demande ~82~ succès :

      $$P(S=82)=r^{82}\leqslant\left(\dfrac{1}{2}\right)^{82}$$

      À la calculatrice, **$\left(\dfrac{1}{2}\right)^{82}\approx2.07\times10^{-25}$**. Avec ce modèle, ce que l'on a observé est presque impossible.
   c. Chaque seconde est un succès avec la probabilité $\left(\dfrac{1}{2}\right)^{82}$, et on répète $10^{18}$ fois cette épreuve, de façon indépendante. Le nombre moyen de succès est l'espérance d'une loi binomiale, $np$ :

      $$10^{18}\times\left(\dfrac{1}{2}\right)^{82}\approx2.07\times10^{-7}$$

      **En moyenne, on n'obtient même pas une réussite : seulement ~0.0000002~ environ.** Lancer la pièce depuis le début de l'Univers ne suffirait pas.

2.
   a. On a ~n=82~ et la probabilité d'un succès est $\dfrac{1}{2}$ :

      $$E(S)=82\times\dfrac{1}{2}=41$$

      $$\sigma(S)=\sqrt{82\times\dfrac{1}{2}\times\dfrac{1}{2}}\approx4.53$$

      L'écart est ~82-41=41~, et $\dfrac{41}{\sigma(S)}\approx9.1$. **La valeur observée est à environ ~9.1~ écarts types de l'espérance.**
   b. La calculatrice donne :

      | $k$ | $P(S\leqslant k)$ |
      | --- | --- |
      | $31$ | $0.0176$ |
      | $32$ | $0.0299$ |
      | $49$ | $0.9701$ |
      | $50$ | $0.9824$ |

      **Donc ~a=32~ et ~b=50~** : avec ce modèle, il y a entre ~32~ et ~50~ années masculines avec une probabilité d'environ ~0.965~. Or ~82~ est très loin de cet intervalle. **On rejette le modèle « pile ou face ».**

      ```barres
      titre: Loi de S dans le modèle « pile ou face »
      axes: nombre d'années masculines ; probabilité (en %)
      29 = 0.3 %
      30 = 0.5 %
      31 = 0.8 %
      32 = 1.2 %
      33 = 1.9 %
      34 = 2.7 %
      35 = 3.7 %
      36 = 4.8 %
      37 = 6.0 %
      38 = 7.1 %
      39 = 8.0 %
      40 = 8.6 %
      41 = 8.8 %
      42 = 8.6 %
      43 = 8.0 %
      44 = 7.1 %
      45 = 6.0 %
      46 = 4.8 %
      47 = 3.7 %
      48 = 2.7 %
      49 = 1.9 %
      50 = 1.2 %
      51 = 0.8 %
      52 = 0.5 %
      53 = 0.3 %
      description: Les barres forment une cloche symétrique autour de 41. Elles sont déjà très petites avant 32 et après 50. Les valeurs de 0 à 28 et de 54 à 82, de probabilité presque nulle, ne sont pas dessinées.
      ```

   c. Il y a $5\,218+4\,683=9\,901$ naissances. On répète $9\,901$ fois la même épreuve, de façon indépendante, et ~G~ compte les garçons : **~G~ suit la loi $\mathcal{B}\left(9\,901\,;\dfrac{1}{2}\right)$**. Donc :

      $$E(G)=9\,901\times\dfrac{1}{2}=4\,950.5$$

      $$\sigma(G)=\sqrt{9\,901\times\dfrac{1}{2}\times\dfrac{1}{2}}\approx49.75$$

      Un logiciel donne :

      | $k$ | $P(G\leqslant k)$ |
      | --- | --- |
      | $4\,852$ | $0.0244$ |
      | $4\,853$ | $0.0256$ |
      | $5\,047$ | $0.9744$ |
      | $5\,048$ | $0.9756$ |

      L'intervalle est $[4\,853\,;5\,048]$, et $5\,218$ est dehors, à environ ~5.4~ écarts types de l'espérance. **Une seule année suffit pour rejeter le modèle**, car le nombre de naissances est grand.

3.
   a. On répète $14\,000$ fois la même épreuve, « lancer le dé », de façon indépendante. Le succès est « garçon », de probabilité $\dfrac{18}{35}\approx0.514$. ~X~ compte les succès : **~X~ suit la loi $\mathcal{B}\left(14\,000\,;\dfrac{18}{35}\right)$**.

      $$E(X)=14\,000\times\dfrac{18}{35}=7\,200$$

      $$\sigma(X)=\sqrt{14\,000\times\dfrac{18}{35}\times\dfrac{17}{35}}\approx59.14$$

      On attend en moyenne $7\,200$ garçons et $6\,800$ filles par an.
   b. L'année est masculine s'il naît au moins $7\,001$ garçons, donc :

      $$r=1-P(X\leqslant7\,000)\approx0.99963$$

      Les années sont indépendantes. La probabilité que les ~82~ soient masculines est :

      $$r^{82}\approx0.99963^{82}\approx0.97$$

      **Ce qui était presque impossible devient presque certain.** Il suffit d'un hasard légèrement déséquilibré : ~18~ faces contre ~17~.
   c. **Non.** Le calcul dit seulement que la probabilité $\dfrac{1}{2}$ ne convient pas. Il ne dit pas par quoi la remplacer. Le dé à ~35~ faces explique aussi les observations, avec le hasard seul.

4.
   a. ~Y~ suit la loi $\mathcal{B}(20\,;0.512)$. Il naît plus de garçons si $Y\geqslant11$, autant si ~Y=10~, plus de filles si $Y\leqslant9$. La calculatrice donne :

      | Évènement | Probabilité |
      | --- | --- |
      | $\{Y\geqslant11\}$ | $0.455$ |
      | $\{Y=10\}$ | $0.175$ |
      | $\{Y\leqslant9\}$ | $0.370$ |

      **Les garçons sont majoritaires moins d'une semaine sur deux**, alors que chaque naissance donne plus souvent un garçon. Les semaines d'égalité et les semaines à majorité de filles sont fréquentes.
   b. Il naît plus de garçons que de filles quand le nombre ~k~ de garçons dépasse la moitié de ~n~. La boucle commence donc à `n // 2 + 1`, et la fonction renvoie la somme `s` :

      ```python
      from math import comb

      def majorite(n, p):
          s = 0
          for k in range(n // 2 + 1, n + 1):
              c = comb(n, k)
              s = s + c * p**k * (1 - p)**(n - k)
          return s

      print(majorite(20, 0.512))
      print(majorite(200, 0.512))
      ```

      **Le programme donne environ ~0.455~ pour ~20~ naissances et ~0.606~ pour ~200~.**
   c. On obtient :

      | $n$ | Plus de garçons que de filles |
      | --- | --- |
      | $20$ | $0.455$ |
      | $200$ | $0.606$ |
      | $2\,000$ | $0.853$ |
      | $14\,000$ | $0.998$ |

      La proportion ~0.512~ ne dépasse ~0.5~ que de ~1.2~ point de pourcentage. **Un si petit déséquilibre ne se voit que sur de grands effectifs.** À l'échelle d'une grande ville, il se voit presque chaque année. À l'échelle d'une maternité, le hasard le cache.

5. Pour une proportion de garçons ~0.512~, la proportion de filles est ~0.488~ :

   $$\dfrac{0.512}{0.488}\approx1.049$$

   À Londres :

   $$\dfrac{484\,382}{453\,841}\approx1.067$$

   **Il naît aujourd'hui environ ~105~ garçons pour ~100~ filles. À Londres, on en comptait environ ~107~ pour ~100~.**
