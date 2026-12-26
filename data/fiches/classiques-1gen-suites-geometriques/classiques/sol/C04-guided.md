L'idée : pour tenir sa promesse, l'escroc a besoin chaque mois de plus de nouveaux clients que le mois précédent. Ce nombre augmente de façon exponentielle, alors que la population, elle, est limitée.

1.
   a. $160\times1\,000=160\,000$ et $160\times1\,500=240\,000$. **L'escroc reçoit $160\,000$ € et doit rendre $240\,000$ € un mois plus tard.**
   b. Chaque nouveau client apporte $1\,000$ €, et $240\,000\div1\,000=240$. **Il lui faut ~240~ nouveaux clients au mois ~1~ : ~p(1)=240~.**
   c. Au mois ~2~, il doit payer ~240~ clients : $240\times1\,500=360\,000$. Il lui faut ~360~ nouveaux clients. Au mois ~3~, il doit payer ces ~360~ clients : $360\times1\,500=540\,000$. **Donc ~p(2)=360~ et ~p(3)=540~.**

2.
   a. Au mois ~n+1~, l'escroc reçoit $1\,000$ € de chacun des ~p(n+1)~ nouveaux clients. Avec cet argent, il paie exactement $1\,500$ € à chacun des ~p(n)~ clients du mois ~n~. **Donc $1\,000\times p(n+1)=1\,500\times p(n)$.** On divise par $1\,000$ :

      $$p(n+1)=1.5\times p(n)$$

      On passe d'un terme au suivant en multipliant toujours par ~1.5~. **La suite ~p~ est géométrique, de raison ~1.5~.** Multiplier par ~1.5~, c'est augmenter de ~50~ % : c'est le gain promis.

   b. Le premier terme est ~p(0)=160~. **Donc $p(n)=160\times1.5^n$.**
   c. À la calculatrice, $p(12)=160\times1.5^{12}\approx20\,759$. **Il faut environ $20\,759$ nouveaux clients pour le seul mois ~12~.** Le modèle ne donne pas toujours un nombre entier : on arrondit.

3. La suite ~p~ est croissante, car ses termes sont strictement positifs et sa raison ~1.5~ est plus grande que ~1~.
   a. À la calculatrice, $p(15)\approx70\,063$ et $p(16)\approx105\,095$. Donc $p(15)<100\,000$ et $p(16)>100\,000$. **C'est au mois ~16~.**
   b. ~8~ milliards s'écrit $8\times10^9$. À la calculatrice, $p(43)\approx5.97\times10^9$ et $p(44)\approx8.96\times10^9$. Donc $p(43)<8\times10^9$ et $p(44)>8\times10^9$. **C'est au mois ~44~, moins de ~4~ ans après le début.**
   c. **Non, ce n'est pas une malchance.** Au plus tard au mois ~44~, il faudrait plus de nouveaux clients qu'il n'y a d'habitants sur la Terre. **L'effondrement est certain dès le premier jour.** On ne sait pas quand il arrivera, mais il arrivera.

4.
   a. Les clients du mois ~5~ devaient être payés au mois ~6~. Personne ne vient, donc ils ne sont jamais payés. Or ~p(4)=1.5*540=810~ et ~p(5)=1.5*810=1215~. Chacun perd les $1\,000$ € qu'il a versés, et $1\,215\times1\,000=1\,215\,000$. **Les $1\,215$ clients du mois ~5~ perdent en tout $1\,215\,000$ €.**
   b. Les clients des mois ~0~ à ~4~ ont été payés :

      $$160+240+360+540+810=2\,110$$

      Chacun a versé $1\,000$ € et reçu $1\,500$ € : il gagne ~500~ €. Or $2\,110\times500=1\,055\,000$. **Les $2\,110$ clients payés ont gagné en tout $1\,055\,000$ €.**

   c. $1\,215\,000-1\,055\,000=160\,000$. Les perdants ont perdu $160\,000$ € de plus que ce que les autres ont gagné.

      | Personnes | Nombre | Pour chacun (€) | Total (€) |
      | --- | --- | --- | --- |
      | Clients des mois $0$ à $4$ | $2\,110$ | $+500$ | $+1\,055\,000$ |
      | Clients du mois $5$ | $1\,215$ | $-1\,000$ | $-1\,215\,000$ |
      | Escroc | $1$ | $+160\,000$ | $+160\,000$ |

      **La différence est dans la poche de l'escroc : c'est l'argent versé au mois ~0~.** La somme des trois totaux est ~0~. Aucune richesse n'a été créée : tout ce que les uns gagnent, d'autres le perdent.

5.
   a. Chaque client verse $1\,000$ € et reçoit ~10~ % de plus. Augmenter de ~10~ %, c'est multiplier par ~1.1~ : il reçoit $1\,100$ €. Le même raisonnement qu'à la question 2) donne $1\,000\times q(n+1)=1\,100\times q(n)$, donc $q(n+1)=1.1\times q(n)$. On passe d'un terme au suivant en multipliant toujours par ~1.1~ : la suite ~q~ est géométrique, de raison ~1.1~. Son premier terme est ~q(0)=160~. **Donc $q(n)=160\times1.1^n$.**
   b. La suite ~q~ est croissante, car sa raison ~1.1~ est plus grande que ~1~. À la calculatrice, $q(67)\approx94\,936$ et $q(68)\approx104\,429$. Donc $q(67)<100\,000$ et $q(68)>100\,000$. **C'est au mois ~68~.**
   c. **Ce qui change : l'effondrement peut arriver plus tard.** Le système a besoin de $100\,000$ nouveaux clients au mois ~68~, au lieu du mois ~16~. **Ce qui ne change pas : l'effondrement est certain.** Dès que la raison est plus grande que ~1~, le nombre de clients nécessaire finit par dépasser n'importe quelle population.
