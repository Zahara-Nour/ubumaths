Au Texas, un **grand jury** de citoyens décide si une personne accusée doit être jugée. Dans le comté de Hidalgo, ~79.1~ % des habitants sont d'origine mexicaine ; or, parmi les ~870~ personnes convoquées en ~11~ ans pour les grands jurys, ~339~ étaient d'origine mexicaine. Un accusé, Rodrigo Partida, conteste la composition du grand jury. En 1977, dans l'affaire Castaneda contre Partida, la Cour suprême des États-Unis utilise la loi binomiale.

Les convocations n'étaient pas tirées au sort. On se demande si leur résultat ressemble à celui d'un tirage au sort.

1. Le modèle. On choisit ~870~ personnes au hasard parmi les habitants du comté. Soit ~X~ le nombre de personnes d'origine mexicaine parmi elles.
   a. Les habitants sont très nombreux. Expliquer pourquoi on peut admettre que ~X~ suit une loi binomiale, et donner ses paramètres.
   b. Calculer $E(X)$ et $\sigma(X)$. Interpréter $E(X)$.
   c. Quelle est la fréquence observée des personnes d'origine mexicaine parmi les personnes convoquées ? À combien d'écarts types de $E(X)$ la valeur ~339~ se trouve-t-elle ?
2. La décision. Soit ~a~ le plus petit entier tel que $P(X\leqslant a)>0.025$ et ~b~ le plus petit entier tel que $P(X\leqslant b)\geqslant0.975$. Alors $P(a\leqslant X\leqslant b)\geqslant0.95$. Si la valeur observée est hors de $[a\,;b]$, on rejette le modèle, avec un risque d'au plus ~5~ % environ de se tromper quand il est vrai. Si elle est dedans, on ne le rejette pas, ce qui ne prouve pas qu'il est vrai.
   a. À la calculatrice ou avec un logiciel, déterminer ~a~ et ~b~. Que décide-t-on ?
   b. On veut un risque d'au plus ~0.1~ % environ. On remplace ~0.025~ par ~0.0005~ et ~0.975~ par ~0.9995~. La décision change-t-elle ?
3. Une probabilité que la calculatrice affiche égale à ~0~.
   a. La calculatrice affiche $P(X\leqslant339)=0$. Cet évènement est-il impossible ? On pourra calculer $P(X=0)$ sans donner de valeur approchée.
   b. Python calcule avec des entiers exacts, aussi grands que l'on veut, et `comb(870, k)` donne le coefficient binomial $\binom{870}{k}$. Expliquer pourquoi, après la boucle `for`, on a $P(X\leqslant339)=\dfrac{N}{1000^{870}}$.

      ```python
      from math import comb

      N = 0
      for k in range(340):
          c = comb(870, k)
          N = N + c * 791**k * 209**(870 - k)

      m = 0
      while N * 10**(m + 1) <= 1000**870:
          m = m + 1
      print(m)
      ```

   c. Le programme affiche `144`. Que représente ce nombre ? En déduire un majorant de $P(X\leqslant339)$. La Cour a écrit que cette probabilité était inférieure à une chance sur $10^{140}$ : est-ce exact ?
4. La taille compte. On choisit maintenant au hasard un seul grand jury de ~12~ personnes. Soit ~Y~ le nombre de personnes d'origine mexicaine parmi elles : ~Y~ suit la loi $\mathcal{B}(12\,;0.791)$.
   a. Calculer $E(Y)$. À la calculatrice, déterminer l'intervalle donné par la règle de la question 2), appliquée à ~Y~.
   b. Que décide-t-on si le jury compte ~7~ personnes d'origine mexicaine ? et s'il en compte ~5~ ?
   c. On garde la même proportion, ~40~ %. Calculer la probabilité d'avoir au plus ~2~ personnes d'origine mexicaine sur ~5~ choisies au hasard, puis au plus ~4~ sur ~10~, puis au plus ~8~ sur ~20~. Commenter.
5. Et si ~79.1~ % n'était pas la bonne proportion ? Pour être juré, il fallait remplir des conditions : citoyenneté, âge, savoir lire et écrire. La proportion ~p~ de personnes d'origine mexicaine parmi les personnes éligibles pouvait donc être plus faible. On suppose maintenant que ~X~ suit la loi $\mathcal{B}(870\,;p)$.
   a. La Cour a aussi examiné le cas ~p=0.65~. À combien d'écarts types de l'espérance se trouve alors ~339~ ? Reprendre ensuite la règle de la question 2) avec ~p=0.5~.
   b. Avec un logiciel, appliquer la règle pour ~p=0.42~, puis pour ~p=0.43~. Quelle est, au centième, la plus grande valeur de ~p~ pour laquelle le hasard peut expliquer la valeur ~339~ ?
   c. Qu'est-ce que ces calculs permettent d'écarter ? Que ne disent-ils pas ?
