L'idée est de regarder quelles familles restent possibles après chaque information, puis de compter parmi elles.

1. Les quatre types de familles sont supposés équiprobables.

   - Un seul type a deux filles, FF : **$P(D)=\dfrac{1}{4}$**.
   - Si l'aîné est une fille, il reste FF et FG : **$P_A(D)=\dfrac{1}{2}$**.
   - S'il y a au moins une fille, il reste FF, FG et GF : **$P_M(D)=\dfrac{1}{3}$**.

   Avec ~400~ familles, on obtient ces effectifs :

   | | FF | FG | GF | GG | Total |
   | --- | --- | --- | --- | --- | --- |
   | L'aîné est une fille | $100$ | $100$ | $0$ | $0$ | $200$ |
   | Au moins une fille | $100$ | $100$ | $100$ | $0$ | $300$ |

   On retrouve $P_A(D)=\dfrac{100}{200}=\dfrac{1}{2}$ et $P_M(D)=\dfrac{100}{300}=\dfrac{1}{3}$.

   **Les deux informations ne gardent pas les mêmes familles** : la première élimine les familles GF, la seconde les garde.

2. On note $O$ l'évènement « une fille ouvre ». On reprend les ~400~ familles. Dans une famille FF, une fille ouvre toujours. Dans une famille FG ou GF, une fille ouvre en moyenne une fois sur deux.

   | | FF | FG | GF | GG | Total |
   | --- | --- | --- | --- | --- | --- |
   | Une fille ouvre | $100$ | $50$ | $50$ | $0$ | $200$ |

   Parmi ces ~200~ familles, ~100~ ont deux filles : **$P_O(D)=\dfrac{100}{200}=\dfrac{1}{2}$**.

   Ce n'est pas $P_M(D)$, car une famille FG ou GF n'envoie une fille ouvrir qu'une fois sur deux. La moitié de ces familles disparaît du total, alors que toutes les familles FF restent. **La probabilité dépend de la façon dont on a appris l'information.**

3. On représente une fille par ~1~ et un garçon par ~0~. On compte les familles qui ont au moins une fille et, parmi elles, celles qui en ont deux.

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

   On divise par le nombre de familles qui ont au moins une fille, et non par ~n~. Le résultat devrait être **proche de $P_M(D)=\dfrac{1}{3}$**. Par exemple, un appel de `frequence(10000)` a renvoyé environ ~0.338~.
