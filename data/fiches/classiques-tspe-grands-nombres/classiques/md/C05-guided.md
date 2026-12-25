À la roulette, la bille s'arrête au hasard sur l'une des ~37~ cases : ~18~ rouges, ~18~ noires et une verte, le zéro. Les tirages sont indépendants. On note $p=\dfrac{18}{37}\approx 0.4865$ la probabilité que le rouge sorte.

Le rouge vient de sortir dix fois de suite. Un joueur mise alors sur le noir : « Le noir a du retard, il va bien finir par sortir ! » A-t-il raison ?

1. Le onzième tirage.
   a. Calculer la probabilité que dix tirages donnés soient tous rouges.
   b. Sachant que les dix premiers tirages sont rouges, quelle est la probabilité que le onzième soit noir ?
   c. Comparer la probabilité d'obtenir dix rouges puis un noir et celle d'obtenir onze rouges. Que répondre au joueur ?
2. Un évènement si rare ? Dans une soirée, on fait $1\,000$ tirages. Pour ~i~ allant de ~1~ à ~991~, on note $Y_i$ la variable aléatoire qui vaut ~1~ si les dix tirages numéro ~i~ à ~i+9~ sont tous rouges, et ~0~ sinon. On note $N=Y_1+Y_2+\ldots+Y_{991}$.
   a. Calculer $E(N)$.
   b. Calculer $P(Y_1=1)\times P(Y_2=1)$, puis la probabilité que $Y_1$ et $Y_2$ valent toutes les deux ~1~. Ces variables sont-elles indépendantes ? Cela remet-il en cause le calcul de $E(N)$ ?
   c. La fonction `serie()` simule une soirée et renvoie `1` si le rouge sort au moins une fois dix fois de suite, et `0` sinon. Compléter le programme et l'exécuter. Pourquoi le résultat n'est-il pas proche de $E(N)$ ?

      ```python
      from random import random

      def serie():
          rouges = 0
          for i in range(1000):
              if random() < 18/37:
                  rouges = .........
                  if rouges == 10:
                      return 1
              else:
                  rouges = .........
          return 0

      s = 0
      for j in range(10000):
          s = s + serie()
      print(s / 10000)
      ```

3. « La loi des grands nombres dit que le noir doit rattraper son retard. » Après les dix rouges, on fait encore ~n~ tirages. On note $R_n$ le nombre de rouges parmi ces ~n~ tirages, et $T_n=\dfrac{10+R_n}{n+10}$ la fréquence du rouge depuis le début.
   a. Exprimer $E(T_n)$ en fonction de ~n~, puis la calculer pour ~n=100~, $n=1\,000$ et $n=10\,000$.
   b. Déterminer la limite de $E(T_n)$ quand ~n~ tend vers $+\infty$.
   c. Au bout des dix rouges, le rouge a ~10~ sorties d'avance sur le noir. Combien en a-t-il, en moyenne, après ~n~ tirages de plus ? Le noir rattrape-t-il son retard ?
4. Écart en nombre, écart en fréquence. On oublie les dix rouges et on fait ~n~ tirages. On note $S_n$ le nombre de rouges et $F_n=\dfrac{S_n}{n}$ leur fréquence.
   a. Exprimer en fonction de ~n~ l'écart type de $S_n$ et celui de $F_n$. Déterminer leurs limites quand ~n~ tend vers $+\infty$.
   b. La fonction `ecarts(n)` renvoie la probabilité que $S_n$ s'écarte de ~np~ d'au plus ~10~, et celle que $F_n$ s'écarte de ~p~ d'au moins ~0.01~. On utilise l'entier `d`, égal à $|37k-18n|$, c'est-à-dire à $37\times|k-np|$. Compléter les deux conditions, puis exécuter le programme pour ~n=100~ et $n=1\,000$.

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
              if .........:
                  s = s + proba(n, k)
              if .........:
                  t = t + proba(n, k)
          return s, t
      ```

   c. Pour $n=10\,000$, on trouve environ ~0.159~ et ~0.045~. Que dit vraiment la loi des grands nombres ?
5. Avec l'inégalité de Bienaymé-Tchebychev.
   a. Montrer que $P(|S_n-np|\geqslant\sqrt{n})<\dfrac{1}{4}$ pour tout $n\geqslant 1$. Un programme donne entre ~0.042~ et ~0.046~ pour ~n=100~, $n=1\,000$ et $n=10\,000$. Commenter.
   b. À partir de quelle valeur de ~n~ cette inégalité garantit-elle que $P(|F_n-p|\geqslant 0.01)\leqslant 0.05$ ?
6. Et si l'on n'est pas sûr que la roulette soit bien équilibrée ? Que peuvent faire soupçonner dix rouges de suite ? Faut-il alors miser sur le noir ?
