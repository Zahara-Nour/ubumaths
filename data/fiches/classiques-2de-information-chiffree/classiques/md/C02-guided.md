Un premier verre contient ~100~ mL de vin. Un second verre contient ~100~ mL d'eau. On prend une cuillère de ~10~ mL dans le premier verre, on la verse dans le second et on mélange bien. Puis on prend une cuillère de ~10~ mL de ce mélange et on la verse dans le premier verre.

À la fin, y a-t-il plus d'eau dans le premier verre, ou plus de vin dans le second ?

Dans tout l'exercice, on admet que les volumes s'ajoutent. « Vin » désigne le liquide du premier verre au départ, et « eau » celui du second.

1. Avec ces nombres.
   a. Sans calcul, écrire une réponse à la question posée.
   b. Après la première cuillère, quel est le volume total dans le second verre ? Quelle proportion de ce volume le vin représente-t-il ? Donner une fraction, puis un pourcentage au dixième.
   c. Quels volumes de vin et d'eau la seconde cuillère contient-elle ? Donner des fractions.
   d. Recopier et compléter le tableau des volumes à la fin, en mL, avec des fractions.

      | | Vin | Eau | Total |
      | --- | --- | --- | --- |
      | Premier verre | | | |
      | Second verre | | | |

   e. Répondre à la question posée.
2. Est-ce un hasard des nombres ? Chaque verre contient maintenant ~V~ mL, et la cuillère ~c~ mL, avec ~0<c<V~.
   a. Après la première cuillère, exprimer en fonction de ~V~ et de ~c~ la proportion de vin dans le second verre.
   b. Montrer qu'à la fin, le second verre contient $\dfrac{cV}{V+c}$ mL de vin.
   c. Exprimer le volume d'eau passé dans le premier verre. Conclure.
   d. Vérifier avec les nombres de la question 1).
3. Sans aucun calcul de proportion. On garde les verres de ~V~ mL. À la fin, on note ~x~ le volume d'eau dans le premier verre, en mL.
   a. Quel est le volume total dans chaque verre à la fin ?
   b. Exprimer en fonction de ~x~ le volume de vin dans le premier verre.
   c. Où est le vin qui manque ? Quel est son volume ? Conclure.
   d. A-t-on utilisé le fait que le mélange est bien remué ?
   e. Un paquet contient ~26~ cartes rouges, un autre ~26~ cartes noires. On met ~5~ cartes rouges dans le paquet noir et on mélange. Puis on prend ~5~ cartes au hasard dans ce paquet et on les met dans le premier. Comparer le nombre de cartes noires du premier paquet et le nombre de cartes rouges du second.
4. Des volumes différents. Le premier verre contient ~100~ mL de vin, le second ~200~ mL d'eau. La cuillère contient toujours ~10~ mL.
   a. Calculer à la fin le volume d'eau dans le premier verre et le volume de vin dans le second. Les comparer.
   b. Quel pourcentage du premier verre l'eau représente-t-elle ? Quel pourcentage du second verre le vin représente-t-il ? Arrondir au dixième.
   c. Que faut-il préciser quand on demande s'il y a « plus d'eau » ou « plus de vin » ?
5. Recommencer. On revient aux deux verres de ~100~ mL et à la cuillère de ~10~ mL. Une **manœuvre**, c'est une cuillère à l'aller, puis une cuillère au retour. On fait plusieurs manœuvres de suite. Avant l'une d'elles, le premier verre contient ~w~ mL de vin et ~100-w~ mL d'eau. D'après la question 3), le second contient alors ~100-w~ mL de vin et ~w~ mL d'eau.
   a. Quel volume de vin la première cuillère emporte-t-elle ? Quel volume de vin reste-t-il dans le premier verre ?
   b. Montrer que le second verre contient alors ~100-0.9w~ mL de vin, pour un volume total de ~110~ mL.
   c. Quelle fraction du second verre la cuillère de retour prend-elle ? Quel volume de vin rapporte-t-elle ?
   d. Montrer qu'après cette manœuvre, le premier verre contient $\dfrac{9w+100}{11}$ mL de vin. Vérifier avec ~w=100~.
   e. On appelle **écart** la différence, en mL, entre le vin et l'eau du premier verre. Montrer que l'écart vaut ~2w-100~ avant la manœuvre, et $\dfrac{9}{11}(2w-100)$ après.
   f. Quel est le taux d'évolution de l'écart à chaque manœuvre, au dixième ? Et pour deux manœuvres de suite ?
6. Jusqu'où ? Au départ, l'écart est de ~100~ mL. On cherche le plus petit nombre de manœuvres pour que l'écart soit inférieur à ~1~ mL.
   a. Compléter les pointillés du programme.

      ```python
      ecart = 100
      n = 0
      while ecart >= ......:
          ecart = ecart * ......
          n = n + ......
      print(n)
      ```

   b. Exécuter le programme et conclure.
   c. Dans ce modèle, l'écart peut-il devenir nul ? Les deux verres peuvent-ils avoir exactement le même contenu ?
