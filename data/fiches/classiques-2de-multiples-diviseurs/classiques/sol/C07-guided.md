Deux populations sortent ensemble quand le nombre d'années écoulées est un multiple commun de leurs deux cycles. On cherche donc le plus petit multiple commun non nul.

1.
   a. On a ~17k=13k+4k~, et ~13k~ est un multiple de ~13~.

      Si ~4k~ est un multiple de ~13~, alors ~17k~ est la somme de deux multiples de ~13~ : c'est un multiple de ~13~.

      Réciproquement, si ~17k~ est un multiple de ~13~, alors ~4k=17k-13k~ est la différence de deux multiples de ~13~ : c'est un multiple de ~13~.

   b. Pour ~k~ allant de ~1~ à ~12~, ~4k~ vaut ~4~, ~8~, ~12~, ~16~, ~20~, ~24~, ~28~, ~32~, ~36~, ~40~, ~44~ et ~48~. Les multiples de ~13~ jusqu'à ~48~ sont ~13~, ~26~ et ~39~ : aucun n'est dans la liste.
   c. Pour ~k=13~, ~4k=4*13~ est un multiple de ~13~. C'est la première valeur qui convient. Le nombre d'années est ~17*13=221~. **Il faut attendre ~221~ ans.** Comme ~2024+221=2245~, la prochaine sortie commune aura lieu **en 2245**.

2.
   a. On obtient :

      | | $p=2$ | $p=3$ | $p=4$ | $p=5$ | $p=6$ |
      | --- | --- | --- | --- | --- | --- |
      | $n=12$ | $12$ | $12$ | $12$ | $60$ | $12$ |
      | $n=13$ | $26$ | $39$ | $52$ | $65$ | $78$ |
      | $n=14$ | $14$ | $42$ | $28$ | $70$ | $42$ |
      | $n=15$ | $30$ | $15$ | $60$ | $15$ | $30$ |
      | $n=16$ | $16$ | $48$ | $16$ | $80$ | $48$ |
      | $n=17$ | $34$ | $51$ | $68$ | $85$ | $102$ |
      | $n=18$ | $18$ | $18$ | $36$ | $90$ | $18$ |

   b. Quand le nombre du tableau est égal à ~n~, les cigales rencontrent les prédateurs **à chaque sortie**. Cela arrive par exemple pour ~n=12~ avec ~p=2~, et pour ~n=15~ avec ~p=3~.

      Seules les lignes ~n=13~ et ~n=17~ ne contiennent jamais ~n~. **Les cycles de ~13~ ans et de ~17~ ans évitent cette situation.**

3.
   a. On a ~r=n*p-q*M~. Le nombre ~n*p~ est un multiple de ~n~, et ~q*M~ aussi, car ~M~ est un multiple de ~n~. Leur différence ~r~ est donc un multiple de ~n~. De même, ~n*p~ et ~q*M~ sont des multiples de ~p~, donc ~r~ est un multiple de ~p~.
   b. ~r~ est un multiple commun de ~n~ et ~p~, et il est strictement plus petit que ~M~. Or ~M~ est le plus petit multiple commun non nul. Donc ~r~ est nul : **~r=0~**, et ~n*p=q*M~.
   c. On remplace ~M~ par ~n*s~ : ~n*p=q*n*s~. On divise par ~n~, qui n'est pas nul : **~p=q*s~**.

      On remplace ~M~ par ~p*t~ : ~n*p=q*p*t~. On divise par ~p~, qui n'est pas nul : **~n=q*t~**.

   d. D'après la question c), ~q~ divise ~n~. Comme ~n~ est premier, ~q=1~ ou ~q=n~. De plus, ~q~ divise ~p~, donc ~q<=p<n~ : le cas ~q=n~ est impossible. Donc ~q=1~, et ~n*p=M~.

      **Si ~n~ est premier et si ~1<p<n~, le plus petit multiple commun non nul de ~n~ et ~p~ est ~n*p~.**

      Pour ~n=17~ et ~p=13~, on retrouve ~17*13=221~.

4.
   a. `m` parcourt les multiples de `n`. On s'arrête au premier qui est aussi un multiple de `p`.

      ```python
      def rencontre(n, p):
          m = n
          while m % p != 0:
              m = m + n
          return m
      ```

   b. `m` vaut successivement ~17~, ~34~, ~51~, ~68~ et ~85~. Comme ~85=5*17~, la boucle s'arrête : `rencontre(17, 5)` renvoie **`85`**.
   c. `m` prend toutes les valeurs ~n~, ~2n~, ~3n~, et ainsi de suite. Au plus tard, il atteint ~p*n~, qui est un multiple de ~p~ : la boucle s'arrête.

5.
   a. Population de cycle ~17~ ans : 2021, 2038, 2055, 2072, 2089.

      Population de cycle ~13~ ans : 2024, 2037, 2050, 2063, 2076, 2089.

      **La première sortie commune aura lieu en 2089.**

   b. À partir de 2089, la situation est celle de la question 1) : il faut attendre ~221~ ans. Comme ~2089+221=2310~, la sortie commune suivante aura lieu **en 2310**.

6. Les multiples de ~18~ sont ~18~, ~36~… ~18~ n'est pas un multiple de ~12~, mais ~36=12*3~ en est un. Ces populations sortiraient ensemble **tous les ~36~ ans** seulement, au lieu de ~221~ ans. Pourtant, ces cycles ont à peu près la même durée : avec des nombres premiers, les rencontres sont beaucoup plus rares.
