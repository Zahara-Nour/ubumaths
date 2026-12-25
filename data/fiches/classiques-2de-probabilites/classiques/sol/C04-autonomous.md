L'idée est que l'animateur ne choisit pas sa porte au hasard : il évite la voiture. La porte qu'il laisse fermée en dit donc plus que la nôtre.

1. **Avant l'ouverture.** La voiture est placée au hasard : on suppose les trois portes équiprobables. En gardant, on gagne si elle est derrière la porte 1 : la probabilité est $\dfrac{1}{3}$. Sinon, l'animateur ouvre l'autre porte à chèvre, et la porte restée fermée cache la voiture : on gagne en changeant. La probabilité est $1-\dfrac{1}{3}=\dfrac{2}{3}$. **On a intérêt à changer.**

   **Après l'ouverture de la porte 3.** On note $V_1$, $V_2$ et $V_3$ les évènements « la voiture est derrière la porte 1 (2, 3) », et $O_2$ et $O_3$ les évènements « l'animateur ouvre la porte 2 (3) ».

   ```probtree
   V_1:1/3
     O_2:1/2
     O_3:1/2
   V_2:1/3
     O_3:1
   V_3:1/3
     O_2:1
   ```

   Deux chemins réalisent $O_3$ :

   $$P(V_1\cap O_3)=\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$$

   $$P(V_2\cap O_3)=\dfrac{1}{3}\times1=\dfrac{1}{3}$$

   Donc $P(O_3)=\dfrac{1}{6}+\dfrac{1}{3}=\dfrac{1}{2}$, et :

   $$P_{O_3}(V_1)=\dfrac{1}{6}\div\dfrac{1}{2}=\dfrac{1}{3}$$

   $$P_{O_3}(V_2)=\dfrac{1}{3}\div\dfrac{1}{2}=\dfrac{2}{3}$$

   **On retrouve $\dfrac{1}{3}$ en gardant et $\dfrac{2}{3}$ en changeant.**

2. Si la voiture n'est pas derrière la porte 1, l'animateur n'a pas le choix. Si on change, on prend celle des portes 2 et 3 qui est restée fermée. Leurs numéros ont pour somme ~5~, donc son numéro est ~5~ moins celui de la porte ouverte.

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

   On simule un grand nombre de parties avec chaque stratégie, et on compare les fréquences de parties gagnées. Par exemple, avec ~10000~ parties, on a obtenu ~0.3329~ en gardant et ~0.669~ en changeant. **C'est cohérent avec $\dfrac{1}{3}$ et $\dfrac{2}{3}$.**

3. On note $C$ l'évènement « il montre une chèvre ». Si la voiture est derrière la porte 2 ou la porte 3, il a une chance sur deux de l'éviter.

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

   Trois chemins réalisent $C$ :

   $$P(C)=\dfrac{1}{3}+\dfrac{1}{6}+\dfrac{1}{6}=\dfrac{2}{3}$$

   $$P_C(V_1)=\dfrac{P(V_1\cap C)}{P(C)}=\dfrac{1}{3}\div\dfrac{2}{3}=\dfrac{1}{2}$$

   L'autre porte fermée cache aussi la voiture avec la probabilité $\dfrac{1}{2}$. **Garder ou changer, c'est pareil.**

   L'animateur qui sait montre toujours une chèvre : cela ne nous apprend rien sur la porte 1. L'animateur distrait montre parfois la voiture. S'il montre une chèvre, c'est plus probable quand la voiture est derrière la porte 1. **La façon dont l'information a été obtenue compte autant que l'information.**

4. En gardant, on gagne si le premier choix est bon : **la probabilité est $\dfrac{1}{100}$**. Sinon, l'animateur laisse fermée la porte de la voiture, et on gagne en changeant : **la probabilité est $1-\dfrac{1}{100}=\dfrac{99}{100}$**.

   Avec ~n~ portes, le même raisonnement donne **$\dfrac{1}{n}$ en gardant** et, en changeant :

   $$1-\dfrac{1}{n}=\dfrac{n-1}{n}$$

   **Plus il y a de portes, plus on a intérêt à changer.**
