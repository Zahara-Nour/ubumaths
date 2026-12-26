Un joueur possède ~k~ euros. À chaque partie, il mise ~1~ € : il gagne ~1~ € avec la probabilité ~p~ et perd ~1~ € avec la probabilité ~q=1-p~, où ~0<p<1~. Les parties sont indépendantes. Il s'arrête dès qu'il n'a plus rien (c'est la **ruine**) ou dès qu'il possède ~N~ euros (c'est son **but**). Quelle est la probabilité qu'il atteigne son but ?

Les nombres ~k~ et ~N~ sont des entiers, avec $N\geqslant2$ et $0\leqslant k\leqslant N$. On note $u_k$ la probabilité d'atteindre ~N~ euros quand on possède ~k~ euros. Le nombre de parties n'est pas fixé à l'avance, ce qui dépasse le programme. On **admet** que ces probabilités existent, que l'on peut calculer avec elles comme d'habitude, et que le joueur finit toujours par s'arrêter : la probabilité de jouer sans fin est nulle.

**L'idée : regarder la première partie.** *Exemple.* On prend ~N=4~, ~k=2~ et $p=\dfrac{1}{2}$. Après la première partie, le joueur possède ~3~ € ou ~1~ €, avec la probabilité $\dfrac{1}{2}$ dans chaque cas. Les parties suivantes ne dépendent pas de la première : tout se passe ensuite comme s'il commençait avec ~3~ € ou avec ~1~ €. La probabilité d'atteindre ~4~ € est donc $u_3$ dans le premier cas et $u_1$ dans le second. D'après la formule des probabilités totales :

$$u_2=\dfrac{1}{2}\times u_3+\dfrac{1}{2}\times u_1$$

1. L'équation de la ruine.
   a. Expliquer pourquoi $u_0=0$ et $u_N=1$.
   b. Soit ~k~ un entier tel que $1\leqslant k\leqslant N-1$. On note ~G~ l'événement « gagner la première partie » et ~B~ l'événement « atteindre le but ». Exprimer $P_G(B)$ et $P_{\overline{G}}(B)$ à l'aide de la suite $(u_k)$.
   c. En déduire l'**équation de la ruine** :

      $$u_k=p\,u_{k+1}+q\,u_{k-1}$$

2. Entraînement. On prend ~N=4~ et $p=\dfrac{1}{2}$. Écrire l'équation de la ruine pour ~k=1~, ~k=2~ et ~k=3~, puis calculer $u_1$, $u_2$ et $u_3$.
3. Le jeu équitable. On prend $p=\dfrac{1}{2}$, et ~N~ quelconque.
   a. Démontrer que $u_{k+1}-u_k=u_k-u_{k-1}$ pour tout entier ~k~ de ~1~ à ~N-1~. Que peut-on en déduire pour les nombres $u_0$, $u_1$, …, $u_N$ ?
   b. Démontrer que $u_k=\dfrac{k}{N}$.
4. Le jeu non équitable. On suppose maintenant que $p\neq\dfrac{1}{2}$. On pose $r=\dfrac{q}{p}$ et, pour tout entier ~k~ de ~0~ à ~N-1~, $d_k=u_{k+1}-u_k$.
   a. Expliquer pourquoi $r\neq1$. En écrivant $u_k=p\,u_k+q\,u_k$ dans l'équation de la ruine, démontrer que $d_k=r\,d_{k-1}$ pour tout entier ~k~ de ~1~ à ~N-1~. En déduire $d_k$ en fonction de $d_0$, ~r~ et ~k~.
   b. Soit ~k~ un entier de ~1~ à ~N~. Simplifier la somme $d_0+d_1+\ldots+d_{k-1}$, puis démontrer que :

      $$u_k=d_0\times\dfrac{1-r^k}{1-r}$$

   c. En utilisant $u_N=1$, calculer $d_0$, puis démontrer que :

      $$u_k=\dfrac{1-r^k}{1-r^N}$$

5. À la roulette. Le joueur mise ~1~ € sur « rouge » à chaque partie. La roulette a ~37~ cases, dont ~18~ rouges : il gagne ~1~ € avec la probabilité $p=\dfrac{18}{37}$ et perd ~1~ € sinon.
   a. Démontrer que $r=\dfrac{19}{18}$.
   b. Le joueur veut doubler sa fortune. Calculer la probabilité qu'il y arrive s'il part de ~10~ €, de ~50~ €, puis de ~100~ €. Que donnerait un jeu équitable dans chacun de ces cas ?
   c. Le joueur peut aussi tout miser d'un coup sur « rouge ». Quelle est alors la probabilité de doubler sa fortune ? Comparer avec la question 5) b) et conclure.
6. Vérifier par une simulation. En Python, `random()` renvoie un nombre au hasard entre ~0~ et ~1~, inférieur à ~p~ avec la probabilité ~p~. La fonction `jeu(k, N, p)` doit simuler les parties jusqu'à l'arrêt et renvoyer la fortune finale. La fonction `frequence(k, N, p, n)` renvoie la fréquence des buts atteints sur ~n~ essais. Compléter les pointillés, exécuter `frequence(10, 20, 18 / 37, 1000)` et comparer avec la question 5) b).

   ```python
   from random import random

   def jeu(k, N, p):
       fortune = k
       while ............ :
           if random() < p:
               fortune = ............
           else:
               fortune = ............
       return fortune

   def frequence(k, N, p, n):
       buts = 0
       for i in range(n):
           if jeu(k, N, p) == N:
               buts = buts + 1
       return buts / n
   ```
