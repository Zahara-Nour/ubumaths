**Partie A**

1. Sur chaque nœud, la somme des probabilités des branches vaut $1$. Après un tir réussi, le suivant est réussi avec la probabilité $1-0{,}65=0{,}35$. Après un tir manqué, il est réussi avec la probabilité $0{,}5.$

   ```probtree
   A_1:0.6
     A_2:0.35
       A_3:0.35
       \overline{A_3}:0.65
     \overline{A_2}:0.65
       A_3:0.5
       \overline{A_3}:0.5
   \overline{A_1}:0.4
     A_2:0.5
       A_3:0.35
       \overline{A_3}:0.65
     \overline{A_2}:0.5
       A_3:0.5
       \overline{A_3}:0.5
   ```
2. L'évènement $X=2$ correspond à trois chemins de l'arbre, selon le tir manqué. On calcule la probabilité de chacun en multipliant les probabilités le long du chemin.

   **Troisième tir manqué :**

   $$p\left(A_1\cap A_2\cap\,\overline{A_3}\right)=0{,}6\times0{,}35\times0{,}65=0{,}1365$$

   **Deuxième tir manqué :**

   $$p\left(A_1\cap\,\overline{A_2}\,\cap\,A_3\right)=0{,}6\times0{,}65\times0{,}5=0{,}195$$

   **Premier tir manqué :**

   $$p\left(\overline{A_1}\,\cap\,A_2\cap A_3\right)=0{,}4\times0{,}5\times0{,}35=0{,}07$$

   Ces trois évènements sont incompatibles, donc :

   $$p(X=2)=0{,}1365+0{,}195+0{,}07=0{,}4015.$$
3.
   1. La somme des probabilités de la loi de $X$ vaut $1$, donc :

      $$\begin{array}{rcl}p(X=1)&=&1-0{,}1-0{,}4015-0{,}0735\\
      &=&0{,}425\end{array}$$

      On obtient le tableau suivant, présenté ici en colonnes.

      | $x_i$ | $p(X=x_i)$ |
      | :-: | :-: |
      | $0$ | $0{,}1$ |
      | $1$ | $0{,}425$ |
      | $2$ | $0{,}4015$ |
      | $3$ | $0{,}0735$ |

   2. On applique la définition de l'espérance. Le terme associé à $0$ est nul, donc :

      $$\begin{array}{rcl}E(X)&=&1\times0{,}425+2\times0{,}4015\\
      &&{}+3\times0{,}0735\\
      &=&0{,}425+0{,}803+0{,}2205\\
      &=&1{,}4485.\end{array}$$
   3. Sur un grand nombre de joueurs, chacun atteint la cible en moyenne environ $1{,}45$ fois au cours de ses trois tirs.

**Partie B**

1.
   1. Pour chaque joueur, il y a deux issues : il est gagnant, avec la probabilité $p(X=3)=0{,}0735$, ou il ne l'est pas. Les $15$ joueurs jouent dans des conditions identiques et indépendantes. La variable $Y$ compte les gagnants : elle suit la loi binomiale de paramètres $15$ et $0{,}0735.$
   2. On calcule :

      $$p(Y=5)=\dbinom{15}{5}\times0{,}0735^5\times0{,}9265^{10}$$

      À la calculatrice, $p(Y=5)\approx0{,}003.$
2. Pour un groupe de $N$ personnes, $Y$ suit la loi binomiale de paramètres $N$ et $0{,}0735$. L'évènement contraire de « il y a au moins un gagnant » est « il n'y a aucun gagnant », c'est-à-dire $Y=0$. Donc :

   $$p(Y\geqslant1)=1-p(Y=0)=1-0{,}9265^N$$

   On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{cl}&1-0{,}9265^N\geqslant0{,}98\\
   \iff&0{,}9265^N\leqslant0{,}02\\
   \iff&N\ln(0{,}9265)\leqslant\ln(0{,}02)\\
   \iff&N\geqslant\dfrac{\ln(0{,}02)}{\ln(0{,}9265)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}9265)$, qui est négatif.

   Or $\dfrac{\ln(0{,}02)}{\ln(0{,}9265)}\approx51{,}2$. Il faut donc qu'au moins $52$ personnes se présentent à ce stand.
