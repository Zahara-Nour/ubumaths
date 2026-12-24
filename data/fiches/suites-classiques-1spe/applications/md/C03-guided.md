Au début du premier mois, on place un couple de jeunes lapins dans un enclos. On suppose qu'un couple né un certain mois est adulte le mois suivant, puis qu'il engendre un nouveau couple chaque mois à partir du mois d'après. On suppose aussi qu'aucun lapin ne meurt.

Pour tout entier ~n>=1~, on note ~f_n~ le nombre de couples présents au cours du ~n~-ième mois. Ainsi ~f_1=1~ et ~f_2=1~.

1. Mettre le problème en équation.
   a. Compléter le tableau.

      | Mois | $3$ | $4$ | $5$ | $6$ |
      | ---- | --- | --- | --- | --- |
      | Couples déjà là | $1$ | … | … | … |
      | Couples nés ce mois | $1$ | … | … | … |
      | Total $f_n$ | $2$ | … | … | … |

   b. Expliquer pourquoi, pour tout entier ~n>=1~, ~f_{n+2}=f_{n+1}+f_n~.
   c. Calculer le nombre de couples au bout d'un an, c'est-à-dire ~f_{12}~.
2. La suite ~(f_n)~ est-elle arithmétique ? géométrique ? Justifier.
3. La fonction `fibonacci(n)` doit renvoyer la liste des `n` premiers termes de la suite, pour `n` au moins égal à ~2~.

   ```python
   def fibonacci(n):
       L = [1, 1]
       for k in range(n - 2):
           L.append(.........)
       return L
   ```

   a. Compléter les pointillés.
   b. À l'aide de cette fonction, déterminer le premier terme de la suite strictement supérieur à ~1000~ et son rang.
4. Calculer, à ~0.001~ près, les quotients $\dfrac{f_{n+1}}{f_n}$ pour ~n~ égal à ~5~, ~8~, ~10~ et ~11~. Que peut-on conjecturer ?
5. Une somme. On note $S_n=f_1+f_2+\ldots+f_n$.
   a. Justifier que, pour tout entier ~k>=1~, ~f_k=f_{k+2}-f_{k+1}~.
   b. En écrivant cette égalité pour ~k~ allant de ~1~ à ~n~ et en additionnant, montrer que ~S_n=f_{n+2}-1~.
6. Citer une hypothèse de ce modèle qui n'est pas réaliste.
