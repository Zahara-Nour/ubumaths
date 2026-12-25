À la roulette, la bille s'arrête au hasard sur l'une des ~37~ cases : ~18~ rouges, ~18~ noires et une verte, le zéro. Les tirages sont indépendants. On note $p=\dfrac{18}{37}\approx 0.4865$ la probabilité que le rouge sorte.

Le rouge vient de sortir dix fois de suite.

1. Un joueur mise alors sur le noir : « Onze rouges de suite, c'est presque impossible ! » Calculer la probabilité d'obtenir dix rouges de suite, puis comparer celle d'obtenir dix rouges suivis d'un noir et celle d'obtenir onze rouges. Que répondre au joueur ?
2. Il insiste : « D'après la loi des grands nombres, le noir doit rattraper son retard. » Après les dix rouges, on fait encore ~n~ tirages. On note $T_n$ la fréquence du rouge depuis le début, dix premiers tirages compris. Exprimer $E(T_n)$ en fonction de ~n~ et déterminer sa limite quand ~n~ tend vers $+\infty$. En moyenne, l'avance du rouge sur le noir, qui est de ~10~ sorties, diminue-t-elle ?
3. On oublie les dix rouges et on fait ~n~ tirages. On note $S_n$ le nombre de rouges et $F_n$ leur fréquence. Un programme a donné les probabilités suivantes :

   | $n$ | $S_n$ s'écarte de $np$ d'au plus $10$ | $F_n$ s'écarte de $p$ d'au moins $0.01$ |
   | --- | --- | --- |
   | $100$ | $0.955$ | $0.842$ |
   | $1\,000$ | $0.473$ | $0.527$ |
   | $10\,000$ | $0.159$ | $0.045$ |

   a. Expliquer l'évolution des deux colonnes à l'aide des écarts types de $S_n$ et de $F_n$. Que dit vraiment la loi des grands nombres ?
   b. À partir de quelle valeur de ~n~ l'inégalité de Bienaymé-Tchebychev garantit-elle que $P(|F_n-p|\geqslant 0.01)\leqslant 0.05$ ? Comparer avec le tableau.
