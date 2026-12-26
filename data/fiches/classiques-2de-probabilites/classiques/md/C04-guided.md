Ce problème, inspiré d'une émission de télévision américaine, a été posé en 1975 par le statisticien Steve Selvin. Il est célèbre depuis 1990.

Il y a trois portes. Une voiture est placée au hasard derrière l'une d'elles, et une chèvre derrière chacune des deux autres. On choisit la porte 1. L'animateur sait où est la voiture. Il ouvre une autre porte et montre une chèvre ; s'il a le choix entre deux portes, il en prend une au hasard. Il propose alors de garder la porte 1 ou de changer pour l'autre porte fermée. On gagne si la voiture est derrière la porte finalement choisie.

A-t-on intérêt à changer ?

1. Raisonner avant l'ouverture. On décide à l'avance de toujours garder, ou de toujours changer.
   a. Quelle est la probabilité que la voiture soit derrière la porte 1 ? En déduire la probabilité de gagner en gardant.
   b. On suppose que la voiture n'est pas derrière la porte 1. Expliquer pourquoi on gagne à coup sûr en changeant. En déduire la probabilité de gagner en changeant.
2. Raisonner après l'ouverture. On note $V_1$, $V_2$ et $V_3$ les évènements « la voiture est derrière la porte 1 (2, 3) », et $O_2$ et $O_3$ les évènements « l'animateur ouvre la porte 2 (3) ».
   a. Représenter la situation par un arbre pondéré.
   b. Calculer $P(V_1\cap O_3)$ et $P(V_2\cap O_3)$. Chaque chemin de l'arbre est une issue : en additionnant les probabilités des chemins qui réalisent $O_3$, calculer $P(O_3)$.
   c. L'animateur a ouvert la porte 3. Calculer $P_{O_3}(V_1)$ et $P_{O_3}(V_2)$. Que faut-il faire ?
3. Une simulation. La fonction `partie(changer)` simule une partie et renvoie ~1~ si on gagne, ~0~ sinon. On change de porte si `changer` vaut `True`. L'instruction `randint(1, 3)` renvoie un entier au hasard entre ~1~ et ~3~.
   a. Compléter les pointillés. Pour le dernier, on remarquera que les numéros des portes 2 et 3 ont pour somme ~5~.

      ```python
      from random import randint

      def partie(changer):
          voiture = randint(1, 3)
          choix = 1
          if voiture == 1:
              ouverte = randint(2, 3)
          if voiture == 2:
              ouverte = .........
          if voiture == 3:
              ouverte = .........
          if changer:
              choix = .........
          if choix == voiture:
              return 1
          return 0
      ```

   b. On a simulé ~10000~ parties en gardant, puis ~10000~ parties en changeant. Les fréquences de parties gagnées sont ~0.3329~ et ~0.669~. Est-ce cohérent avec les questions précédentes ?
4. L'animateur distrait. Il ne sait plus où est la voiture. Il ouvre au hasard l'une des portes 2 et 3. On note $C$ l'évènement « il montre une chèvre ».
   a. Représenter cette situation par un arbre pondéré, avec $V_1$, $V_2$, $V_3$, puis $C$ et $\overline{C}$.
   b. Calculer $P(V_1\cap C)$ et $P(C)$.
   c. Par chance, il montre une chèvre. Calculer $P_C(V_1)$. A-t-on intérêt à changer ?
   d. Dans les deux cas, on voit une porte ouverte et une chèvre. Pourquoi la probabilité n'est-elle pas la même ?
5. Plus de portes. L'animateur sait de nouveau où est la voiture. On choisit une porte, il en ouvre d'autres, toutes avec une chèvre, et n'en laisse qu'une seule fermée en plus de la nôtre.
   a. Il y a ~100~ portes et il en ouvre ~98~. Calculer la probabilité de gagner en gardant, puis en changeant.
   b. Donner ces deux probabilités avec ~n~ portes, où ~n>=3~.
