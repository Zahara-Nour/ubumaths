Deux populations sortent ensemble quand le nombre d'années écoulées est un multiple commun de leurs deux cycles. On cherche donc le plus petit multiple commun non nul.

1.
   a. La population de cycle ~17~ ans sort au bout de ~17k~ années, où ~k~ est un entier, avec ~k>=1~. L'autre sort la même année si ~17k~ est un multiple de ~13~.

      Or ~17k=13k+4k~, et ~13k~ est un multiple de ~13~. Si ~17k~ est un multiple de ~13~, alors ~4k=17k-13k~ est la différence de deux multiples de ~13~ : c'est un multiple de ~13~.

      Pour ~k~ allant de ~1~ à ~12~, ~4k~ vaut ~4~, ~8~, ~12~, ~16~, ~20~, ~24~, ~28~, ~32~, ~36~, ~40~, ~44~ et ~48~. Aucun de ces nombres n'est un multiple de ~13~ : il n'y a pas de sortie commune.

      Pour ~k=13~, ~17k=17*13~ est un multiple de ~13~. Donc **il faut attendre ~17*13=221~ ans**. Comme ~2024+221=2245~, la prochaine sortie commune aura lieu **en 2245**.

   b. ~18~ n'est pas un multiple de ~12~, mais ~36=18*2=12*3~ est un multiple des deux. Ces populations sortiraient ensemble **tous les ~36~ ans** : c'est beaucoup plus fréquent.

2.
   a. On écrit la division euclidienne : ~n*p=q*M+r~, avec ~0<=r<M~. Alors ~r=n*p-q*M~.

      Les nombres ~n*p~ et ~q*M~ sont des multiples de ~n~, donc leur différence ~r~ aussi. De même, ~r~ est un multiple de ~p~. Donc ~r~ est un multiple commun de ~n~ et ~p~, strictement plus petit que ~M~. Or ~M~ est le plus petit multiple commun non nul. Donc ~r=0~, et **~n*p=q*M~ est un multiple de ~M~**.

   b. Comme ~M~ est un multiple de ~n~ et de ~p~, il existe deux entiers ~s~ et ~t~ tels que ~M=n*s~ et ~M=p*t~.

      On remplace ~M~ par ~n*s~ : ~n*p=q*n*s~. On divise par ~n~ : ~p=q*s~, donc ~q~ divise ~p~.

      On remplace ~M~ par ~p*t~ : ~n*p=q*p*t~. On divise par ~p~ : ~n=q*t~, donc ~q~ divise ~n~.

      Comme ~n~ est premier, ~q=1~ ou ~q=n~. Mais ~q~ divise ~p~, donc ~q<=p<n~ : le cas ~q=n~ est impossible. Donc ~q=1~, et **~M=n*p~**.

      Par exemple, pour ~n=17~ et ~p=13~, on retrouve ~221~.

3. On écrit les années de sortie de chaque population.

   Cycle de ~17~ ans : 2021, 2038, 2055, 2072, 2089.

   Cycle de ~13~ ans : 2024, 2037, 2050, 2063, 2076, 2089.

   La première sortie commune aura lieu en 2089. Ensuite, il faut attendre ~221~ ans, d'après la question 1). Comme ~2089+221=2310~, **les deux premières sorties communes auront lieu en 2089 et en 2310**.
