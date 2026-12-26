On compare ce que l'on observe à ce qu'un modèle prévoit. Si le modèle rend l'observation presque impossible, on le rejette. Il reste alors à en chercher un meilleur.

1. Dans ce modèle, les garçons et les filles jouent le même rôle. Donc « plus de garçons que de filles » et « plus de filles que de garçons » ont la même probabilité ~r~. Il reste le cas d'égalité, de probabilité positive ou nulle. Le total vaut ~1~, donc $2r\leqslant1$ : **$r\leqslant\dfrac{1}{2}$**.

   Les ~82~ années sont indépendantes, donc la probabilité qu'elles soient toutes masculines est :

   $$r^{82}\leqslant\left(\dfrac{1}{2}\right)^{82}\approx2.07\times10^{-25}$$

   **Cette probabilité est inférieure à $10^{-24}$.** Avec ce modèle, ce que l'on a observé est presque impossible.

2.
   a. On répète ~82~ fois la même épreuve, « observer une année », de façon indépendante. Elle a deux issues : l'année est masculine (succès, de probabilité $\dfrac{1}{2}$) ou non. ~S~ compte les succès : ~S~ suit la loi $\mathcal{B}\left(82\,;\dfrac{1}{2}\right)$. La calculatrice donne :

      | $k$ | $P(S\leqslant k)$ |
      | --- | --- |
      | $31$ | $0.0176$ |
      | $32$ | $0.0299$ |
      | $49$ | $0.9701$ |
      | $50$ | $0.9824$ |

      Donc ~a=32~ et ~b=50~. La valeur observée, ~82~, est hors de $[32\,;50]$ : **on rejette le modèle**.

      On peut aussi compter l'écart en écarts types. On a $E(S)=41$ et $\sigma(S)=\sqrt{82\times\dfrac{1}{4}}\approx4.53$. L'écart ~82-41=41~ vaut environ ~9.1~ écarts types : c'est énorme.
   b. Il y a $5\,218+4\,683=9\,901$ naissances. ~G~ compte les garçons parmi $9\,901$ naissances identiques et indépendantes : ~G~ suit la loi $\mathcal{B}\left(9\,901\,;\dfrac{1}{2}\right)$. Un logiciel donne :

      | $k$ | $P(G\leqslant k)$ |
      | --- | --- |
      | $4\,852$ | $0.0244$ |
      | $4\,853$ | $0.0256$ |
      | $5\,047$ | $0.9744$ |
      | $5\,048$ | $0.9756$ |

      L'intervalle est $[4\,853\,;5\,048]$, et $5\,218$ est dehors. **Une seule année suffit pour rejeter le modèle**, car le nombre de naissances est grand. L'écart à l'espérance, $5\,218-4\,950.5=267.5$, vaut environ ~5.4~ écarts types.
   c. **Les calculs disent seulement que la probabilité $\dfrac{1}{2}$ ne convient pas.** Ils ne disent pas par quoi la remplacer, et ne prouvent donc pas la conclusion d'Arbuthnot.

3. On répète $14\,000$ fois la même épreuve, « lancer le dé », de façon indépendante. Le succès est « garçon », de probabilité $\dfrac{18}{35}\approx0.514$. ~X~ compte les succès : **~X~ suit la loi $\mathcal{B}\left(14\,000\,;\dfrac{18}{35}\right)$**.

   Une année est masculine s'il naît au moins $7\,001$ garçons. Avec ce modèle :

   $$r=1-P(X\leqslant7\,000)\approx0.99963$$

   Les années sont indépendantes. La probabilité que les ~82~ soient masculines est :

   $$r^{82}\approx0.99963^{82}\approx0.97$$

   **Ce qui était presque impossible devient presque certain.** Le hasard suffit pour expliquer les observations, s'il est légèrement déséquilibré : ~18~ faces contre ~17~.

4. ~Y~ compte les garçons parmi ~n~ naissances identiques et indépendantes : ~Y~ suit la loi $\mathcal{B}(n\,;0.512)$. Il naît plus de garçons que de filles si $Y\geqslant11$ pour ~n=20~, et si $Y\geqslant101$ pour ~n=200~. La calculatrice donne les deux premières lignes :

   | $n$ | Plus de garçons que de filles |
   | --- | --- |
   | $20$ | $0.455$ |
   | $200$ | $0.606$ |
   | $2\,000$ | $0.853$ |
   | $14\,000$ | $0.998$ |

   **Avec ~20~ naissances, les garçons sont majoritaires moins d'une semaine sur deux.** Les autres semaines, il y a égalité (probabilité ~0.175~) ou plus de filles (probabilité ~0.370~). La proportion ~0.512~ ne dépasse ~0.5~ que de ~1.2~ point de pourcentage : un si petit déséquilibre ne se voit que sur de grands effectifs.
