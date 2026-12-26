En 1710, John Arbuthnot, médecin de la reine Anne d'Angleterre, étudie les registres de baptêmes de Londres de 1629 à 1710. Pendant ces ~82~ années, on compte chaque année plus de garçons que de filles. Est-ce l'effet du hasard ? On assimile les baptêmes aux naissances.

1. Le modèle « pile ou face ». On suppose que chaque naissance donne un garçon avec la probabilité $\dfrac{1}{2}$, indépendamment des autres. Une année est dite **masculine** s'il naît strictement plus de garçons que de filles. On note ~r~ la probabilité qu'une année soit masculine.
   a. Expliquer pourquoi « plus de garçons que de filles » et « plus de filles que de garçons » ont la même probabilité. En déduire que $r\leqslant\dfrac{1}{2}$.
   b. On suppose que ~r~ est la même chaque année et que les années sont indépendantes. Soit ~S~ le nombre d'années masculines parmi les ~82~. Justifier que ~S~ suit une loi binomiale, puis montrer que $P(S=82)\leqslant\left(\dfrac{1}{2}\right)^{82}$. Donner une valeur approchée de ce nombre.
   c. On lance une pièce équilibrée ~82~ fois par seconde, pendant $10^{18}$ secondes. C'est plus que l'âge de l'Univers, environ $4\times10^{17}$ secondes. Combien de ces secondes, en moyenne, donnent ~82~ fois pile ? Commenter.
2. La règle de décision. On prend $r=\dfrac{1}{2}$, la valeur la plus favorable au modèle : ~S~ suit la loi $\mathcal{B}\left(82\,;\dfrac{1}{2}\right)$. Soit ~a~ le plus petit entier tel que $P(S\leqslant a)>0.025$ et ~b~ le plus petit entier tel que $P(S\leqslant b)\geqslant0.975$. Alors $P(a\leqslant S\leqslant b)\geqslant0.95$. Si la valeur observée est hors de $[a\,;b]$, on rejette le modèle, avec un risque d'au plus ~5~ % environ de se tromper quand il est vrai. Si elle est dedans, on ne le rejette pas, ce qui ne prouve pas qu'il est vrai.
   a. Calculer $E(S)$ et $\sigma(S)$. À combien d'écarts types de $E(S)$ la valeur observée, ~82~, se trouve-t-elle ?
   b. À la calculatrice, déterminer ~a~ et ~b~. Que décide-t-on ?
   c. Une seule année suffit-elle ? En 1629, on compte $5\,218$ garçons et $4\,683$ filles. Soit ~G~ le nombre de garçons parmi les naissances de cette année, dans le modèle « pile ou face ». Donner la loi de ~G~, calculer $E(G)$ et $\sigma(G)$, puis appliquer la même règle à ~G~ à l'aide d'un logiciel.
3. Par quoi remplacer ce modèle ? Arbuthnot conclut que la Providence veille à l'équilibre des sexes. Au XVIIIe siècle, on lui oppose une image, rapportée par Abraham de Moivre : chaque naissance est le lancer d'un dé équilibré à ~35~ faces, ~18~ blanches (garçon) et ~17~ noires (fille). On suppose qu'il y a $14\,000$ naissances indépendantes par an, et on note ~X~ le nombre de garçons en un an.
   a. Donner la loi de ~X~. Calculer $E(X)$ et $\sigma(X)$.
   b. Un logiciel donne $P(X\leqslant7\,000)\approx0.00037$. Calculer, avec ce modèle, la probabilité ~r~ qu'une année soit masculine, puis celle que les ~82~ années le soient toutes. Commenter.
   c. Le rejet du modèle « pile ou face » prouve-t-il la conclusion d'Arbuthnot ?
4. Dans une maternité. Aujourd'hui, la proportion de garçons à la naissance est proche de ~0.512~. Soit ~Y~ le nombre de garçons parmi ~n~ naissances indépendantes, où ~n~ est **pair** : ~Y~ suit la loi $\mathcal{B}(n\,;0.512)$.
   a. Une maternité compte ~20~ naissances en une semaine. À la calculatrice, déterminer la probabilité qu'il y naisse plus de garçons que de filles, autant de garçons que de filles, puis plus de filles que de garçons. Commenter.
   b. Compléter la fonction suivante : elle renvoie la probabilité qu'il naisse plus de garçons que de filles, chaque naissance donnant un garçon avec la probabilité `p`. L'instruction `comb(n, k)` donne le coefficient binomial $\binom{n}{k}$, et `n // 2` donne la moitié de l'entier pair `n`. L'exécuter pour ~n=20~, puis pour ~n=200~.

      ```python
      from math import comb

      def majorite(n, p):
          s = 0
          for k in range(........., n + 1):
              c = comb(n, k)
              s = s + c * p**k * (1 - p)**(n - k)
          return .........
      ```

   c. Pour de très grandes valeurs de ~n~, ce programme ne marche plus : ses nombres deviennent trop grands. Un logiciel donne environ ~0.853~ pour $n=2\,000$ et ~0.998~ pour $n=14\,000$. Rassembler les quatre résultats dans un tableau. Pourquoi ne remarque-t-on rien dans une maternité ?
5. Combien de garçons naissent pour ~100~ filles quand la proportion de garçons est ~0.512~ ? Même question à Londres, où l'on compte en tout $484\,382$ garçons et $453\,841$ filles de 1629 à 1710.
