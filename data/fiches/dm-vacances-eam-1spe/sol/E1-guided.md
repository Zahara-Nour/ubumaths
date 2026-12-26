**Méthode.** On interroge un spectateur **au hasard** : chaque spectateur a la même chance d'être choisi, donc les proportions de l'énoncé sont des probabilités. « Parmi les spectateurs abonnés, 40 % sont jeunes » donne une probabilité **conditionnelle** : $P_A(J) = 0.4$.

1. On lit dans l'énoncé :

   - $P(A) = 0.6$, donc $P(\overline{A}) = 1 - 0.6 = 0.4$ ;
   - $P_A(J) = 0.4$, donc $P_A(\overline{J}) = 1 - 0.4 = 0.6$ ;
   - $P_{\overline{A}}(J) = 0.2$, donc $P_{\overline{A}}(\overline{J}) = 1 - 0.2 = 0.8$.

   ```probtree
   $A$:0.6
     $J$:0.4
     $\overline{J}$:0.6
   $\overline{A}$:0.4
     $J$:0.2
     $\overline{J}$:0.8
   ```

   **Conseil.** Les branches qui partent d'un même nœud ont une somme égale à 1 : c'est un moyen rapide de vérifier l'arbre.

2. La probabilité d'une intersection est le produit des probabilités lues sur le chemin qui y mène :

   $$P(A \cap J) = P(A) \times P_A(J) = 0.6 \times 0.4 = 0.24.$$

   **Interprétation :** 24 % des spectateurs du cinéma sont à la fois abonnés et jeunes.

3. Les événements $A$ et $\overline{A}$ forment une partition de l'univers (un spectateur est abonné ou ne l'est pas). D'après la formule des probabilités totales :

   $$\begin{align*} P(J) &= P(A \cap J) + P(\overline{A} \cap J) \\ &= P(A) \times P_A(J) + P(\overline{A}) \times P_{\overline{A}}(J) \\ &= 0.24 + 0.4 \times 0.2 \\ &= 0.24 + 0.08 \\ &= 0.32. \end{align*}$$

4. On choisit un spectateur **jeune** : on sait que $J$ est réalisé, et l'on cherche la probabilité qu'il soit abonné, c'est-à-dire $P_J(A)$. Par définition d'une probabilité conditionnelle :

   $$P_J(A) = \dfrac{P(A \cap J)}{P(J)} = \dfrac{0.24}{0.32} = \dfrac{3}{4} = 0.75.$$

   Comme $0.75 > 0.5$, il y a bien plus d'une chance sur deux qu'un spectateur jeune soit abonné : **l'affirmation est exacte.**

   **Attention.** Il ne faut pas confondre $P_J(A)$ (parmi les jeunes, la part des abonnés) avec $P_A(J) = 0.4$ (parmi les abonnés, la part des jeunes), qui se lit sur l'arbre.

5.
   a. Un spectateur paie 0, 2 ou 5 euros : $X$ prend les valeurs $0$, $2$ et $5$.

      - $X = 0$ : le spectateur est abonné et jeune, donc $P(X = 0) = P(A \cap J) = 0.24$ ;
      - $X = 2$ : le spectateur est abonné et n'est pas jeune, donc $P(X = 2) = P(A \cap \overline{J}) = P(A) \times P_A(\overline{J}) = 0.6 \times 0.6 = 0.36$ ;
      - $X = 5$ : le spectateur n'est pas abonné, quel que soit son âge, donc $P(X = 5) = P(\overline{A}) = 0.4$.

      La loi de probabilité de $X$ :

      | $x_i$        | $0$    | $2$    | $5$   |
      | ------------ | ------ | ------ | ----- |
      | $P(X = x_i)$ | $0.24$ | $0.36$ | $0.4$ |

      **Vérification.** La somme des probabilités d'une loi vaut 1 : $0.24 + 0.36 + 0.4 = 1$.

   b. Par définition, l'espérance de $X$ est la somme des valeurs prises par $X$, chacune multipliée par sa probabilité :

      $$\begin{align*} E(X) &= 0 \times 0.24 + 2 \times 0.36 + 5 \times 0.4 \\ &= 0 + 0.72 + 2 \\ &= 2.72. \end{align*}$$

      **Interprétation :** sur un grand nombre de spectateurs, le prix payé pour une place est en moyenne de $2.72$ euros.
