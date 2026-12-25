Si l'on range ~4~ chaussettes dans ~3~ tiroirs, l'un des tiroirs contient au moins deux chaussettes. Cette évidence permet de démontrer des résultats surprenants. Soit ~n~ un entier, $n\geqslant1$. Le **principe des tiroirs** affirme que, si l'on range plus de ~n~ objets dans ~n~ tiroirs, alors au moins un tiroir contient au moins ~2~ objets.

Pour s'en servir, il faut dire à chaque fois quels sont les objets et quels sont les tiroirs.

1. Le principe.
   a. Démontrer le principe des tiroirs en raisonnant par l'absurde.
   b. Soit ~k~ un entier, $k\geqslant1$. Démontrer de même la forme générale : si l'on range plus de ~kn~ objets dans ~n~ tiroirs, alors au moins un tiroir contient au moins ~k+1~ objets.
   c. On admet que personne n'a plus de $200\,000$ cheveux et que Paris compte plus de deux millions d'habitants. Montrer qu'au moins ~10~ habitants de Paris ont exactement le même nombre de cheveux.
2. Les poignées de main. Dans une réunion de ~n~ personnes, avec $n\geqslant2$, certaines se serrent la main. Deux personnes se serrent la main au plus une fois, et personne ne se serre la main à soi-même.
   a. Quelles sont les valeurs possibles du nombre de mains serrées par une personne ?
   b. Peut-il y avoir à la fois une personne qui n'a serré aucune main et une personne qui a serré la main de toutes les autres ?
   c. Démontrer qu'il y a deux personnes qui ont serré le même nombre de mains.
3. Cinq points dans un carré.
   a. On place ~5~ points dans un carré de côté ~1~, bords compris. Démontrer que deux de ces points sont à une distance inférieure ou égale à $\dfrac{\sqrt{2}}{2}$. *Indication.* Partager le carré en ~4~ carrés égaux.
   b. Montrer que ce résultat est faux avec ~4~ points.
4. Cinquante et un nombres. On choisit ~51~ entiers différents entre ~1~ et ~100~.
   a. Expliquer pourquoi tout entier entre ~1~ et ~100~ s'écrit $2^a\times m$, où ~a~ est un entier naturel et ~m~ un entier impair. Combien y a-t-il de valeurs possibles pour ~m~ ?
   b. Démontrer que, parmi les ~51~ nombres choisis, il y en a deux dont l'un divise l'autre.
   c. Trouver ~50~ entiers différents entre ~1~ et ~100~ dont aucun ne divise un autre.
5. Dix nombres. On choisit ~10~ entiers différents entre ~1~ et ~100~.
   a. Combien de parties non vides peut-on former avec ces ~10~ nombres ? Montrer que la somme des éléments d'une telle partie est comprise entre ~1~ et ~955~.
   b. En déduire que deux parties différentes ont la même somme, puis que l'on peut trouver deux parties non vides **sans élément commun** qui ont la même somme.
   c. Le principe dit que ces parties existent, mais pas comment les trouver : on les cherche avec Python. Chaque partie non vide est codée par un entier de ~1~ à ~1023~, écrit en base ~2~ : le chiffre des unités vaut ~1~ si le premier nombre est dans la partie, le chiffre suivant vaut ~1~ si le deuxième nombre y est, et ainsi de suite. Dans la liste `vus`, la case numéro `s` contient la première partie trouvée de somme `s`, ou la liste vide `[]`. Compléter les pointillés, puis exécuter le programme.

      ```python
      def meme_somme(nombres):
          vus = [[]] * 956
          for code in range(1, 1024):
              partie = []
              reste = code
              for x in nombres:
                  if reste % 2 == 1:
                      partie.append(.........)
                  reste = reste // 2
              s = .........
              if vus[s] != []:
                  return vus[s], partie
              vus[s] = .........

      liste = [19, 36, 49, 60, 74,
               86, 88, 89, 92, 93]
      print(meme_somme(liste))
      ```

6. Des nombres en ligne. On écrit ~n~ entiers naturels sur une ligne, avec $n\geqslant2$ : $u_1$, $u_2$, …, $u_n$. Pour tout entier ~j~ de ~1~ à ~n~, on pose $S_j=u_1+u_2+\ldots+u_j$.
   a. Quels sont les restes possibles dans la division euclidienne d'un entier naturel par ~n~ ?
   b. Démontrer que l'on peut trouver un ou plusieurs nombres consécutifs de la ligne dont la somme est un multiple de ~n~. *Indication.* Regarder les restes de $S_1$, $S_2$, …, $S_n$ : ou bien l'un d'eux est nul, ou bien deux d'entre eux sont égaux.
