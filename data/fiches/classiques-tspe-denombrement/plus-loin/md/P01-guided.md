Un glacier propose ~5~ parfums, numérotés de ~1~ à ~5~. Une coupe contient ~3~ boules. On peut prendre plusieurs fois le même parfum, et l'ordre des boules dans la coupe ne compte pas. Combien de coupes différentes peut-on commander ?

Un k-uplet tient compte de l'ordre ; une combinaison interdit les répétitions. Aucun des deux ne convient ici. On appelle ces choix des **combinaisons avec répétition**, et on va apprendre à les compter.

1. **Une fausse piste.**
   a. On note d'abord les boules dans l'ordre où elles sont servies. Combien y a-t-il de triplets de parfums, répétitions permises ?
   b. Un élève écrit : « L'ordre ne compte pas, donc je divise par $3!$. » Calculer son résultat. Pourquoi est-il forcément faux ?
   c. Combien de triplets donnent la coupe « parfums ~1~, ~2~ et ~3~ » ? la coupe « deux boules du parfum ~1~ et une du parfum ~2~ » ? la coupe « trois boules du parfum ~1~ » ? Expliquer l'erreur de l'élève.
2. **Un outil nouveau : les étoiles et les barres.**

   On passe devant les bacs dans l'ordre, du parfum ~1~ au parfum ~5~. On écrit la lettre E (une étoile) pour chaque boule prise, et la lettre B (une barre) chaque fois que l'on passe au bac suivant. Il y a ~5~ bacs, donc on écrit ~4~ barres.

   *Exemple.* Le mot EEBBEBB se lit ainsi : deux boules du parfum ~1~, puis une barre ; aucune du parfum ~2~, puis une barre ; une du parfum ~3~, puis une barre ; aucune du parfum ~4~, puis une barre ; aucune du parfum ~5~.

   a. Quelle coupe correspond au mot BEBEBBE ? Quel mot correspond à la coupe « trois boules du parfum ~4~ » ?
   b. Expliquer pourquoi chaque coupe correspond à un mot et un seul formé de ~3~ lettres E et de ~4~ lettres B. En déduire qu'il y a $\dbinom{7}{3}$ coupes, et calculer ce nombre.
   c. Contrôler ce résultat : compter séparément les coupes qui ont trois parfums différents, exactement deux parfums, un seul parfum.
3. **Le cas général.** Soit ~n~ et ~k~ deux entiers, $n\geqslant1$ et $k\geqslant1$. On choisit ~k~ objets parmi ~n~ sortes. Les répétitions sont permises et l'ordre ne compte pas.
   a. Combien de lettres E et de lettres B contient le mot associé à un choix ? En déduire que le nombre de choix est :

      $$\dbinom{n+k-1}{k}$$

   b. Un domino porte deux nombres de ~0~ à ~6~, égaux ou non. Dans un jeu, chaque domino possible figure une seule fois. Combien y a-t-il de dominos ?
   c. On distribue ~10~ bonbons identiques à ~4~ enfants. On note $x_1$, $x_2$, $x_3$, $x_4$ les nombres de bonbons reçus par chacun. Expliquer pourquoi le nombre de distributions est le nombre de solutions, en entiers naturels, de l'équation :

      $$x_1+x_2+x_3+x_4=10$$

      Calculer ce nombre.
   d. Même question si chaque enfant doit recevoir au moins un bonbon. On pourra commencer par donner un bonbon à chacun.
4. **Attention aux probabilités.** On lance trois dés équilibrés identiques. On note les trois nombres obtenus, sans tenir compte de l'ordre.
   a. Montrer qu'il y a ~56~ résultats possibles.
   b. Pour calculer une probabilité, on imagine que les dés sont de trois couleurs différentes. Combien y a-t-il alors de triplets équiprobables ? En déduire la probabilité d'obtenir trois ~1~, puis celle d'obtenir deux ~1~ et un ~2~, puis celle d'obtenir un ~1~, un ~2~ et un ~3~.
   c. Un élève affirme : « Il y a ~56~ résultats, donc chacun a une probabilité de $\dfrac{1}{56}$. » Que lui répondre ?
5. **Une seconde preuve.** On décrit un choix de ~k~ objets par la liste de leurs numéros de sorte, rangés dans l'ordre croissant : $a_1\leqslant a_2\leqslant\ldots\leqslant a_k$, où chaque $a_i$ est un entier de ~1~ à ~n~. Par exemple, la coupe EEBBEBB est décrite par la liste $(1\,;1\,;3)$.

   On augmente le premier nombre de ~0~, le deuxième de ~1~, le troisième de ~2~, et ainsi de suite : pour tout ~i~ de ~1~ à ~k~, on pose $b_i=a_i+i-1$.

   a. Avec ~n=5~ et ~k=3~, calculer la liste $(b_1\,;b_2\,;b_3)$ obtenue à partir de $(1\,;1\,;3)$, de $(2\,;4\,;4)$ et de $(5\,;5\,;5)$.
   b. Montrer que les nombres $b_1$, $b_2$, …, $b_k$ sont rangés dans l'ordre strictement croissant et sont compris entre ~1~ et ~n+k-1~.
   c. Réciproquement, on se donne des entiers $b_1<b_2<\ldots<b_k$ compris entre ~1~ et ~n+k-1~. Montrer qu'ils proviennent d'une liste $a_1\leqslant a_2\leqslant\ldots\leqslant a_k$ et d'une seule. Retrouver ainsi la formule de la question 3) a).
6. **Vérifier par un programme.**
   a. Le programme suivant parcourt les listes croissantes de trois parfums. Compléter les pointillés, puis exécuter le programme.

      ```python
      total = 0
      for p1 in range(1, 6):
          for p2 in range(......, 6):
              for p3 in range(......, 6):
                  total = total + 1
      print(total)
      ```

   b. Comment le modifier pour retrouver le nombre de résultats des trois dés ?
