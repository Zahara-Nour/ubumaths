Ce problème vient d'un livre chinois du Ve siècle, écrit par Zhang Qiujian. Un coq vaut ~5~ pièces, une poule ~3~ pièces, et trois poussins ~1~ pièce. Les poussins se vendent par trois. Avec exactement ~100~ pièces, on achète exactement ~100~ volailles. Combien de coqs, de poules et de poussins achète-t-on ? Un de ces nombres peut être nul.

**Une idée nouvelle.** Il y a trois inconnues, mais seulement deux équations. On élimine une inconnue, puis on se sert du fait que les nombres cherchés sont **entiers**.

*Exemple.* On achète ~10~ fruits pour ~22~ pièces : ~a~ mangues à ~4~ pièces l'une, ~b~ pommes à ~3~ pièces l'une et ~c~ prunes à ~1~ pièce l'une. Les nombres ~a~, ~b~ et ~c~ sont des entiers naturels, avec ~a+b+c=10~ et ~4a+3b+c=22~.

**Étape 1 : éliminer une inconnue.** La première équation donne ~c=10-a-b~. On remplace ~c~ dans la seconde :

$$\begin{align*} 4a+3b+(10-a-b) &= 22 \\ 3a+2b &= 12 \end{align*}$$

**Étape 2 : se servir des entiers.** On a ~3a=12-2b=2(6-b)~, donc ~3a~ est un multiple de ~2~. Le nombre ~2a~ aussi, et il ne diffère de ~3a~ que de ~a~. Or ~a=3a-2a~ : c'est la différence de deux multiples de ~2~, donc ~a~ est un multiple de ~2~.

**Étape 3 : essayer les valeurs possibles.** Comme $b\geqslant0$, on a $3a\leqslant12$, donc $a\leqslant4$. Il reste ~a=0~, ~a=2~ ou ~a=4~. On calcule ~b~, puis ~c~ :

| $a$ | $b$ | $c$ |
| --- | --- | --- |
| $0$ | $6$ | $4$ |
| $2$ | $3$ | $5$ |
| $4$ | $0$ | $6$ |

On vérifie chaque ligne dans les deux équations de départ : il y a trois solutions.

1. Mettre en équation. On note ~x~ le nombre de coqs, ~y~ le nombre de poules et ~z~ le nombre de poussins.
   a. Dans quel ensemble de nombres cherche-t-on ~x~, ~y~ et ~z~ ? Écrire deux équations : une pour le nombre de volailles, une pour le prix.
   b. Vérifier que ~4~ coqs, ~18~ poules et ~78~ poussins conviennent.
2. Éliminer une inconnue.
   a. Exprimer ~z~ en fonction de ~x~ et de ~y~.
   b. Remplacer ~z~ dans l'équation du prix, puis montrer que ~7x+4y=100~.
   c. On oublie un instant les volailles : ~x~ et ~y~ sont deux nombres réels. Exprimer ~y~ en fonction de ~x~, puis calculer ~y~ pour ~x=1~ et pour ~x=2~. Combien l'équation ~7x+4y=100~ a-t-elle de solutions réelles ?
3. Se servir des entiers. De nouveau, ~x~, ~y~ et ~z~ sont des entiers naturels.
   a. Montrer que ~7x~ est un multiple de ~4~.
   b. Calculer ~8x-7x~. En déduire que ~x~ est un multiple de ~4~.
   c. On écrit ~x=4k~, où ~k~ est un entier naturel. Exprimer ~y~, puis ~z~, en fonction de ~k~.
4. Trouver toutes les solutions.
   a. Le nombre ~y~ ne peut pas être négatif. Quelles sont les valeurs possibles de ~k~ ?
   b. Donner toutes les solutions du problème, et vérifier qu'elles conviennent. Combien y en a-t-il avec au moins un coq ?
   c. Le programme ci-dessous essaie toutes les valeurs utiles de ~x~ et de ~y~. On rappelle que `range(21)` donne les entiers de ~0~ à ~20~. Pour chaque valeur de `x`, la seconde boucle essaie toutes les valeurs de `y`. Expliquer le choix de ~21~ et de ~34~, puis exécuter le programme et comparer.

      ```python
      for x in range(21):
          for y in range(34):
              z = 100 - x - y
              if 7 * x + 4 * y == 100:
                  print(x, y, z)
      ```

5. D'autres animaux. Un bœuf vaut ~10~ pièces, un cochon ~3~ pièces, et deux moutons ~1~ pièce. Les moutons se vendent par deux. Avec exactement ~100~ pièces, on achète exactement ~100~ animaux : ~u~ bœufs, ~v~ cochons et ~w~ moutons.
   a. Écrire deux équations, puis montrer que ~19u+5v=100~.
   b. Montrer que ~u~ est un multiple de ~5~. On pourra calculer ~20u-19u~.
   c. Trouver toutes les solutions. Combien y en a-t-il avec au moins un animal de chaque sorte ?
   d. Adapter le programme de la question 4) c) à ce problème, puis l'exécuter.
6. Possible ou impossible ? On colle des timbres sur une lettre pour obtenir un montant exact.
   a. On a seulement des timbres à ~6~ centimes et à ~9~ centimes. Avec ~m~ timbres à ~6~ centimes et ~p~ timbres à ~9~ centimes, peut-on obtenir ~100~ centimes ? Justifier.
   b. On a maintenant seulement des timbres à ~3~ centimes et à ~5~ centimes. Parmi les montants entiers de ~1~ à ~10~ centimes, lesquels sont impossibles ?
   c. Démontrer que tous les montants entiers supérieurs à ~10~ centimes sont possibles. On pourra partir de trois montants possibles qui se suivent, et ajouter des timbres à ~3~ centimes.
