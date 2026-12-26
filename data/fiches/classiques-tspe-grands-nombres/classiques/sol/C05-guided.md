La roulette n'a pas de mémoire : le noir ne rattrape rien. Avec le temps, l'avance du rouge devient seulement négligeable devant le nombre de tirages.

1.
   a. Les tirages sont indépendants, donc cette probabilité vaut :

      $$p^{10}=\left(\dfrac{18}{37}\right)^{10}\approx 0.00074$$

      **C'est environ une chance sur $1\,350$.**
   b. Le onzième tirage est indépendant des dix premiers. **La probabilité qu'il soit noir est donc toujours $\dfrac{18}{37}\approx 0.4865$.**
   c. Les tirages sont indépendants, et le rouge et le noir ont la même probabilité ~p~. Les deux suites de onze tirages ont donc la même probabilité :

      $$p^{10}\times p=p^{11}\approx 0.00036$$

      **Le joueur a tort : après dix rouges, un onzième rouge est exactement aussi probable qu'un noir.** Ce qui était rare, c'était d'obtenir dix rouges de suite, et c'est déjà fait.

2.
   a. $Y_i$ vaut ~1~ avec la probabilité $p^{10}$ et ~0~ sinon, donc $E(Y_i)=p^{10}$. Par linéarité de l'espérance :

      $$E(N)=991\times p^{10}\approx 0.74$$

      **En moyenne, il y a environ ~0.74~ série de dix rouges par soirée**, où une suite de onze rouges compte pour deux séries.
   b. On a $P(Y_1=1)\times P(Y_2=1)=p^{10}\times p^{10}=p^{20}$. Les variables $Y_1$ et $Y_2$ valent toutes les deux ~1~ si les onze premiers tirages sont rouges : la probabilité est $p^{11}$. Or $p^{11}\neq p^{20}$, car ~0<p<1~. **Donc $Y_1$ et $Y_2$ ne sont pas indépendantes.** Le calcul de $E(N)$ reste juste, car la linéarité de l'espérance n'a pas besoin de l'indépendance.
   c. Si le rouge sort, la série en cours s'allonge de ~1~ ; sinon, elle repart de ~0~ :

      ```python
      from random import random

      def serie():
          rouges = 0
          for i in range(1000):
              if random() < 18/37:
                  rouges = rouges + 1
                  if rouges == 10:
                      return 1
              else:
                  rouges = 0
          return 0

      s = 0
      for j in range(10000):
          s = s + serie()
      print(s / 10000)
      ```

      Une exécution a affiché `0.3151` ; la valeur change à chaque fois, mais reste proche de ~0.32~. **Dans près d'une soirée sur trois, le rouge sort donc au moins une fois dix fois de suite : ce n'est pas si rare.**

      Le programme estime la probabilité $P(N\geqslant 1)$, et non $E(N)$. Les séries arrivent souvent par paquets : si le rouge sort douze fois de suite, ~N~ augmente de ~3~. Les soirées où il y en a, on en compte donc souvent plusieurs, ce qui explique que $E(N)$ soit plus grande que cette probabilité.

3.
   a. On répète ~n~ fois la même épreuve de façon indépendante et $R_n$ compte les rouges : $R_n$ suit la loi $\mathcal{B}(n\,;p)$, d'espérance ~np~. Par linéarité de l'espérance :

      $$E(T_n)=\dfrac{10+np}{n+10}=\dfrac{10+\dfrac{18n}{37}}{n+10}$$

      | $n$ | $E(T_n)$ |
      | --- | --- |
      | $100$ | $\approx 0.5332$ |
      | $1\,000$ | $\approx 0.4916$ |
      | $10\,000$ | $\approx 0.4870$ |

   b. On divise le numérateur et le dénominateur par ~n~ :

      $$E(T_n)=\dfrac{\dfrac{10}{n}+p}{1+\dfrac{10}{n}}$$

      Or $\lim\limits_{n \to +\infty} \dfrac{10}{n} = 0$. Par limites de somme et de quotient, **la limite de $E(T_n)$ est $p=\dfrac{18}{37}$.**
   c. Parmi les ~n~ tirages suivants, il y a en moyenne ~np~ rouges et ~np~ noirs, car les deux couleurs ont la même probabilité. **En moyenne, le rouge garde donc ses ~10~ sorties d'avance** : le noir ne rattrape pas son retard. Si la fréquence du rouge se rapproche de ~p~, c'est que cette avance est divisée par un nombre de tirages de plus en plus grand : **elle n'est pas rattrapée, elle est diluée.**

