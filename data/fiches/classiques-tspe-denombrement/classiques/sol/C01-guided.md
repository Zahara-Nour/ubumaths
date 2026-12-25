On compte d'abord les cas où tous les jours sont différents : c'est bien plus simple que de compter les coïncidences.

1.
   a. Une issue est un **~n~-uplet** d'éléments de l'ensemble des ~365~ jours : l'ordre compte et les répétitions sont permises. Il y a ~365~ choix pour chaque personne. D'après le principe multiplicatif, il y a **$365^n$ issues**. Elles sont équiprobables d'après le modèle.
   b. On compte les ~n~-uplets d'éléments **distincts**. Il y a ~365~ choix pour la première personne, ~364~ pour la deuxième, et ainsi de suite jusqu'à la personne ~n~, pour laquelle ~n-1~ jours sont déjà pris : il reste $365-(n-1)=365-n+1$ choix. Il y a donc **$365\times364\times\ldots\times(365-n+1)$ issues** à jours tous différents.
   c. L'événement contraire de « au moins deux personnes ont le même jour » est « tous les jours sont différents ». Les issues sont équiprobables, donc sa probabilité est le quotient des deux nombres précédents. On en déduit :

      $$p(n)=1-\dfrac{365\times364\times\ldots\times(365-n+1)}{365^n}$$

2.
   a. Il n'y a que ~365~ jours. Avec ~366~ personnes ou plus, les jours ne peuvent pas être tous différents. L'événement est certain : **$p(n)=1$**.
   b. Le nombre $1-p(n)$ est la probabilité que les ~n~ jours soient tous différents. Pour $2\leqslant n\leqslant364$, passer de ~n~ à ~n+1~ ajoute au numérateur le facteur ~365-n~ et au dénominateur le facteur ~365~ :

      $$1-p(n+1)=(1-p(n))\times\dfrac{365-n}{365}$$

      La formule est encore vraie pour ~n=1~, car $1-p(1)=1$ et $1-p(2)=\dfrac{365\times364}{365^2}=\dfrac{364}{365}$. Elle est vraie pour ~n=365~, car les deux membres sont nuls.

      Pour ~n~ de ~1~ à ~365~, le nombre $1-p(n)$ est strictement positif et on le multiplie par un nombre strictement inférieur à ~1~ : on obtient un nombre strictement plus petit. Donc $1-p(n+1)<1-p(n)$, c'est-à-dire **$p(n+1)>p(n)$**.
   c. On applique la relation de la question 2) b), avant d'augmenter ~n~ :

      ```python
      def seuil(s):
          n = 1
          q = 1
          while 1 - q <= s:
              q = q * (365 - n) / 365
              n = n + 1
          return n
      ```

      Le programme renvoie `23`, `41` et `57`. Comme les probabilités augmentent, ce sont bien les seuils cherchés.
   d. **Il suffit de ~23~ personnes.** En effet, $p(22)\approx0.476$ et $p(23)\approx0.507$. La plupart des gens répondent un nombre bien plus grand. Avec ~30~ personnes, on a déjà $p(30)\approx0.706$ ; avec ~57~ personnes, $p(57)\approx0.990$.

3.
   a. Une personne donnée a un jour différent du vôtre avec la probabilité $\dfrac{364}{365}$. Les jours sont indépendants, donc les ~22~ personnes ont toutes un jour différent du vôtre avec la probabilité $\left(\dfrac{364}{365}\right)^{22}$. La probabilité cherchée est :

      $$1-\left(\dfrac{364}{365}\right)^{22}\approx0.059$$

      **Il y a environ ~6~ chances sur ~100~** : c'est bien moins que $p(23)$.
   b. Avec ~m~ autres personnes, on veut $1-\left(\dfrac{364}{365}\right)^m>\dfrac{1}{2}$. La fonction $\ln$ est strictement croissante et $\ln\left(\dfrac{364}{365}\right)$ est négatif :

      $$\begin{align*} \left(\dfrac{364}{365}\right)^m<\dfrac{1}{2} &\iff m\ln\left(\dfrac{364}{365}\right)<-\ln(2) \\ &\iff m>\dfrac{\ln(2)}{\ln\left(\frac{365}{364}\right)} \end{align*}$$

      Ce quotient vaut environ ~252.7~. **Il faut au moins ~253~ autres personnes.**
   c. Une paire est une combinaison de ~2~ personnes parmi ~23~ :

      $$\dbinom{23}{2}=\dfrac{23\times22}{2}=253$$

      **Il y a ~253~ paires.** On pense spontanément à « quelqu'un a le même jour que **moi** », ce qui ne fait que ~22~ comparaisons. Or la question porte sur **toutes** les paires : ~253~ comparaisons, autant que dans la question 3) b). Ces comparaisons ne sont pas toutes indépendantes : c'est une explication, pas une preuve.

