Une population d'insectes change chaque année. On note ~u_n~ la part de la population maximale présente l'année ~n~ : ~0~ si l'espèce a disparu, ~1~ si le milieu est plein. Quand il y a peu d'insectes, ils se multiplient ; quand il y en a trop, la nourriture manque. On choisit le modèle suivant, appelé **suite logistique** : ~u_0~ est dans l'intervalle $[0\,;1]$ et, pour tout entier naturel ~n~ :

$$u_{n+1}=r\,u_n(1-u_n)$$

Le nombre ~r~, fixé dans l'intervalle $[0\,;4]$, mesure la fertilité de l'espèce.

1. **Premières propriétés.**
   a. Démontrer que $x(1-x)\leqslant\dfrac{1}{4}$ pour tout réel ~x~. On pourra développer $\left(x-\dfrac{1}{2}\right)^2$.
   b. Démontrer par récurrence que $0\leqslant u_n\leqslant1$ pour tout entier naturel ~n~.
   c. On suppose ~r<1~. Démontrer par récurrence que $u_n\leqslant r^n\times u_0$ pour tout entier naturel ~n~. En déduire la limite de la suite ~(u_n)~, et interpréter.
   d. On suppose ~r>0~. Un nombre ~c~ est un **point fixe** du modèle lorsque ~u_n=c~ entraîne ~u_{n+1}=c~ : la population ne change plus. Démontrer que les points fixes sont ~0~ et $1-\dfrac{1}{r}$.
2. **Observer.** La fonction Python `logistique(r, u, n)` doit renvoyer la liste des termes de ~u_0~ à ~u_n~, où `u` est au départ la valeur de ~u_0~. Compléter les pointillés.

   ```python
   def logistique(r, u, n):
       termes = [u]
       for k in range(n):
           u = ............
           termes.append(u)
       return termes
   ```

   L'instruction `logistique(2.5, 0.3, 107)[100:]` affiche les termes de ~u_{100}~ à ~u_{107}~. L'exécuter, puis remplacer ~2.5~ par ~3.2~, par ~3.5~ et par ~3.9~. Décrire ce qu'on observe dans chaque cas.
3. **Deux valeurs qui s'échangent.** On prend ~r=3.2~. Le programme semble donner deux valeurs en alternance. On va démontrer qu'une telle alternance existe vraiment. On pose :

   $$\alpha=\dfrac{4.2-\sqrt{0.84}}{6.4}$$

   $$\beta=\dfrac{4.2+\sqrt{0.84}}{6.4}$$

   a. Démontrer que $\alpha+\beta=\dfrac{21}{16}$ et que $\alpha\times\beta=\dfrac{105}{256}$.
   b. Deux nombres de somme ~s~ et de produit ~p~ sont les solutions de l'équation ~x^2-sx+p=0~. En déduire que :

      $$\alpha^2=\dfrac{21}{16}\alpha-\dfrac{105}{256}$$

   c. Démontrer que $3.2\alpha(1-\alpha)=\beta$. On admet que le même calcul donne $3.2\beta(1-\beta)=\alpha$. Que valent les termes de la suite si $u_0=\alpha$ ?

   On dit que $\alpha$ et $\beta$ forment un **cycle** de longueur ~2~.
4. **Une formule pour ~r=4~.** On prend maintenant ~r=4~. On admet que, pour tout réel ~x~ :

   $$\sin(2x)=2\sin(x)\cos(x)$$

   On note $\sin^2(x)$ le carré de $\sin(x)$, et de même $\cos^2(x)$ le carré de $\cos(x)$.
   a. Pour s'entraîner : vérifier la formule admise pour $x=\dfrac{\pi}{6}$.
   b. Démontrer que $4\sin^2(x)\left(1-\sin^2(x)\right)=\sin^2(2x)$ pour tout réel ~x~.
   c. On suppose que $u_0=\sin^2(t)$, où ~t~ est un réel. Démontrer par récurrence que, pour tout entier naturel ~n~ :

      $$u_n=\sin^2(2^nt)$$

   d. On compare deux départs, construits avec ~t~ et avec ~t+h~, où ~h~ est un tout petit nombre strictement positif. Quel est, au rang ~n~, l'écart entre les deux nombres dont on prend le sinus ? À partir de quel rang dépasse-t-il ~1~ si $h=10^{-6}$ ? Et si $h=10^{-9}$ ?
5. **Un écart minuscule au départ.** Toujours avec ~r=4~, on part d'une part de ~0.3~, d'autre part de ~0.3+h~. La fonction `premier_ecart(h)` doit renvoyer le premier rang où les deux suites diffèrent de plus de ~0.1~. Compléter les pointillés, puis l'exécuter pour $h=10^{-6}$, $h=10^{-9}$ et $h=10^{-12}$. En Python, $10^{-6}$ s'écrit `1e-6`. Que gagne-t-on à mesurer ~u_0~ mille fois plus précisément ?

   ```python
   def premier_ecart(h):
       a = 0.3
       b = 0.3 + h
       n = 0
       while abs(a - b) <= 0.1:
           a = 4 * a * (1 - a)
           b = ............
           n = n + 1
       return n
   ```

6. **Même l'ordinateur se trompe.** Python garde environ seize chiffres significatifs et arrondit chaque résultat. Le programme suivant calcule de deux façons la suite de premier terme ~u_0=0.3~, avec ~r=4~.

   ```python
   def deux_ecritures():
       a = 0.3
       b = 0.3
       n = 0
       while abs(a - b) <= 0.1:
           a = 4 * a * (1 - a)
           b = 4 * b - 4 * b * b
           n = n + 1
       return n, a, b
   ```

   a. Pourquoi `a` et `b` devraient-ils rester égaux ? Exécuter `deux_ecritures()` et expliquer le résultat, qui peut varier d'une machine à l'autre.
   b. Il n'y a aucun hasard dans le modèle. Peut-on pour autant prévoir l'état de la population dans cent ans ?