4.
   a. $S_n$ suit la loi $\mathcal{B}(n\,;p)$, donc $V(S_n)=np(1-p)$. De plus, $V(F_n)=\dfrac{1}{n^2}\times V(S_n)=\dfrac{p(1-p)}{n}$. On a :

      $$p(1-p)=\dfrac{18}{37}\times\dfrac{19}{37}=\dfrac{342}{1\,369}\approx 0.2498$$

      **L'écart type de $S_n$ est $\sqrt{n}\times\sqrt{p(1-p)}$ et celui de $F_n$ est $\dfrac{\sqrt{p(1-p)}}{\sqrt{n}}$.** Or $\sqrt{n}$ tend vers $+\infty$ quand ~n~ tend vers $+\infty$, et $\sqrt{p(1-p)}$ est un nombre strictement positif qui ne dépend pas de ~n~. **Donc l'écart type de $S_n$ tend vers $+\infty$, et celui de $F_n$ tend vers ~0~.**
   b. L'écart $|k-np|$ est d'au plus ~10~ quand $d\leqslant 370$. L'écart de fréquence $\left|\dfrac{k}{n}-p\right|$ est d'au moins ~0.01~ quand $|k-np|\geqslant 0.01n$, c'est-à-dire quand $100d\geqslant 37n$ :

      ```python
      from math import comb

      def proba(n, k):
          a = comb(n, k) * 18**k * 19**(n-k)
          return a / 37**n

      def ecarts(n):
          s = 0
          t = 0
          for k in range(n + 1):
              d = abs(37*k - 18*n)
              if d <= 370:
                  s = s + proba(n, k)
              if 100 * d >= 37 * n:
                  t = t + proba(n, k)
          return s, t

      for n in [100, 1000]:
          s, t = ecarts(n)
          print(n, round(s, 3), round(t, 3))
      ```

      Le programme donne les deux premières lignes du tableau, et l'énoncé la troisième :

      | $n$ | nombre : écart d'au plus $10$ | fréquence : écart d'au moins $0.01$ |
      | --- | --- | --- |
      | $100$ | $0.955$ | $0.842$ |
      | $1\,000$ | $0.473$ | $0.527$ |
      | $10\,000$ | $0.159$ | $0.045$ |

   c. **La loi des grands nombres parle de la fréquence** : la probabilité qu'elle s'écarte de ~p~ d'au moins ~0.01~ tend vers ~0~. **Elle ne dit rien de tel du nombre de rouges** : au contraire, il est de plus en plus rare qu'il reste à moins de ~10~ sorties de ~np~. Rien n'oblige donc le noir à « rattraper son retard ».

5.
   a. On applique l'inégalité de Bienaymé-Tchebychev à $S_n$, d'espérance ~np~ et de variance $np(1-p)$, avec $\delta=\sqrt{n}$ :

      $$P(|S_n-np|\geqslant\sqrt{n})\leqslant\dfrac{np(1-p)}{n}=p(1-p)$$

      Or $p(1-p)=\dfrac{342}{1\,369}$ et $4\times342=1\,368<1\,369$. **Donc cette probabilité est strictement inférieure à $\dfrac{1}{4}$.** Les valeurs calculées par le programme sont plus de cinq fois plus petites : l'inégalité est vraie pour toutes les lois, mais elle est loin d'être précise.
   b. On applique la même inégalité à $F_n$, d'espérance ~p~ et de variance $\dfrac{p(1-p)}{n}$, avec $\delta=0.01$ :

      $$P(|F_n-p|\geqslant 0.01)\leqslant\dfrac{p(1-p)}{0.0001n}$$

      Il suffit que ce majorant soit inférieur ou égal à ~0.05~, c'est-à-dire :

      $$n\geqslant\dfrac{p(1-p)}{0.0001\times0.05}\approx 49\,963.5$$

      **L'inégalité garantit le résultat à partir de $n=49\,964$.** Ce n'est qu'une condition suffisante : d'après le tableau, ~0.045~ est déjà inférieur à ~0.05~ pour $n=10\,000$.

6. Dix rouges de suite sont rares avec une roulette équilibrée. **Ils peuvent donc faire soupçonner que la roulette favorise le rouge**, et ce serait une raison de miser sur le rouge, pas sur le noir.
