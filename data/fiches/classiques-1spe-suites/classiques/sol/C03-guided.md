On traduit le modèle par une relation entre trois termes consécutifs, on calcule les termes avec une liste Python, puis on trouve la somme en faisant apparaître des termes qui se simplifient.

1.
   a. Chaque mois, les couples déjà là sont ceux du mois précédent. Les couples qui donnent naissance sont ceux qui étaient présents deux mois plus tôt.

      | Mois | $3$ | $4$ | $5$ | $6$ |
      | ---- | --- | --- | --- | --- |
      | Couples déjà là | $1$ | $2$ | $3$ | $5$ |
      | Couples nés ce mois | $1$ | $1$ | $2$ | $3$ |
      | Total $f_n$ | $2$ | $3$ | $5$ | $8$ |

   b. Au mois ~n+2~, aucun lapin n'est mort : les ~f_{n+1}~ couples du mois précédent sont encore là. De plus, les couples qui engendrent un nouveau couple sont ceux qui sont nés au plus tard au mois ~n~ : il y en a ~f_n~, donc ~f_n~ naissances. Au total, **~f_{n+2}=f_{n+1}+f_n~**.
   c. En additionnant à chaque fois les deux derniers termes, on obtient :

      $$1,\ 1,\ 2,\ 3,\ 5,\ 8,\ 13,\ 21,\ 34,\ 55,\ 89,\ 144$$

      Au bout d'un an, il y a **~f_{12}=144~ couples**.

2. ~f_2-f_1=0~ et ~f_3-f_2=1~ : la différence n'est pas constante, donc la suite **n'est pas arithmétique**. $\dfrac{f_2}{f_1}=1$ et $\dfrac{f_3}{f_2}=2$ : le quotient n'est pas constant, donc la suite **n'est pas géométrique**.

3.
   a. On ajoute à la liste la somme de ses deux derniers éléments. En Python, `L[-1]` désigne le dernier élément et `L[-2]` l'avant-dernier.

      ```python
      def fibonacci(n):
          L = [1, 1]
          for k in range(n - 2):
              L.append(L[-1] + L[-2])
          return L
      ```

      On peut aussi écrire `L[k] + L[k + 1]`.

   b. `fibonacci(17)` renvoie une liste qui se termine par `987, 1597`. Les termes augmentent à partir du rang ~2~, donc le premier terme strictement supérieur à ~1000~ est **~f_{17}=1597~**, de rang ~17~.

4. On calcule $\dfrac{8}{5}$, $\dfrac{34}{21}$, $\dfrac{89}{55}$ et $\dfrac{144}{89}$ :

   | $n$ | $5$ | $8$ | $10$ | $11$ |
   | --- | --- | --- | ---- | ---- |
   | Quotient | $1.600$ | $1.619$ | $1.618$ | $1.618$ |

   Les quotients **semblent se rapprocher d'un nombre voisin de ~1.618~**. Ce nombre s'appelle le nombre d'or.

5.
   a. Pour tout entier ~k>=1~, ~f_{k+2}=f_{k+1}+f_k~. En retranchant ~f_{k+1}~ aux deux membres, on obtient ~f_k=f_{k+2}-f_{k+1}~.
   b. On écrit cette égalité pour ~k~ allant de ~1~ à ~n~ :

      $$\begin{align*} f_1 &= f_3-f_2 \\ f_2 &= f_4-f_3 \\ f_3 &= f_5-f_4 \\ &\ \,\vdots \\ f_n &= f_{n+2}-f_{n+1} \end{align*}$$

      On additionne membre à membre. À droite, ~f_3~ apparaît une fois avec le signe $+$ et une fois avec le signe $-$ : ces deux termes se simplifient. De proche en proche, il en va de même de ~f_4~, ~f_5~, jusqu'à ~f_{n+1}~. Il reste seulement ~f_{n+2}-f_2~. Comme ~f_2=1~ :

      $$S_n=f_{n+2}-1$$

      Par exemple, ~S_5=1+1+2+3+5=12~ et ~f_7-1=13-1=12~.

6. Le modèle suppose par exemple qu'aucun lapin ne meurt. On peut aussi citer : chaque portée compte exactement un mâle et une femelle, la place et la nourriture ne manquent jamais, tous les couples se reproduisent chaque mois.
