Un organisme vivant renouvelle sans cesse son carbone 14. À sa mort, cet apport s'arrête et le carbone 14 disparaît peu à peu. On modélise la proportion de carbone 14 qui reste ~t~ années après la mort par $p(t)=e^{-\lambda t}$, où $\lambda$ est un réel strictement positif. La **demi-vie** du carbone 14 est de ~5730~ ans : au bout de ce temps, il en reste la moitié.

Source : H. Godwin, « Half-life of Radiocarbon », Nature, 1962.

1. La constante $\lambda$.
   a. Quelle équation $\lambda$ vérifie-t-il ?
   b. Contrôler à la calculatrice que $\lambda=1.21\times10^{-4}$ convient, à ~0.001~ près.
2. On utilise ici la relation exacte de la question 1) a).
   a. Montrer que, pour tout réel ~t>=0~, $p(t+5730)=\dfrac{1}{2}p(t)$. Interpréter.
   b. Pour tout entier naturel ~n~, on pose $u_n=p(5730n)$. Quelle est la nature de la suite ~(u_n)~ ? Exprimer ~u_n~ en fonction de ~n~.
3. La vitesse de disparition. À partir d'ici, on prend $\lambda=1.21\times10^{-4}$.
   a. Montrer que $p'(t)=-\lambda p(t)$. En déduire le sens de variation de ~p~.
   b. Que dit cette égalité de la perte de carbone 14 par an ?
   c. Calculer le pourcentage de carbone 14 perdu en un siècle. Dépend-il du siècle choisi ?
4. Une momie a été trouvée dans les Alpes en 1991. On suppose qu'il lui reste ~53~ % de son carbone 14. La fonction `age` renvoie le plus petit entier ~t~ tel que $e^{-\lambda t}$ soit inférieur ou égal à ~r~.

   ```python
   from math import exp

   def age(r):
       t = 0
       while .........:
           t = .........
       return t
   ```

   a. Compléter les pointillés, puis donner `age(0.53)`.
   b. Pourquoi un seul âge correspond-il à la proportion de ~53~ % ?
5. Une mesure n'est jamais exacte. On suppose maintenant que la proportion est comprise entre ~52~ % et ~54~ %. Encadrer l'âge de la momie à l'aide du programme. Quelle est l'incertitude ?
6. Les limites de la méthode.
   a. Quelle proportion de carbone 14 reste-t-il au bout de ~50000~ ans ?
   b. Peut-on dater ainsi un fossile de dinosaure, vieux de ~66~ millions d'années ?
