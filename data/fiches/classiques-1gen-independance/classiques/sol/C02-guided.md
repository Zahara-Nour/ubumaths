L'idée : les deux joueurs choisissent sans se concerter. On peut donc multiplier la probabilité du geste de Léa par celle du geste de Max.

1.
   a. On compare les gestes deux à deux :

      | Léa / Max | pierre | feuille | ciseaux |
      | --- | --- | --- | --- |
      | pierre | égalité | Max | Léa |
      | feuille | Léa | égalité | Max |
      | ciseaux | Max | Léa | égalité |

      Les choix sont indépendants : chaque issue a la probabilité $\dfrac{1}{3}\times\dfrac{1}{3}=\dfrac{1}{9}$. **Les ~9~ issues sont équiprobables.**

   b. Léa gagne dans ~3~ cases du tableau, et il y a égalité dans ~3~ cases. **Donc $P(G)=\dfrac{3}{9}=\dfrac{1}{3}$ et $P(N)=\dfrac{3}{9}=\dfrac{1}{3}$.** Max gagne aussi dans ~3~ cases, avec la probabilité $\dfrac{1}{3}$. **Le jeu est équitable** : les deux joueurs ont les mêmes chances.
   c. Léa joue feuille avec la probabilité $P(F)=\dfrac{1}{3}$. L'évènement $F\cap G$ correspond à une seule case, feuille contre pierre : $P(F\cap G)=\dfrac{1}{9}$. On compare au produit :

      $$P(F)\times P(G)=\dfrac{1}{3}\times\dfrac{1}{3}=\dfrac{1}{9}$$

      C'est la même valeur. **Les évènements ~F~ et ~G~ sont indépendants.** Face à un joueur qui joue au hasard, jouer feuille ne change pas les chances de Léa.

2.
   a. Les choix sont toujours indépendants : quel que soit le geste de Léa, les probabilités des gestes de Max sont les mêmes. On abrège les gestes : Pi, Fe, Ci.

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

   b. Léa gagne par trois chemins : pierre contre ciseaux, feuille contre pierre, ciseaux contre feuille. On multiplie le long de chaque chemin, puis on additionne :

      $$\begin{align*} P(G) &= \dfrac{1}{3}\times\dfrac{1}{4}+\dfrac{1}{3}\times\dfrac{1}{2}+\dfrac{1}{3}\times\dfrac{1}{4} \\ &= \dfrac{1}{12}+\dfrac{2}{12}+\dfrac{1}{12} \\ &= \dfrac{1}{3} \end{align*}$$

      **On a encore $P(G)=\dfrac{1}{3}$.** Tant que Léa joue au hasard, l'habitude de Max ne lui rapporte rien.

   c. Si Léa joue feuille, elle gagne quand Max joue pierre. **Donc $P_F(G)=\dfrac{1}{2}$.** Or $P(G)=\dfrac{1}{3}$ : ces probabilités sont différentes. **Les évènements ~F~ et ~G~ ne sont plus indépendants.**

      Si Léa joue pierre, elle gagne avec la probabilité $\dfrac{1}{4}$ ; si elle joue ciseaux, aussi. **Léa doit donc toujours jouer feuille** : elle gagne alors, en moyenne, une manche sur deux. Du moins tant que Max ne change pas d'habitude !

      Les **choix** des deux joueurs restent indépendants. Ce sont les évènements « jouer feuille » et « gagner » qui ne le sont plus.

3.
   a. À chaque manche, Léa gagne avec la probabilité $\dfrac{1}{3}$ et ne gagne pas avec la probabilité $\dfrac{2}{3}$. Les manches sont indépendantes : ces probabilités sont les mêmes à chaque niveau.

      ```probtree
      G:1/3
        G:1/3
          G:1/3
          \overline{G}:2/3
        \overline{G}:2/3
          G:1/3
          \overline{G}:2/3
      \overline{G}:2/3
        G:1/3
          G:1/3
          \overline{G}:2/3
        \overline{G}:2/3
          G:1/3
          \overline{G}:2/3
      ```

   b. Un seul chemin donne trois victoires. **Léa gagne les trois manches avec la probabilité $\left(\dfrac{1}{3}\right)^3=\dfrac{1}{27}$.**

      Le contraire de « gagner au moins une manche » est « n'en gagner aucune ». Cet évènement a la probabilité $\left(\dfrac{2}{3}\right)^3=\dfrac{8}{27}$. On calcule :

      $$1-\dfrac{8}{27}=\dfrac{19}{27}\approx0.704$$

      **Léa gagne au moins une manche avec la probabilité $\dfrac{19}{27}$**, soit environ ~70~ fois sur ~100~.

   c. Trois chemins donnent exactement deux victoires : la manche non gagnée est la première, la deuxième ou la troisième. Chacun a la même probabilité :

      $$\begin{align*} \dfrac{1}{3}\times\dfrac{1}{3}\times\dfrac{2}{3} &= \dfrac{2}{27} \\ 3\times\dfrac{2}{27} &= \dfrac{6}{27}=\dfrac{2}{9} \end{align*}$$

      **Léa gagne exactement deux manches avec la probabilité $\dfrac{2}{9}$**, soit environ ~22~ fois sur ~100~.

4.
   a. Il n'y a pas égalité avec la probabilité $P(\overline{N})=1-\dfrac{1}{3}=\dfrac{2}{3}$. Quand Léa gagne, il n'y a pas égalité, donc $P(\overline{N}\cap G)=P(G)=\dfrac{1}{3}$. On obtient :

      $$\begin{align*} P_{\overline{N}}(G) &= \dfrac{P(\overline{N}\cap G)}{P(\overline{N})} \\ &= \dfrac{1}{3}\div\dfrac{2}{3} \\ &= \dfrac{1}{2} \end{align*}$$

      **On a $P_{\overline{N}}(G)=\dfrac{1}{2}$** : quand une manche a un gagnant, c'est Léa une fois sur deux. En rejouant les égalités, on obtient un jeu aussi équitable qu'un pile ou face.

   b. Les manches sont indépendantes. On multiplie le long du chemin :

      $$\left(\dfrac{1}{3}\right)^4=\dfrac{1}{81}\approx0.012$$

      **La probabilité d'avoir quatre égalités de suite est $\dfrac{1}{81}$.** C'est rare : cela arrive un peu plus d'une fois sur ~100~.
