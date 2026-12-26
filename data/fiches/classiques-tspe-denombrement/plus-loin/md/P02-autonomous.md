Pour compter les éléments d'une réunion d'ensembles, il faut éviter de compter plusieurs fois le même élément. C'est le rôle de la **formule du crible**.

**L'outil.** Le nombre d'éléments d'un ensemble fini ~A~ se note $|A|$. Pour deux ensembles, un élément commun est compté deux fois dans la somme $|A|+|B|$, donc :

$$|A\cup B|=|A|+|B|-|A\cap B|$$

Par exemple, si $A=\{1\,;2\,;3\,;4\}$ et $B=\{3\,;4\,;5\}$, alors $|A\cup B|=4+3-2=5$.

**Le cas général.** Pour ~n~ ensembles finis $A_1$, $A_2$, …, $A_n$, on obtient le nombre d'éléments de la réunion ainsi : on ajoute les nombres d'éléments des ensembles ; on retranche ceux de toutes les intersections de deux ensembles ; on ajoute ceux de toutes les intersections de trois ensembles ; et ainsi de suite, en alternant les signes, jusqu'à l'intersection des ~n~ ensembles.

1. **Trois ensembles.** Écrire la formule pour trois ensembles ~A~, ~B~ et ~C~, et la démontrer à partir de la formule pour deux ensembles. On admet que $(A\cup B)\cap C$ est la réunion de $A\cap C$ et de $B\cap C$. Combien d'entiers de ~1~ à $1\,000$ ne sont multiples ni de ~2~, ni de ~3~, ni de ~5~ ? On admet que les multiples communs à ~2~ et ~3~ sont les multiples de ~6~, et de même avec ~10~, ~15~ et ~30~.
2. **La démonstration générale.** Soit ~S~ un ensemble à ~r~ éléments, avec $r\geqslant1$, et ~s~ un élément fixé de ~S~. À chaque partie de ~S~, on associe la partie obtenue en enlevant ~s~ s'il est présent, en l'ajoutant sinon. En déduire que ~S~ a autant de parties ayant un nombre pair d'éléments que de parties ayant un nombre impair d'éléments. Démontrer ensuite la formule du crible : on prendra un élément ~x~ de la réunion, on notera ~r~ le nombre d'ensembles qui le contiennent, et on montrera que ~x~ est compté exactement une fois.
3. **Des cadeaux pour tous.** On distribue ~5~ cadeaux tous différents à ~3~ enfants. Combien de distributions donnent au moins un cadeau à chaque enfant ? On pourra introduire, pour chaque enfant, l'ensemble des distributions où il ne reçoit rien. Même question avec ~6~ cadeaux différents et ~4~ enfants.
4. **Voir les six faces.** On lance ~10~ fois un dé équilibré à six faces. Calculer la probabilité que chacune des six faces sorte au moins une fois. Avec un programme ou une calculatrice, trouver le plus petit nombre de lancers pour lequel cette probabilité dépasse $\dfrac{1}{2}$.
