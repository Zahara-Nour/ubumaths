L'idée est de regarder quelles familles restent possibles après chaque information, puis de compter parmi elles.

1.
   a. Les quatre types de familles sont supposés équiprobables, et un seul convient : FF. **$P(D)=\dfrac{1}{4}$.**
   b. Il reste les familles **FF et FG**, toujours équiprobables. Une sur deux a deux filles : **$P_A(D)=\dfrac{1}{2}$**.
   c. Trois types sur quatre ont au moins une fille, FF, FG et GF : **$P(M)=\dfrac{3}{4}$**. Parmi ces trois types équiprobables, un seul a deux filles : **$P_M(D)=\dfrac{1}{3}$**.

      On peut aussi utiliser la définition. Une famille de deux filles a au moins une fille, donc $P(M\cap D)=P(D)$ :

      $$P_M(D)=\dfrac{P(M\cap D)}{P(M)}=\dfrac{1}{4}\div\dfrac{3}{4}=\dfrac{1}{3}$$

2.
   a. On compte les familles de chaque type.

      | | FF | FG | GF | GG | Total |
      | --- | --- | --- | --- | --- | --- |
      | L'aîné est une fille | $100$ | $100$ | $0$ | $0$ | $200$ |
      | Au moins une fille | $100$ | $100$ | $100$ | $0$ | $300$ |

   b. Dans chaque ligne, ~100~ familles ont deux filles :

      $$P_A(D)=\dfrac{100}{200}=\dfrac{1}{2}$$

      $$P_M(D)=\dfrac{100}{300}=\dfrac{1}{3}$$

   c. **Les deux informations ne gardent pas les mêmes familles.** Savoir que l'aîné est une fille élimine les familles GF. Savoir qu'il y a au moins une fille les garde. Le nombre de familles à deux filles est le même, mais il est comparé à un total plus grand.

3.
   a. Dans une famille FF, une fille ouvre toujours. Dans une famille FG ou GF, une fille ouvre en moyenne une fois sur deux. Dans une famille GG, jamais.

      | | FF | FG | GF | GG | Total |
      | --- | --- | --- | --- | --- | --- |
      | Une fille ouvre | $100$ | $50$ | $50$ | $0$ | $200$ |

      **Une fille ouvre dans ~200~ familles, en moyenne.**

   b. Parmi ces ~200~ familles, ~100~ ont deux filles : **$P_O(D)=\dfrac{100}{200}=\dfrac{1}{2}$**, et non $\dfrac{1}{3}$.
   c. Une famille FG ou GF a bien au moins une fille, mais elle n'envoie une fille ouvrir qu'une fois sur deux. La moitié de ces familles disparaît donc du total, alors que toutes les familles FF restent. **La probabilité dépend de la façon dont on a appris l'information, et pas seulement de l'information.**

4.
   a. Il y a au moins une fille si la somme vaut au moins ~1~, et deux filles si elle vaut ~2~. On divise par le nombre de familles qui ont au moins une fille, et non par ~n~.

      ```python
      from random import randint

      def frequence(n):
          une = 0
          deux = 0
          for k in range(n):
              aine = randint(0, 1)
              cadet = randint(0, 1)
              if aine + cadet >= 1:
                  une = une + 1
                  if aine + cadet == 2:
                      deux = deux + 1
          return deux / une
      ```

   b. Le résultat devrait être **proche de $P_M(D)=\dfrac{1}{3}$**. Par exemple, un appel de `frequence(10000)` a renvoyé environ ~0.338~.

5.
   a. Il y a ~14*14=196~ couples.
   b. Dans le tableau, on place l'aîné en colonne et le cadet en ligne, les ~7~ possibilités « fille » d'abord. Les couples où l'aîné est une fille née un mardi forment une colonne de ~14~ cases. Ceux où le cadet est une fille née un mardi forment une ligne de ~14~ cases. La case commune à la colonne et à la ligne est comptée deux fois : **il y a ~14+14-1=27~ couples**.

      ```figure
      fenetre: -0.4 ; 14.4 ; -0.4 ; 15.4
      taille: petite
      grille: 1
      description: Un tableau de 14 colonnes et 14 lignes. Une colonne et une ligne sont coloriées. Un carré de 7 cases sur 7, en trait épais, correspond aux couples de deux filles. Il contient 7 cases de la colonne et 7 cases de la ligne, dont une commune.
      ---
      polygone(point(1, 0, visible=faux), point(2, 0, visible=faux), point(2, 14, visible=faux), point(1, 14, visible=faux), couleur="bleu", epaisseur=1, remplissage="bleu", opacite_fond=0.4)
      polygone(point(0, 12, visible=faux), point(14, 12, visible=faux), point(14, 13, visible=faux), point(0, 13, visible=faux), couleur="orange", epaisseur=1, remplissage="orange", opacite_fond=0.4)
      polygone(point(0, 0, visible=faux), point(14, 0, visible=faux), point(14, 14, visible=faux), point(0, 14, visible=faux), couleur="noir", epaisseur=1)
      polygone(point(0, 7, visible=faux), point(7, 7, visible=faux), point(7, 14, visible=faux), point(0, 14, visible=faux), couleur="noir", epaisseur=3)
      texte(3.5, 14.7, "aînée fille")
      texte(10.5, 14.7, "aîné garçon")
      ```

   c. Les couples de deux filles sont dans le carré en trait épais. Il contient ~7~ cases de la colonne et ~7~ cases de la ligne, dont une commune : **~7+7-1=13~ couples**.
   d. Les ~27~ couples sont équiprobables. La probabilité que la famille ait deux filles est :

      $$\dfrac{13}{27}\approx0.481$$

      **Elle est bien plus proche de $P_A(D)=\dfrac{1}{2}$ que de $P_M(D)=\dfrac{1}{3}$.** Une fille née un mardi, c'est rare : l'information désigne presque toujours un seul des deux enfants, comme « l'aîné est une fille ». L'autre enfant est alors une fille à peu près une fois sur deux.
