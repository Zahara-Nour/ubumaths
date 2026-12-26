L'idée : pour tenir sa promesse, l'escroc a besoin chaque mois de plus de nouveaux clients que le mois précédent. Ce nombre augmente de façon exponentielle, alors que la population, elle, est limitée.

1. Au mois ~n+1~, l'escroc reçoit $1\,000$ € de chacun des ~p(n+1)~ nouveaux clients. Avec cet argent, il paie exactement $1\,500$ € à chacun des ~p(n)~ clients du mois ~n~. Donc $1\,000\times p(n+1)=1\,500\times p(n)$. On divise par $1\,000$ :

   $$p(n+1)=1.5\times p(n)$$

   On passe d'un terme au suivant en multipliant toujours par ~1.5~. **La suite ~p~ est géométrique, de raison ~1.5~.** Son premier terme est ~p(0)=160~. **Donc $p(n)=160\times1.5^n$.**

2. La suite ~p~ est croissante, car ses termes sont strictement positifs et sa raison ~1.5~ est plus grande que ~1~. Le modèle ne donne pas toujours un nombre entier : on arrondit.
   a. À la calculatrice, $p(15)\approx70\,063$ et $p(16)\approx105\,095$. Donc $p(15)<100\,000$ et $p(16)>100\,000$. **C'est au mois ~16~.**
   b. ~8~ milliards s'écrit $8\times10^9$. À la calculatrice, $p(43)\approx5.97\times10^9$ et $p(44)\approx8.96\times10^9$. Donc $p(43)<8\times10^9$ et $p(44)>8\times10^9$. **C'est au mois ~44~, moins de ~4~ ans après le début.**

      À ce moment-là, il faudrait plus de nouveaux clients qu'il n'y a d'habitants sur la Terre. **Le système s'effondre donc forcément. Ce n'est pas une malchance : c'est certain dès le premier jour.**

3.
   a. Les clients du mois ~5~ devaient être payés au mois ~6~ : ils ne le sont jamais. Les nombres de clients des mois ~0~ à ~5~ sont ~160~, ~240~, ~360~, ~540~, ~810~ et $1\,215$. Chaque client du mois ~5~ perd les $1\,000$ € qu'il a versés, et $1\,215\times1\,000=1\,215\,000$. **$1\,215$ clients perdent leur argent, en tout $1\,215\,000$ €.**
   b. Les clients des mois ~0~ à ~4~ ont été payés :

      $$160+240+360+540+810=2\,110$$

      Chacun gagne ~500~ €, et $2\,110\times500=1\,055\,000$. **Les autres clients ont gagné en tout $1\,055\,000$ €.**

      Or $1\,215\,000-1\,055\,000=160\,000$. **La différence, $160\,000$ €, est dans la poche de l'escroc : c'est l'argent versé au mois ~0~.**

      | Personnes | Nombre | Pour chacun (€) | Total (€) |
      | --- | --- | --- | --- |
      | Clients des mois $0$ à $4$ | $2\,110$ | $+500$ | $+1\,055\,000$ |
      | Clients du mois $5$ | $1\,215$ | $-1\,000$ | $-1\,215\,000$ |
      | Escroc | $1$ | $+160\,000$ | $+160\,000$ |

      La somme des trois totaux est ~0~. Aucune richesse n'a été créée : tout ce que les uns gagnent, d'autres le perdent.

4. Augmenter de ~10~ %, c'est multiplier par ~1.1~ : chaque client reçoit $1\,100$ €. Le même raisonnement qu'à la question 1) donne $1\,000\times q(n+1)=1\,100\times q(n)$, donc $q(n+1)=1.1\times q(n)$. La suite ~q~ est géométrique, de raison ~1.1~, et ~q(0)=160~. **Donc $q(n)=160\times1.1^n$.**

   La suite ~q~ est croissante, car sa raison ~1.1~ est plus grande que ~1~. À la calculatrice, $q(67)\approx94\,936$ et $q(68)\approx104\,429$. Donc $q(67)<100\,000$ et $q(68)>100\,000$. **C'est au mois ~68~.**

   **Non, ce système n'est pas plus solide : l'effondrement peut arriver plus tard, mais il est certain.** Dès que la raison est plus grande que ~1~, le nombre de clients nécessaire finit par dépasser n'importe quelle population.
