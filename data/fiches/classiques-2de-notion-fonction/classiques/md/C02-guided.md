Le parking A affiche ce tarif : « ~3~ € à l'entrée, puis ~2~ € de plus à chaque nouvelle heure qui commence. » À ~1~ h exactement, la deuxième heure commence. On note ~P(t)~ le prix à payer, en euros, pour ~t~ heures de stationnement, avec ~t>=0~.

1. La courbe du tarif.
   a. Donner le prix à payer pour ~40~ min, ~1~ h, ~2~ h ~30~ min et ~3~ h ~59~ min.
   b. Pourquoi ~P~ est-elle bien une fonction ? Tracer sa courbe sur $[0\,;5[$. Aux extrémités de chaque morceau, dessiner un disque plein si le point appartient à la courbe, un disque vide s'il ne lui appartient pas.
   c. Déterminer tous les antécédents de ~7~ par ~P~, puis ceux de ~6~.
   d. On a ~10~ € en poche. Combien de temps peut-on stationner ?
2. La partie entière. Pour tout nombre réel ~x~, on note ~E(x)~ le plus grand entier inférieur ou égal à ~x~. C'est donc l'entier ~n~ tel que ~n<=x<n+1~. Par exemple, ~E(2.6)=2~ car ~2<=2.6<3~.
   a. Déterminer ~E(3.7)~, ~E(5)~, ~E(-1.2)~, $E(\pi)$ et $E(\sqrt{50})$.
   b. Soit ~n~ un entier naturel et ~t~ un nombre de l'intervalle $[n\,;n+1[$. Combien de fois a-t-on ajouté ~2~ € au prix d'entrée ? En déduire que ~P(t)=3+2E(t)~.
   c. Calculer ~E(x+0.5)~ pour ~x=3.2~, ~x=3.7~ et ~x=3.5~. À quoi sert ce calcul ?
3. Vrai ou faux ? Justifier par une démonstration ou par un contre-exemple.
   a. Pour tout réel ~x~, ~E(x+1)=E(x)+1~.
   b. Pour tout réel ~x~, ~E(2x)=2E(x)~.
4. Le parking B affiche : « ~1.50~ € à l'entrée, puis ~1.50~ € de plus à chaque nouvelle demi-heure qui commence. » On note ~Q(t)~ le prix à payer, en euros, pour ~t~ heures.
   a. Expliquer pourquoi ~Q(t)=1.5+1.5E(2t)~.
   b. Recopier et compléter les deux tableaux.

      | $t$ | $[0\,;0.5[$ | $[0.5\,;1[$ | $[1\,;1.5[$ | $[1.5\,;2[$ |
      | --- | --- | --- | --- | --- |
      | $P(t)$ | | | | |
      | $Q(t)$ | | | | |

      | $t$ | $[2\,;2.5[$ | $[2.5\,;3[$ | $[3\,;3.5[$ | $[3.5\,;4[$ |
      | --- | --- | --- | --- | --- |
      | $P(t)$ | | | | |
      | $Q(t)$ | | | | |

   c. Résoudre l'inéquation ~Q(t)<P(t)~ sur $[0\,;4[$. Pour quelles durées de cet intervalle le parking A est-il le moins cher ?
   d. On suppose que ~t>=2~ et on note ~n=E(t)~. Montrer que ~E(2t)>=2n~. En déduire que le parking A est toujours moins cher que le parking B à partir de ~2~ h.
5. Le parking C affiche : « ~2~ € l'heure. Toute heure commencée est due. » Ici, ~1~ h exactement coûte ~2~ € et ~1~ h ~01~ min coûte ~4~ €. On note ~R(t)~ le prix à payer, en euros, pour ~t~ heures, avec ~t>0~.
   a. Donner ~R(0.5)~, ~R(1)~, ~R(1.5)~ et ~R(2)~. Montrer que la formule ~2+2E(t)~ ne convient pas.
   b. Vérifier que ~R(t)=-2E(-t)~ pour ces quatre valeurs de ~t~.
   c. Soit ~n~ un entier strictement positif et ~t~ un nombre de l'intervalle $]n-1\,;n]$. Encadrer ~-t~ et en déduire ~E(-t)~. Démontrer que ~R(t)=-2E(-t)~.
6. En Python. La fonction `E(x)` doit renvoyer la partie entière de `x`, pour un nombre `x` positif.

   ```python
   def E(x):
       n = 0
       while ......:
           n = ......
       return n
   ```

   a. Compléter les pointillés.
   b. Écrire une fonction `prix(t)` qui renvoie le prix à payer au parking A pour `t` heures.
   c. Python contient une fonction `int` : `int(3.7)` renvoie `3`, mais `int(-1.2)` renvoie `-1`. Est-ce la partie entière ?
