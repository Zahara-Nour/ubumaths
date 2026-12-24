On calcule les premiers termes à la main, puis on confie les longs calculs à un programme. Le calcul littéral permet de démontrer un résultat valable pour une infinité d'entiers.

1.
   a. On applique la règle à chaque terme :

      $$7,\ 22,\ 11,\ 34,\ 17,\ 52,\ 26,\ 13,\ 40$$

      $$20,\ 10,\ 5,\ 16,\ 8,\ 4,\ 2,\ 1$$

   b. On a calculé ~17~ termes, de ~u_0~ à ~u_{16}=1~ : le temps de vol de ~7~ est **~16~** et son altitude maximale est **~52~**.

2. ~1~ est impair, donc le terme suivant est ~3*1+1=4~, puis ~2~, puis ~1~. On retrouve ~1~, donc les mêmes calculs recommencent : la suite répète sans fin les valeurs ~1~, ~4~, ~2~. Elle prend toujours ces trois valeurs, elle **ne se rapproche donc d'aucun nombre**.

3. ~32~, ~16~, ~8~, ~4~, ~2~, ~1~ : le temps de vol de ~32~ est **~5~**.

   Plus généralement, tant qu'on n'a pas atteint ~1~, une puissance de ~2~ est paire, et sa moitié est la puissance de ~2~ précédente : on passe de ~2^k~ à ~2^{k-1}~, puis à ~2^{k-2}~, et ainsi de suite jusqu'à ~2^0=1~. L'exposant diminue de ~1~ à chaque étape : le temps de vol de ~2^k~ est **~k~**. Pour ~k=0~, on part de ~1~ et le temps de vol est bien ~0~.

4.
   a. On continue tant que ~1~ n'est pas atteint, et on compte une étape à chaque tour de boucle.

      ```python
      def temps_de_vol(n):
          u = n
          t = 0
          while u != 1:
              if u % 2 == 0:
                  u = u // 2
              else:
                  u = 3 * u + 1
              t = t + 1
          return t
      ```

      Pour l'entier ~7~, la fonction renvoie bien `16`. Pour l'entier ~27~, elle renvoie `111` : le temps de vol de ~27~ est **~111~**.

   b. On garde en mémoire le plus grand terme rencontré.

      ```python
      def altitude(n):
          u = n
          maxi = n
          while u != 1:
              if u % 2 == 0:
                  u = u // 2
              else:
                  u = 3 * u + 1
              if u > maxi:
                  maxi = u
          return maxi
      ```

      `altitude(27)` renvoie `9232` : l'altitude maximale de ~27~ est **~9232~**.

5.
   a. ~4k~ est pair, donc ~4k+1~ est impair. Première étape :

      $$3(4k+1)+1=12k+4$$

      ~12k+4=2(6k+2)~ est pair : la deuxième étape donne ~6k+2~. ~6k+2=2(3k+1)~ est pair : la troisième étape donne **~3k+1~**.

   b. ~4k+1-(3k+1)=k~ et ~k>=1~, donc ~3k+1<4k+1~ : **au bout de trois étapes, on est descendu sous l'entier de départ**. Pour ~13=4*3+1~, on a ~k=3~ et les étapes donnent ~40~, ~20~, ~10~ : on obtient bien ~3*3+1=10~, et ~10<13~.

6. **Non.** Il a vérifié ~10000~ cas, mais il reste une infinité d'entiers à tester : l'un d'eux pourrait ne jamais atteindre ~1~. Des exemples, même très nombreux, ne remplacent pas une démonstration. À ce jour, personne n'a démontré que tous les entiers atteignent ~1~, ni trouvé d'entier qui ne l'atteint pas : c'est une **conjecture**.
