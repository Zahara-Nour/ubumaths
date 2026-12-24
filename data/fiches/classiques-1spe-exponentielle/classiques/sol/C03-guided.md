On étudie une fonction pour comparer ~e^x~ et ~1+x~. En choisissant bien ~x~, on encadre ~e~ entre deux expressions qui contiennent ~u_n~.

1.
   a. Avec un seul versement, le capital double : ~u_1=1+1=2~. Avec deux versements, il augmente deux fois de sa moitié : ~u_2=1.5*1.5=2.25~.

      De façon générale, augmenter de la fraction ~1/n~ revient à multiplier par ~1+1/n~. On part de ~1~ € et on multiplie ~n~ fois : **~u_n=(1+1/n)^n~**.

   b. $u_{12}\approx2.6130$ et $u_{365}\approx2.7146$. Des versements plus fréquents rapportent davantage, mais le gain devient très faible : on passe de ~12~ à ~365~ versements pour gagner environ ~10~ centimes. Le capital semble se rapprocher d'un nombre voisin de ~2.72~.

2.
   a. ~f'(x)=e^x-1~. La fonction exponentielle est strictement croissante et ~e^0=1~, donc ~f'(x)~ est strictement négatif pour ~x<0~, nul en ~0~ et strictement positif pour ~x>0~.

      ```variation
      variable: x
      domain: -inf, 0, +inf

      sign: f'(x)
        -inf,0: -
        0: z
        0,+inf: +

      variation: f(x)
        0: 0, bottom
      ```

      **Le minimum de ~f~ est ~f(0)=e^0-1-0=0~**, atteint seulement en ~0~.

   b. Pour tout réel ~x~, ~f(x)>=0~, donc **~e^x>=1+x~**. L'égalité n'a lieu que si ~f(x)=0~, c'est-à-dire pour ~x=0~.

      La tangente à la courbe de l'exponentielle au point d'abscisse ~0~ a pour équation ~y=e^0+e^0*x~, soit ~y=1+x~. **La courbe est donc au-dessus de cette tangente**, et ne la touche qu'au point de contact.

      ```courbe
      x: -3 ; 2
      y: -2 ; 6
      grille: 1
      f(x) = e^x   rouge   nom=\mathcal{C}
      g(x) = x+1   bleu pointillé   nom=\mathcal{T}
      description: La courbe de l'exponentielle, en rouge, est au-dessus de sa tangente au point (0 ; 1), en bleu pointillé, d'équation y = x + 1.
      ```

3.
   a. Le nombre ~1/n~ n'est pas nul, donc l'inégalité est stricte : $1+\dfrac{1}{n}<e^{\frac{1}{n}}$. Les deux membres sont positifs ; on les élève à la puissance ~n~ :

      $$\left(1+\dfrac{1}{n}\right)^n<\left(e^{\frac{1}{n}}\right)^n=e$$

      Donc **~u_n<e~**.

   b. Le nombre $-\dfrac{1}{n+1}$ n'est pas nul, donc :

      $$e^{-\frac{1}{n+1}}>1-\dfrac{1}{n+1}=\dfrac{n}{n+1}$$

      Les deux membres sont strictement positifs. En passant aux inverses, l'ordre change :

      $$e^{\frac{1}{n+1}}<\dfrac{n+1}{n}=1+\dfrac{1}{n}$$

      On élève à la puissance ~n+1~ : $e<\left(1+\dfrac{1}{n}\right)^{n+1}$. Enfin, $\left(1+\dfrac{1}{n}\right)^{n+1}=\left(1+\dfrac{1}{n}\right)^n\left(1+\dfrac{1}{n}\right)$, donc **$e<u_n\left(1+\dfrac{1}{n}\right)$**.

4.
   a. Pour ~n=5~, on obtient ~e<1.2^6~. Or ~1.2^6=2.985984~, donc **~e<3~**.

   b. D'après la question 3) a), ~e-u_n>0~. D'après la question 3) b), $e<u_n+\dfrac{u_n}{n}$, donc $e-u_n<\dfrac{u_n}{n}$. Enfin, ~u_n<e<3~, donc $\dfrac{u_n}{n}<\dfrac{3}{n}$. Ainsi **$0<e-u_n<\dfrac{3}{n}$**.

   c. Pour ~n=365~, l'écart est inférieur à $\dfrac{3}{365}\approx0.0082$ € : moins d'un centime. **On ne devient pas riche** : même avec un versement à chaque seconde, le capital reste inférieur à ~e~ euros, soit moins de ~2.72~ €. L'encadrement montre aussi que ~u_n~ est aussi proche de ~e~ qu'on veut, pourvu que ~n~ soit assez grand.

5.
   a. Pour ~k~ allant de ~1~ à ~6~, les valeurs affichées augmentent et semblent se rapprocher de $e\approx2.718282$ :

      | $k$ | $1$ | $2$ | $3$ | $6$ |
      | --- | --- | --- | --- | --- |
      | $u_n$ | $2.59374$ | $2.70481$ | $2.71692$ | $2.71828$ |

   b. Pour ~k=15~, l'ordinateur affiche environ ~3.035~ ; pour ~k=16~, il affiche `1.0`. Le premier résultat dépasse ~e~, ce que la question 3) a) interdit. Le second est à plus de ~1~ de ~e~, alors que l'écart doit être inférieur à $\dfrac{3}{10^{16}}$. **Ces deux résultats sont donc faux.** En regardant de près, les valeurs affichées dépassent déjà ~e~, de très peu, à partir de ~k=9~.

   c. Pour ~k=16~, le nombre $1+10^{-16}$ s'écrit avec ~17~ chiffres significatifs. L'ordinateur n'en garde qu'environ ~16~ : il l'arrondit à ~1~, et ~1~ élevé à n'importe quelle puissance donne ~1~. Pour ~k=15~, le nombre $1+10^{-15}$ est lui aussi mal arrondi, et la puissance amplifie cette petite erreur. **C'est la démonstration qui permet de juger le calcul, et non l'inverse.**

6.
   a. Le nombre ~x/n~ est strictement positif, donc la question 2) b) donne $1+\dfrac{x}{n}<e^{\frac{x}{n}}$. Les deux membres sont positifs ; on les élève à la puissance ~n~ :

      $$\left(1+\dfrac{x}{n}\right)^n<\left(e^{\frac{x}{n}}\right)^n=e^x$$

   b. Pour ~x=0.03~, un versement unique donne ~1.03~ €. Avec des versements plus fréquents, le capital reste inférieur à $e^{0.03}\approx1.03045$ €. Le gain supplémentaire est donc inférieur à ~0.0005~ €, soit **au plus ~0.05~ centime par euro placé**.
