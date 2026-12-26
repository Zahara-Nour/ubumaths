On compte d'abord les cas où tous les jours sont différents : c'est bien plus simple que de compter les coïncidences.

1. On numérote les personnes de ~1~ à ~n~. Une issue est le ~n~-uplet de leurs jours d'anniversaire : ~365~ choix pour chacune, donc $365^n$ issues d'après le principe multiplicatif, équiprobables d'après le modèle.

   L'événement contraire est « tous les jours sont différents ». Il est formé des ~n~-uplets d'éléments **distincts** : ~365~ choix pour la première personne, ~364~ pour la deuxième, …, ~365-n+1~ pour la dernière. Donc, pour $2\leqslant n\leqslant365$ :

   $$p(n)=1-\dfrac{365\times364\times\ldots\times(365-n+1)}{365^n}$$

   Pour $n\geqslant366$, il y a plus de personnes que de jours : les jours ne peuvent pas être tous différents, donc **$p(n)=1$**.

   On a $p(1)=0$. Quand une personne arrive dans un groupe de ~n~ personnes dont les jours sont tous différents, il lui reste ~365-n~ jours libres. Donc, pour ~n~ de ~1~ à ~365~ :

   $$1-p(n+1)=(1-p(n))\times\dfrac{365-n}{365}$$

   Le nombre $1-p(n)$ est strictement positif, et on le multiplie par un nombre strictement inférieur à ~1~. Donc $1-p(n+1)<1-p(n)$ : **$p(n)$ augmente strictement quand ~n~ va de ~1~ à ~366~**.

2. La variable `q` contient $1-p(n)$, que l'on calcule de proche en proche avec la relation précédente :

   ```python
   def seuil(s):
       n = 1
       q = 1
       while 1 - q <= s:
           q = q * (365 - n) / 365
           n = n + 1
       return n
   ```

   Les appels `seuil(0.5)`, `seuil(0.9)` et `seuil(0.99)` renvoient `23`, `41` et `57`. **Il suffit de ~23~ personnes** pour dépasser une chance sur deux : $p(22)\approx0.476$ et $p(23)\approx0.507$. La plupart des gens répondent un nombre bien plus grand.

3. Une personne donnée a un jour différent du vôtre avec la probabilité $\dfrac{364}{365}$. Les jours sont indépendants. Avec ~22~ autres personnes, la probabilité cherchée est donc :

   $$1-\left(\dfrac{364}{365}\right)^{22}\approx0.059$$

   Avec ~m~ autres personnes, on veut $\left(\dfrac{364}{365}\right)^m<\dfrac{1}{2}$. Comme $\ln\left(\dfrac{364}{365}\right)$ est négatif, cela équivaut à :

   $$m>\dfrac{\ln(2)}{\ln\left(\frac{365}{364}\right)}\approx252.7$$

   **Il faut au moins ~253~ autres personnes.** Or, avec ~23~ personnes, le nombre de paires est :

   $$\dbinom{23}{2}=\dfrac{23\times22}{2}=253$$

   C'est le même nombre. On pense spontanément à « quelqu'un a le même jour que **moi** », soit ~22~ comparaisons seulement. La question posée porte sur **toutes** les paires, soit ~253~ comparaisons. Elles ne sont pas toutes indépendantes : c'est une explication, pas une preuve.

4.
   a. La fonction $x\mapsto\mathrm{e}^{-x}$ est convexe, car sa dérivée seconde $x\mapsto\mathrm{e}^{-x}$ est positive. Sa courbe est donc au-dessus de sa tangente en ~0~, d'équation ~y=1-x~. **Donc $\mathrm{e}^{-x}\geqslant1-x$ pour tout réel ~x~.**

      Comme à la question 1), la probabilité ~q~ que les ~n~ codes soient tous différents est :

      $$q=1\times\left(1-\dfrac{1}{N}\right)\times\ldots\times\left(1-\dfrac{n-1}{N}\right)$$

      Ces facteurs sont positifs, car $n\leqslant N$, et chaque facteur $1-\dfrac{k}{N}$ est inférieur ou égal à $\mathrm{e}^{-\frac{k}{N}}$. On multiplie ces inégalités, et les exposants s'ajoutent. Comme $1+2+\ldots+(n-1)=\dfrac{n(n-1)}{2}$, on obtient :

      $$q\leqslant\mathrm{e}^{-\frac{n(n-1)}{2N}}$$

   b. Si $n(n-1)>2N\ln(2)$, alors $\dfrac{n(n-1)}{2N}>\ln(2)$, donc $q<\mathrm{e}^{-\ln(2)}=\dfrac{1}{2}$. **La probabilité $1-q$ d'un doublon est alors supérieure à $\dfrac{1}{2}$.** Le produit $n(n-1)$ augmente avec ~n~ : on cherche le premier entier qui dépasse $2N\ln(2)$.

      **Codes à ~4~ chiffres.** On a $20\,000\ln(2)\approx13\,862.9$. Or $118\times117=13\,806$ et $119\times118=14\,042$ : **le plus petit entier est ~119~**.

      **Codes à ~6~ chiffres.** On a $2\,000\,000\ln(2)\approx1\,386\,294.4$. Or $1\,177\times1\,176=1\,384\,152$ et $1\,178\times1\,177=1\,386\,506$ : **le plus petit entier est $1\,178$**.

      Un code à ~6~ chiffres tiré au hasard ne suffit donc pas pour distinguer $1\,178$ clients, alors qu'il existe un million de codes. Il faut vérifier que le code n'a pas déjà servi, ou prendre des codes beaucoup plus longs.
