Cette énigme a été popularisée par Martin Gardner en 1959. On choisit au hasard une famille de deux enfants. On note F pour une fille et G pour un garçon, en commençant par l'aîné : FG signifie que l'aîné est une fille et le cadet un garçon.

**Le modèle.** On suppose que FF, FG, GF et GG sont équiprobables. C'est une hypothèse simple : en réalité, il naît un peu plus de garçons que de filles.

On considère les évènements :

- $D$ : « la famille a deux filles » ;
- $A$ : « l'aîné est une fille » ;
- $M$ : « la famille a au moins une fille ».

1. Trois probabilités.
   a. Calculer $P(D)$.
   b. On apprend que l'aîné est une fille. Quelles familles reste-t-il ? En déduire $P_A(D)$.
   c. On apprend seulement qu'il y a au moins une fille. Calculer $P(M)$, puis $P_M(D)$.
2. Avec des effectifs. On imagine ~400~ familles, ~100~ de chaque type.
   a. Recopier et compléter le tableau par des nombres de familles.

      | | FF | FG | GF | GG | Total |
      | --- | --- | --- | --- | --- | --- |
      | L'aîné est une fille | | | | | |
      | Au moins une fille | | | | | |

   b. Retrouver $P_A(D)$ et $P_M(D)$.
   c. Expliquer pourquoi ces deux probabilités sont différentes.
3. Une autre façon d'apprendre l'information. On sonne chez une famille choisie au hasard. L'un des deux enfants, choisi au hasard, ouvre la porte. On note $O$ l'évènement « une fille ouvre ».
   a. Parmi les ~400~ familles de la question 2), dans combien une fille ouvre-t-elle, en moyenne ? On cherchera d'abord ce nombre pour chacun des quatre types.
   b. En déduire $P_O(D)$.
   c. Quand une fille ouvre, on sait qu'il y a au moins une fille. Pourquoi ne trouve-t-on pas $P_M(D)$ ?
4. Une simulation. L'instruction `randint(0, 1)` renvoie ~0~ ou ~1~ au hasard ; ici, ~1~ représente une fille. La fonction `frequence(n)` simule ~n~ familles. Parmi celles qui ont au moins une fille, elle renvoie la fréquence de celles qui en ont deux.
   a. Compléter les pointillés.

      ```python
      from random import randint

      def frequence(n):
          une = 0
          deux = 0
          for k in range(n):
              aine = randint(0, 1)
              cadet = randint(0, 1)
              if .........:
                  une = une + 1
                  if .........:
                      deux = deux + 1
          return .........
      ```

   b. De quel nombre le résultat de `frequence(10000)` devrait-il être proche ?
5. Le jour de naissance. On demande à la famille : « Avez-vous au moins une fille née un mardi ? » Elle répond oui. Pour chaque enfant, on suppose que les ~14~ possibilités (fille ou garçon, et jour de la semaine) sont équiprobables. On suppose aussi que tous les couples de possibilités (aîné, cadet) sont équiprobables.
   a. Combien y a-t-il de couples en tout ?
   b. Montrer que ~27~ couples contiennent au moins une fille née un mardi. On pourra imaginer un tableau de ~14~ lignes et ~14~ colonnes.
   c. Parmi ces ~27~ couples, combien sont formés de deux filles ?
   d. En déduire la probabilité que la famille ait deux filles. La comparer à $P_A(D)$ et à $P_M(D)$, puis commenter.
