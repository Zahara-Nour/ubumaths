L'idée : les deux joueurs choisissent sans se concerter. On peut donc multiplier la probabilité du geste de Léa par celle du geste de Max.

1.
   a. On écrit le résultat de la manche dans un tableau, les gestes de Léa en lignes et ceux de Max en colonnes :

      | Léa / Max | pierre | feuille | ciseaux |
      | --- | --- | --- | --- |
      | pierre | égalité | Max | Léa |
      | feuille | Léa | égalité | Max |
      | ciseaux | Max | Léa | égalité |

      Les choix sont indépendants : chacune des ~9~ issues a la probabilité $\dfrac{1}{3}\times\dfrac{1}{3}=\dfrac{1}{9}$. Léa gagne dans ~3~ cases, et il y a égalité dans ~3~ cases. **Léa gagne avec la probabilité $\dfrac{3}{9}=\dfrac{1}{3}$, et il y a égalité avec la probabilité $\dfrac{1}{3}$.**

   b. On a $P(F)=\dfrac{1}{3}$ et $P(G)=\dfrac{1}{3}$. L'évènement $F\cap G$ correspond à une seule case, feuille contre pierre : $P(F\cap G)=\dfrac{1}{9}$. Or :

      $$P(F)\times P(G)=\dfrac{1}{3}\times\dfrac{1}{3}=\dfrac{1}{9}$$

      C'est la même valeur. **Les évènements ~F~ et ~G~ sont indépendants.** Face à un joueur qui joue au hasard, jouer feuille ne change pas les chances de Léa.

2.
   a. L'arbre montre d'abord le geste de Léa, puis celui de Max (Pi : pierre, Fe : feuille, Ci : ciseaux) :

      ```probtree
      Pi:1/3
        Pi:1/2
        Fe:1/4
        Ci:1/4
      Fe:1/3
        Pi:1/2
        Fe:1/4
        Ci:1/4
      Ci:1/3
        Pi:1/2
        Fe:1/4
        Ci:1/4
      ```

      Léa gagne par trois chemins : pierre contre ciseaux, feuille contre pierre, ciseaux contre feuille. On additionne leurs probabilités :

      $$\begin{align*} P(G) &= \dfrac{1}{3}\times\dfrac{1}{4}+\dfrac{1}{3}\times\dfrac{1}{2}+\dfrac{1}{3}\times\dfrac{1}{4} \\ &= \dfrac{1}{12}+\dfrac{2}{12}+\dfrac{1}{12} \\ &= \dfrac{1}{3} \end{align*}$$

      **On a encore $P(G)=\dfrac{1}{3}$.** Tant que Léa joue au hasard, l'habitude de Max ne lui rapporte rien.

   b. Si Léa joue feuille, elle gagne quand Max joue pierre : $P_F(G)=\dfrac{1}{2}$. Cette probabilité est différente de $P(G)=\dfrac{1}{3}$. **Les évènements ~F~ et ~G~ ne sont plus indépendants**, même si les choix des deux joueurs le sont toujours.
   c. Si Léa joue feuille, elle gagne avec la probabilité $\dfrac{1}{2}$. Si elle joue pierre ou ciseaux, elle gagne avec la probabilité $\dfrac{1}{4}$. **Il faut lui conseiller de toujours jouer feuille** : elle gagne alors, en moyenne, une manche sur deux, tant que Max garde son habitude.

3. À chaque manche, Léa gagne avec la probabilité $\dfrac{1}{3}$ et ne gagne pas avec la probabilité $\dfrac{2}{3}$. Les manches sont indépendantes : on multiplie le long des chemins.
   a. Le contraire de « gagner au moins une manche » est « n'en gagner aucune ». On calcule :

      $$1-\left(\dfrac{2}{3}\right)^3=1-\dfrac{8}{27}=\dfrac{19}{27}$$

      **Léa gagne au moins une manche avec la probabilité $\dfrac{19}{27}\approx0.704$**, soit environ ~70~ fois sur ~100~.

   b. La manche non gagnée est la première, la deuxième ou la troisième : cela fait trois chemins de même probabilité.

      $$\begin{align*} \dfrac{1}{3}\times\dfrac{1}{3}\times\dfrac{2}{3} &= \dfrac{2}{27} \\ 3\times\dfrac{2}{27} &= \dfrac{6}{27}=\dfrac{2}{9} \end{align*}$$

      **Léa gagne exactement deux manches avec la probabilité $\dfrac{2}{9}$**, soit environ ~22~ fois sur ~100~.

4.
   a. Il y a ~5*5=25~ issues. Les choix sont indépendants : chaque issue a la probabilité $\dfrac{1}{5}\times\dfrac{1}{5}=\dfrac{1}{25}$.

      Les deux gestes sont les mêmes dans ~5~ issues. **Il y a égalité avec la probabilité $\dfrac{5}{25}=\dfrac{1}{5}$.**

      Chacun des ~5~ gestes de Léa bat ~2~ gestes de Max : cela fait ~5*2=10~ issues. **Léa gagne avec la probabilité $\dfrac{10}{25}=\dfrac{2}{5}$.**

   b. Les manches sont indépendantes. On multiplie le long du chemin :

      $$\begin{align*} \left(\dfrac{1}{3}\right)^4 &= \dfrac{1}{81} \\ \left(\dfrac{1}{5}\right)^4 &= \dfrac{1}{625} \end{align*}$$

      **La probabilité de quatre égalités de suite est $\dfrac{1}{81}$ avec trois gestes, et $\dfrac{1}{625}$ avec cinq gestes.**

   c. **Ajouter deux gestes rend les égalités plus rares** : une manche sur cinq en moyenne, au lieu d'une sur trois. On rejoue donc moins souvent. Max gagne avec la probabilité $1-\dfrac{1}{5}-\dfrac{2}{5}=\dfrac{2}{5}$, la même que Léa. **Le jeu reste équitable.**