4.
   a. La fonction $x\mapsto\mathrm{e}^{-x}$ est dérivable deux fois, et sa dérivée seconde $x\mapsto\mathrm{e}^{-x}$ est positive : elle est convexe. Sa courbe est donc au-dessus de toutes ses tangentes. En ~0~, elle vaut ~1~ et sa dérivée $x\mapsto-\mathrm{e}^{-x}$ vaut ~-1~ : la tangente a pour équation ~y=1-x~. **Donc $\mathrm{e}^{-x}\geqslant1-x$ pour tout réel ~x~.**
   b. On divise chacun des ~n~ facteurs du numérateur par ~365~ :

      $$1-p(n)=1\times\left(1-\dfrac{1}{365}\right)\times\ldots\times\left(1-\dfrac{n-1}{365}\right)$$

      Tous ces facteurs sont positifs, car $n\leqslant365$. D'après la question 4) a), chaque facteur $1-\dfrac{k}{365}$ est inférieur ou égal à $\mathrm{e}^{-\frac{k}{365}}$. En multipliant ces inégalités entre nombres positifs, on ajoute les exposants :

      $$1-p(n)\leqslant\mathrm{e}^{-\frac{1+2+\ldots+(n-1)}{365}}$$

      Or $1+2+\ldots+(n-1)=\dfrac{n(n-1)}{2}$, ce qui donne **l'inégalité demandée**.
   c. Pour ~n=23~, $\dfrac{n(n-1)}{2}=253$. On calcule $\dfrac{253}{365}=0.6931506\ldots$, donc $\dfrac{253}{365}>0.69315>\ln(2)$. La fonction exponentielle est strictement croissante :

      $$1-p(23)\leqslant\mathrm{e}^{-\frac{253}{365}}<\mathrm{e}^{-\ln(2)}=\dfrac{1}{2}$$

      **Donc $p(23)>\dfrac{1}{2}$**, de justesse.

5.
   a. On remplace les ~365~ jours par les ~N~ codes : les raisonnements des questions 1) et 4) ne changent pas. La probabilité ~q~ que les ~n~ codes soient tous différents vérifie :

      $$q\leqslant\mathrm{e}^{-\frac{n(n-1)}{2N}}$$

      Si $n(n-1)>2N\ln(2)$, alors $\dfrac{n(n-1)}{2N}>\ln(2)$, donc $q<\mathrm{e}^{-\ln(2)}=\dfrac{1}{2}$. **La probabilité que deux clients au moins aient le même code est $1-q$, supérieure à $\dfrac{1}{2}$.**
   b. On a $2N\ln(2)=20\,000\ln(2)\approx13\,862.9$. Le produit $n(n-1)$ augmente avec ~n~. Or $118\times117=13\,806$ et $119\times118=14\,042$. **Le plus petit entier est ~119~.**
   c. Ici $N=10^6$ et $2N\ln(2)\approx1\,386\,294.4$. Or $1\,177\times1\,176=1\,384\,152$ et $1\,178\times1\,177=1\,386\,506$. **Le plus petit entier est $1\,178$.** Dès $1\,178$ clients, un doublon est plus probable que son absence, alors qu'il existe un million de codes. **Un code à ~6~ chiffres tiré au hasard ne suffit pas** : il faut vérifier qu'il n'a pas déjà servi, ou prendre des codes beaucoup plus longs.
