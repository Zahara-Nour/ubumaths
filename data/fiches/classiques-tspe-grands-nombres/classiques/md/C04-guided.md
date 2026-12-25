Avant une élection, on veut estimer la proportion ~p~ d'électeurs favorables à une candidate, dans une très grande population. On interroge ~n~ personnes au hasard. La population est si grande qu'on assimile ce sondage à ~n~ épreuves indépendantes.

On note $X_i$ la variable aléatoire qui vaut ~1~ si la personne numéro ~i~ est favorable à la candidate, et ~0~ sinon. La fréquence observée est $F_n=\dfrac{X_1+X_2+\ldots+X_n}{n}$. Combien de personnes faut-il interroger pour que $F_n$ soit proche de ~p~ ?

1. La fréquence observée.
   a. Montrer que $E(F_n)=p$ et que $V(F_n)=\dfrac{p(1-p)}{n}$.
   b. On ne connaît pas ~p~. Montrer que $\dfrac{1}{4}-p(1-p)=\left(p-\dfrac{1}{2}\right)^2$. En déduire que $V(F_n)\leqslant\dfrac{1}{4n}$.
2. Une précision de ~3~ points. On veut que $P(|F_n-p|\geqslant 0.03)\leqslant 0.05$.
   a. À l'aide de l'inégalité de Bienaymé-Tchebychev, montrer que $P(|F_n-p|\geqslant 0.03)\leqslant\dfrac{1}{0.0036n}$.
   b. En déduire un nombre de personnes à interroger qui suffit.
3. Le prix de la précision. Soit $\delta$ et $\alpha$ deux réels strictement positifs. On veut que $P(|F_n-p|\geqslant\delta)\leqslant\alpha$ : on dit que la précision est $\delta$ et le risque $\alpha$.
   a. Montrer qu'il suffit que $n\geqslant\dfrac{1}{4\alpha\delta^2}$.
   b. Par combien ce nombre est-il multiplié si l'on veut une précision deux fois meilleure ? Et un risque deux fois plus petit ? Calculer le nombre de personnes pour $\delta=0.015$ et $\alpha=0.05$.
   c. Faut-il interroger plus de monde pour un pays entier que pour une grande ville ?
4. Les instituts sont-ils imprudents ? Ils interrogent souvent environ $1\,000$ personnes. On prend ~p=0.5~ : on admet que c'est le cas le plus défavorable. On note ~S~ le nombre de personnes favorables parmi les ~n~ personnes interrogées.
   a. Donner la loi de ~S~. Pour $n=1\,000$, montrer que $P(|F_n-0.5|\geqslant 0.03)=P(S\leqslant 470)+P(S\geqslant 530)$.
   b. Montrer que la condition $\left|\dfrac{k}{n}-0.5\right|\geqslant 0.03$ équivaut à $100\times|2k-n|\geqslant 6n$. Compléter alors la fonction `risque(n)`, qui renvoie $P(|F_n-0.5|\geqslant 0.03)$. L'instruction `comb(n, k)` donne le coefficient binomial $\binom{n}{k}$, et n'utiliser que des nombres entiers évite les erreurs d'arrondi.

      ```python
      from math import comb

      def risque(n):
          s = 0
          for k in range(n + 1):
              if .........:
                  s = s + .........
          return s / 2**n
      ```

   c. Utiliser cette fonction pour $1\,000$, puis $1\,100$ personnes. Comparer avec les résultats de la question 2) et conclure.
5. La taille ne fait pas tout. En 1936, aux États-Unis, le magazine *Literary Digest* reçoit plus de deux millions de réponses à son sondage et annonce la défaite de Roosevelt, qui est élu avec environ ~61~ % des voix. Les personnes interrogées figuraient surtout sur des listes de propriétaires de voitures et d'abonnés au téléphone, plus aisés que la moyenne, et seuls des volontaires ont répondu. On suppose que, parmi les personnes susceptibles de répondre, la proportion favorable à Roosevelt est ~0.43~, et que l'on reçoit $n=2\,000\,000$ réponses indépendantes.
   a. De quel nombre la fréquence observée $F_n$ se rapproche-t-elle quand ~n~ augmente ?
   b. Majorer $P(|F_n-0.43|\geqslant 0.01)$ et conclure.
