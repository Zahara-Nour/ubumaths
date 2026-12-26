1. L'énoncé donne $p_R(E)=0{,}4$ et $p_{\overline{R}}(E)=0{,}7.$ Sur chaque nœud, la somme des probabilités des branches vaut $1.$

   ```probtree
   R:\alpha
     E:0.4
     \overline{E}:0.6
   \overline{R}:1-\alpha
     E:0.7
     \overline{E}:0.3
   ```
2.
   1. Les évènements $R$ et $\overline{R}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}p(E)&=&p(R\cap E)+p\left(\overline{R}\,\cap\,E\right)\\
      &=&\alpha\times0{,}4+(1-\alpha)\times0{,}7\\
      &=&0{,}4\,\alpha+0{,}7-0{,}7\,\alpha\\
      &=&0{,}7-0{,}3\,\alpha.\end{array}$$
   2. L'énoncé donne $p(E)=0{,}58.$ On a donc $0{,}7-0{,}3\,\alpha=0{,}58,$ c'est-à-dire $0{,}3\,\alpha=0{,}12.$ Donc :

      $$\alpha=\dfrac{0{,}12}{0{,}3}=0{,}4.$$
3. On cherche la probabilité de $\overline{R}$ sachant $E.$ Comme $p\left(\overline{R}\right)=1-0{,}4=0{,}6$ :

   $$p\left(\overline{R}\,\cap\,E\right)=0{,}6\times0{,}7=0{,}42$$

   On en déduit :

   $$p_E\left(\overline{R}\right)=\dfrac{p\left(\overline{R}\,\cap\,E\right)}{p(E)}=\dfrac{0{,}42}{0{,}58}\approx0{,}72.$$
4. « Le client loue un vélo tout terrain électrique » est l'évènement $\overline{R}\,\cap\,E.$ D'après le calcul de la question précédente, sa probabilité est $0{,}42.$
5.
   1. Avec la version électrique, un vélo de route coûte $25+15=40$ euros et un vélo tout terrain $35+15=50$ euros. La variable $X$ prend donc les valeurs $25,$ $35,$ $40$ et $50.$

      On calcule les probabilités en multipliant le long des chemins de l'arbre :

      – vélo de route non électrique : $0{,}4\times0{,}6=0{,}24$ ;

      – vélo tout terrain non électrique : $0{,}6\times0{,}3=0{,}18$ ;

      – vélo de route électrique : $0{,}4\times0{,}4=0{,}16$ ;

      – vélo tout terrain électrique : $0{,}42,$ d'après la question 4.

      On obtient le tableau suivant, présenté en colonnes.

      | $x$ | $p(X=x)$ |
      | :-: | :-: |
      | $25$ | $0{,}24$ |
      | $35$ | $0{,}18$ |
      | $40$ | $0{,}16$ |
      | $50$ | $0{,}42$ |

      *Vérification :* $0{,}24+0{,}18+0{,}16+0{,}42=1.$
   2. On applique la définition de l'espérance :

      $$\begin{array}{rcl}E(X)&=&25\times0{,}24+35\times0{,}18\\
      &&{}+40\times0{,}16+50\times0{,}42\\
      &=&6+6{,}3+6{,}4+21\\
      &=&39{,}7.\end{array}$$

      **Interprétation :** sur un grand nombre de clients, le prix moyen d'une location à la journée est de $39{,}70$ euros.
6.
   1. Le choix d'un client est une épreuve à deux issues. Le succès est « le client loue un vélo électrique », de probabilité $0{,}58.$ On répète $30$ fois cette épreuve, et le choix est assimilé à un tirage avec remise : les épreuves sont identiques et indépendantes. La variable $Y$ compte le nombre de succès.

      Donc $Y$ suit la loi binomiale de paramètres $n=30$ et $p=0{,}58.$
   2. On cherche $p(Y=20)$ :

      $$p(Y=20)=\dbinom{30}{20}\times0{,}58^{20}\times0{,}42^{10}$$

      À la calculatrice, $p(Y=20)\approx0{,}095.$
   3. On cherche $p(Y\geqslant15).$ L'évènement contraire est $Y\leqslant14,$ donc :

      $$p(Y\geqslant15)=1-p(Y\leqslant14)$$

      À la calculatrice, $p(Y\geqslant15)\approx0{,}858.$
