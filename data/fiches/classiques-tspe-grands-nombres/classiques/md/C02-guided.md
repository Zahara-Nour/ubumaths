En 1978, George Sicherman invente deux dés curieux. Ils sont équilibrés et ont six faces :

| dé | faces |
| --- | --- |
| rouge | $1$ ; $2$ ; $2$ ; $3$ ; $3$ ; $4$ |
| bleu | $1$ ; $3$ ; $4$ ; $5$ ; $6$ ; $8$ |

On lance ces deux dés ensemble, de façon indépendante. On note ~R~ le numéro du dé rouge et ~B~ celui du dé bleu. Un dé **ordinaire** est équilibré et porte les numéros de ~1~ à ~6~.

1. La somme des deux dés.
   a. Dresser le tableau à double entrée de la somme ~R+B~, puis donner sa loi.
   b. Comparer avec la loi de la somme de deux dés ordinaires.
2. Un contrôle.
   a. Calculer $E(R)$ et $E(B)$, puis $V(R)$ et $V(B)$.
   b. En déduire $E(R+B)$ et $V(R+B)$. Vérifier que l'on trouve les mêmes valeurs pour la somme de deux dés ordinaires.
   c. Ce contrôle suffirait-il, à lui seul, à prouver que les deux sommes ont la même loi ?
3. Deviner les dés. Derrière un écran, un joueur lance toujours la même paire de dés : deux dés ordinaires, ou bien les deux dés de Sicherman.
   a. Il n'annonce que la somme, à chaque lancer. Peut-on deviner quelle paire il utilise, même après un million de lancers ?
   b. Calculer la probabilité d'obtenir un double, c'est-à-dire le même numéro sur les deux dés, avec chacune des deux paires.
   c. Le joueur dit maintenant aussi, à chaque lancer, s'il a obtenu un double. Peut-on deviner quelle paire il utilise ?
4. D'où viennent ces dés ? On code un dé par une fonction polynôme : on additionne les $x^k$, où ~k~ est le numéro de chacune des six faces. Un dé ordinaire est codé par $d(x)=x+x^2+x^3+x^4+x^5+x^6$. On note ~r(x)~ le code du dé rouge et ~b(x)~ celui du dé bleu.
   a. Vérifier que $r(x)=x+2x^2+2x^3+x^4$ et écrire ~b(x)~.
   b. On développe $r(x)\times b(x)$. Expliquer pourquoi le coefficient de $x^5$ est le nombre de façons d'obtenir la somme ~5~ avec les deux dés.
   c. On pose $q(x)=1-x+x^2$. Vérifier que $d(x)=r(x)\times q(x)$ et que $b(x)=d(x)\times q(x)$.
   d. En déduire que $r(x)\times b(x)=d(x)\times d(x)$, et retrouver le résultat de la question 1) b).
5. Y a-t-il d'autres paires ? On cherche toutes les paires de dés équilibrés à six faces, numérotées par des entiers supérieurs ou égaux à ~1~, dont la somme a la même loi que celle de deux dés ordinaires.
   a. Combien d'issues donnent la somme ~2~ ? En déduire que chaque dé a exactement une face ~1~.
   b. Montrer que le plus grand numéro de chaque dé n'apparaît que sur une face, et que la somme de ces deux plus grands numéros est ~12~.
   c. Dans le programme ci-dessous, `des(m)` renvoie la liste des dés qui ont une seule face `1` et une seule face `m`, leur plus grand numéro. L'instruction `choix(range(2, m), 4)` donne toutes les façons de choisir les quatre autres numéros, de `2` à `m - 1`, avec répétition possible. Compléter le programme, l'exécuter et conclure.

      ```python
      import itertools as it

      choix = it.combinations_with_replacement

      def des(m):
          liste = []
          for c in choix(range(2, m), 4):
              liste.append([1] + list(c) + [m])
          return liste

      def sommes(u, v):
          s = [a + b for a in u for b in v]
          return sorted(s)

      ordinaire = [1, 2, 3, 4, 5, 6]
      cible = .........
      for m in range(2, 7):
          for u in des(m):
              for v in des(.........):
                  if sommes(u, v) == cible:
                      print(u, v)
      ```
