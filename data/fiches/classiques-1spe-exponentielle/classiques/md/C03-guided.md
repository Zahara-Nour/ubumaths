On place ~1~ € pendant un an, au taux annuel de ~100~ %. Si la banque verse les intérêts en une fois, on possède ~2~ € à la fin de l'année. Jacques Bernoulli s'est demandé ce qui se passe quand les intérêts sont versés plus souvent : l'année est partagée en ~n~ périodes égales et, à la fin de chacune, le capital augmente de la fraction ~1/n~ de sa valeur. Devient-on riche si la banque verse les intérêts à chaque seconde ?

Source : J. Bernoulli, « Quaestiones nonnullae de usuris », Acta Eruditorum, mai 1690.

Pour tout entier ~n>=1~, on note ~u_n~ le capital, en euros, à la fin de l'année.

1. Les premiers calculs.
   a. Calculer ~u_1~ et ~u_2~, puis justifier que ~u_n=(1+1/n)^n~.
   b. Donner une valeur approchée de $u_{12}$ (versement chaque mois) et de $u_{365}$ (versement chaque jour). Que remarque-t-on ?
2. Pour tout réel ~x~, on pose ~f(x)=e^x-1-x~.
   a. Étudier les variations de ~f~ et déterminer son minimum.
   b. En déduire que ~e^x>=1+x~ pour tout réel ~x~, avec égalité seulement pour ~x=0~. Interpréter à l'aide de la tangente à la courbe de l'exponentielle au point d'abscisse ~0~.
3. Un encadrement.
   a. En prenant ~x=1/n~, montrer que ~u_n<e~.
   b. En prenant $x=-\dfrac{1}{n+1}$, montrer que $e<\left(1+\dfrac{1}{n}\right)^{n+1}$. En déduire que $e<u_n\left(1+\dfrac{1}{n}\right)$.
4. La réponse à Bernoulli.
   a. À l'aide de la question 3) b) avec ~n=5~, montrer que ~e<3~.
   b. Montrer que, pour tout entier ~n>=1~, ~0<e-u_n<3/n~.
   c. Avec un versement chaque jour, à combien est-on, au plus, du nombre ~e~ ? Répondre à la question de l'énoncé.
5. Le programme suivant calcule ~u_n~ pour des valeurs de ~n~ de plus en plus grandes.

   ```python
   def u(n):
       return (1 + 1 / n)**n

   for k in range(1, 17):
       print(k, u(10**k))
   ```

   a. Exécuter le programme. Que semble faire ~u_n~ pour ~k~ allant de ~1~ à ~6~ ?
   b. Relever les résultats pour ~k=15~ et ~k=16~. Pourquoi sont-ils forcément faux ?
   c. L'ordinateur garde environ ~16~ chiffres significatifs par nombre. Expliquer le résultat obtenu pour ~k=16~.
6. Un taux réaliste. Le taux annuel est maintenant un réel ~x>0~ : pour ~3~ %, on a ~x=0.03~. Avec ~n~ versements, le capital final est ~(1+x/n)^n~.
   a. Montrer que ~(1+x/n)^n<e^x~.
   b. Au taux de ~3~ %, combien gagne-t-on de plus, au maximum, par euro placé, en remplaçant le versement unique par des versements très fréquents ?
