L'idée : la population est multipliée à chaque étape, alors que la nourriture augmente seulement d'une même quantité. Une croissance exponentielle finit toujours par dépasser une croissance linéaire.

1.
   a. Pour ~p~, on multiplie chaque fois par ~2~. Pour ~r~, on ajoute chaque fois ~1~.

      | $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $p(n)$ | $1$ | $2$ | $4$ | $8$ | $16$ |
      | $r(n)$ | $1$ | $2$ | $3$ | $4$ | $5$ |

   b. Pour ~p~, on passe d'un terme au suivant en multipliant toujours par ~2~. **La suite ~p~ est géométrique, de raison ~2~.** Son premier terme est ~p(0)=1~, donc **$p(n)=2^n$**.

      Pour ~r~, on passe d'un terme au suivant en ajoutant toujours ~1~. **La suite ~r~ est arithmétique, de raison ~1~.** Son premier terme est ~r(0)=1~, donc **~r(n)=1+n~**.

   c. On calcule aussi ~p(5)=32~ et ~r(5)=6~.

      ```courbe
      x: 0 ; 6
      y: 0 ; 35
      grille: 1 ; 5
      axes: x = périodes de 25 ans ; y = population p, nourriture r
      p(n) = 2^n pour n de 0 à 5   bleu   nom=p
      r(n) = n+1 pour n de 0 à 5   orange   nom=r
      taille: moyenne
      description: Deux nuages de points. En bleu, la population p : 1, 2, 4, 8, 16, 32. En orange, la nourriture r : 1, 2, 3, 4, 5, 6, alignés. Les deux premiers points sont confondus.
      ```

      Les points de ~r~ sont alignés. Ceux de ~p~ montent de plus en plus vite. **Les deux suites sont égales pour ~n=0~ et ~n=1~, puis la population s'éloigne très vite de la nourriture.**

2.
   a. On divise la nourriture par la population :

      $$\begin{align*} \dfrac{r(1)}{p(1)} &= \dfrac{2}{2}=1 \\ \dfrac{r(2)}{p(2)} &= \dfrac{3}{4}=0.75 \\ \dfrac{r(4)}{p(4)} &= \dfrac{5}{16}=0.3125 \end{align*}$$

      **La part de chacun est ~1~, puis ~0.75~, puis ~0.3125~.** Après ~4~ périodes, chacun a moins d'un tiers de sa part de départ.

   b. $200\div25=8$ : cela fait ~8~ périodes. La population vaut $p(8)=2^8=256$ et la nourriture ~r(8)=1+8=9~. Donc :

      $$\dfrac{r(8)}{p(8)}=\dfrac{9}{256}\approx0.035$$

      **Au bout de ~200~ ans, chacun n'aurait plus qu'environ ~3.5~ % de sa part de départ.**

   c. $300\div25=12$ : cela fait ~12~ périodes. $p(12)=2^{12}=4\,096$ et ~r(12)=1+12=13~. **Au bout de ~300~ ans, la population serait $4\,096$ fois plus grande, et la nourriture seulement ~13~ fois.**

3.
   a. Augmenter de ~3~ %, c'est multiplier par ~1.03~. On passe d'un terme au suivant en multipliant toujours par ~1.03~ : la suite ~a~ est géométrique, de raison ~1.03~. Son premier terme est ~a(0)=10~. **Donc $a(n)=10\times1.03^n$.**

      Chaque année, on ajoute ~0.6~ : la suite ~b~ est arithmétique, de raison ~0.6~. Son premier terme est ~b(0)=15~. **Donc ~b(n)=15+0.6n~.**

   b. Voici quelques valeurs, arrondies au centième. La dernière ligne donne l'écart ~b(n)-a(n)~.

      | $n$ | $0$ | $20$ | $40$ | $51$ | $52$ |
      | --- | --- | --- | --- | --- | --- |
      | $a(n)$ | $10$ | $18.06$ | $32.62$ | $45.15$ | $46.51$ |
      | $b(n)$ | $15$ | $27$ | $39$ | $45.6$ | $46.2$ |
      | Écart | $5$ | $8.94$ | $6.38$ | $0.45$ | $-0.31$ |

      **L'écart grandit d'abord, puis il se réduit.** Au début, la population gagne moins de ~0.6~ million d'habitants par an. Mais ~3~ % d'une population de plus en plus grande, c'est de plus en plus. Dès que la population dépasse ~20~ millions, elle gagne plus de ~0.6~ million par an, et elle rattrape la nourriture.

      Au bout de ~51~ ans, la nourriture suffit encore : ~45.15<45.6~. Au bout de ~52~ ans, elle ne suffit plus : ~46.51>46.2~. **La nourriture manque pour la première fois au bout de ~52~ ans.**

   c. On peut maintenant nourrir ~30+0.6n~ millions de personnes. À la calculatrice :

      - pour ~n=65~, la population est $a(65)\approx68.30$ et la nourriture ~30+0.6*65=69~ : elle suffit encore ;
      - pour ~n=66~, la population est $a(66)\approx70.35$ et la nourriture ~30+0.6*66=69.6~ : elle ne suffit plus.

      La nourriture manque au bout de ~66~ ans, et ~66-52=14~. **Doubler la nourriture de départ ne donne que ~14~ ans de répit.**

4.
   a. De ~1800~ à ~2025~, il y a ~225~ ans, et $225\div25=9$. Cela fait ~9~ doublements : $2^9=512$. **Il y aurait ~512~ milliards d'habitants en ~2025~.** C'est ~64~ fois plus que les ~8~ milliards de ~2022~.
   b. $8=2^3$ : **la population a doublé ~3~ fois**. De ~1800~ à ~2022~, il y a ~222~ ans, et $222\div3=74$. **Cela fait un doublement tous les ~74~ ans environ**, et non tous les ~25~ ans.
   c. Voici deux raisons.

      - **La population n'a pas augmenté à taux constant.** Les familles ont moins d'enfants qu'autrefois. Depuis la fin des années 1960, la croissance de la population mondiale ralentit.
      - **La production agricole a augmenté bien plus vite que prévu.**

      Un modèle vaut ce que valent ses hypothèses. Et aucune croissance à taux constant ne dure toujours.
