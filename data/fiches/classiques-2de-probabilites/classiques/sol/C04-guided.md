L'idée est que l'animateur ne choisit pas sa porte au hasard : il évite la voiture. La porte qu'il laisse fermée en dit donc plus que la nôtre.

1.
   a. La voiture est placée au hasard : on suppose les trois portes équiprobables. Elle est derrière la porte 1 avec la probabilité $\dfrac{1}{3}$. En gardant, on gagne exactement dans ce cas : **la probabilité de gagner en gardant est $\dfrac{1}{3}$**.
   b. Si la voiture n'est pas derrière la porte 1, elle est derrière la porte 2 ou la porte 3. L'animateur ouvre celle des deux qui cache une chèvre. L'autre porte fermée cache donc la voiture, et on gagne à coup sûr en changeant.

      Cela arrive avec la probabilité $1-\dfrac{1}{3}=\dfrac{2}{3}$. Si la voiture est derrière la porte 1, on perd en changeant. **La probabilité de gagner en changeant est $\dfrac{2}{3}$.**

2.
   a. Si la voiture est derrière la porte 1, l'animateur a le choix. Sinon, il est obligé d'ouvrir l'autre porte à chèvre.

      ```probtree
      V_1:1/3
        O_2:1/2
        O_3:1/2
      V_2:1/3
        O_3:1
      V_3:1/3
        O_2:1
      ```

   b. On multiplie les probabilités le long des chemins :

      $$P(V_1\cap O_3)=\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$$

      $$P(V_2\cap O_3)=\dfrac{1}{3}\times1=\dfrac{1}{3}$$

      Ces deux chemins sont les seuls qui réalisent $O_3$ : **$P(O_3)=\dfrac{1}{6}+\dfrac{1}{3}=\dfrac{1}{2}$**.

   c. On utilise la définition d'une probabilité conditionnelle :

      $$P_{O_3}(V_1)=\dfrac{1}{6}\div\dfrac{1}{2}=\dfrac{1}{3}$$

      $$P_{O_3}(V_2)=\dfrac{1}{3}\div\dfrac{1}{2}=\dfrac{2}{3}$$

      La voiture est deux fois plus probablement derrière la porte 2. **Il faut changer.**

3.
   a. Si la voiture est derrière la porte 2, l'animateur ouvre la porte 3, et inversement. Si on change, on prend celle des portes 2 et 3 qui est restée fermée : son numéro est ~5~ moins celui de la porte ouverte.

      ```python
      from random import randint

      def partie(changer):
          voiture = randint(1, 3)
          choix = 1
          if voiture == 1:
              ouverte = randint(2, 3)
          if voiture == 2:
              ouverte = 3
          if voiture == 3:
              ouverte = 2
          if changer:
              choix = 5 - ouverte
          if choix == voiture:
              return 1
          return 0
      ```

   b. Quand le nombre de parties est grand, la fréquence est en général proche de la probabilité. Ici, ~0.3329~ est proche de $\dfrac{1}{3}$ et ~0.669~ est proche de $\dfrac{2}{3}$. **C'est cohérent.** Ce n'est pas une démonstration, mais cela permet d'écarter l'idée que les deux stratégies se valent.

4.
   a. Si la voiture est derrière la porte 1, il montre toujours une chèvre. Sinon, il a une chance sur deux d'ouvrir la porte de la voiture.

      ```probtree
      V_1:1/3
        C:1
      V_2:1/3
        C:1/2
        \overline{C}:1/2
      V_3:1/3
        C:1/2
        \overline{C}:1/2
      ```

   b. En suivant le premier chemin, **$P(V_1\cap C)=\dfrac{1}{3}\times1=\dfrac{1}{3}$**. Trois chemins réalisent $C$. Les deux autres ont chacun la probabilité $\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$ :

      $$P(C)=\dfrac{1}{3}+\dfrac{1}{6}+\dfrac{1}{6}=\dfrac{2}{3}$$

   c. On calcule :

      $$P_C(V_1)=\dfrac{P(V_1\cap C)}{P(C)}=\dfrac{1}{3}\div\dfrac{2}{3}=\dfrac{1}{2}$$

      La voiture est derrière l'une des deux portes fermées : l'autre porte la cache aussi avec la probabilité $\dfrac{1}{2}$. **Garder ou changer, c'est pareil.**

   d. L'animateur qui sait montre toujours une chèvre : cela ne nous apprend rien sur la porte 1, qui garde sa probabilité $\dfrac{1}{3}$. L'animateur distrait montre parfois la voiture. S'il montre une chèvre, c'est plus probable quand la voiture est derrière la porte 1. **Ce qui compte n'est pas seulement ce qu'on voit, mais la façon dont l'information a été obtenue.**

5.
   a. En gardant, on gagne si le premier choix est bon : **la probabilité est $\dfrac{1}{100}$**. Si le premier choix est mauvais, l'animateur laisse fermée la porte de la voiture, et on gagne en changeant : **la probabilité est $1-\dfrac{1}{100}=\dfrac{99}{100}$**.
   b. Le même raisonnement donne **$\dfrac{1}{n}$ en gardant** et, en changeant :

      $$1-\dfrac{1}{n}=\dfrac{n-1}{n}$$

      Pour ~n=3~, on retrouve $\dfrac{1}{3}$ et $\dfrac{2}{3}$. **Plus il y a de portes, plus on a intérêt à changer.**
