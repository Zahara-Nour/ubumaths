On range les rangées par familles. Si toutes les familles, sauf celles des rangées unicolores, ont exactement ~p~ rangées, alors le nombre de rangées non unicolores est un multiple de ~p~.

1.
   a. Les rangées unicolores BBB et OOO forment chacune une famille d'une seule rangée. Les six autres se regroupent en deux familles de trois rangées : BBO, BOB, OBB d'une part, et OOB, OBO, BOO d'autre part. **Il y a ~4~ familles, donc ~4~ colliers.**

   b. La famille de BBOO est BBOO, BOOB, OOBB, OBBO : elle contient ~4~ rangées. Décaler BOBO donne OBOB, puis de nouveau BOBO : sa famille ne contient que ~2~ rangées.

      **Des familles de rangées non unicolores peuvent donc avoir des tailles différentes.** D'ailleurs, il y a $2^4-2=14$ rangées non unicolores de ~4~ perles, et ~14~ n'est pas un multiple de ~4~. Remarquons que ~4~ n'est pas premier.

2.
   a. Le décalage de ~p~ redonne la rangée de départ. Il y a donc au moins un entier qui convient entre ~1~ et ~p~, et on prend le plus petit.

   b. Le décalage de ~s~ ne change pas la rangée. En le répétant ~q~ fois, on ne la change toujours pas : le décalage de $s\times q$ redonne la rangée de départ. Or décaler de ~p~, c'est décaler de $s\times q$, puis de ~r~. Le décalage de ~p~ redonne la rangée de départ, donc **le décalage de ~r~ aussi**.

      Si ~r~ n'était pas nul, ce serait un entier convenable, compris entre ~1~ et ~s-1~, donc plus petit que ~s~. C'est impossible, car ~s~ est le plus petit. **Donc ~r=0~.**

      Ainsi $p=s\times q$ : ~s~ est un diviseur de ~p~. Comme ~p~ est premier, **~s=1~ ou ~s=p~**.

   c. Si ~s=1~, décaler de ~1~ ne change pas la rangée. La première perle a donc la même couleur que la deuxième, la deuxième la même que la troisième, et ainsi de suite : toutes les perles ont la même couleur. Réciproquement, décaler une rangée unicolore ne la change pas, donc ~s=1~.

      **La famille d'une rangée unicolore contient une seule rangée.**

   d. Supposons que les décalages de ~i~ et de ~j~ donnent la même rangée, avec $0\leqslant i<j\leqslant p-1$. On décale encore ces deux rangées égales de ~p-i~. La première a été décalée de ~p~ en tout : c'est la rangée de départ. La seconde a été décalée de ~p+(j-i)~ en tout, c'est-à-dire de ~j-i~, puisqu'un décalage de ~p~ ne change rien.

      Le décalage de ~j-i~ redonne donc la rangée de départ, avec $1\leqslant j-i<p$. C'est impossible, car ~p~ est le plus petit entier qui convient. Les ~p~ rangées sont donc toutes différentes.

      Décaler de ~p~ ou plus n'apporte aucune rangée nouvelle. **La famille contient exactement ~p~ rangées.**

3.
   a. Une rangée est un ~p~-uplet d'éléments d'un ensemble à ~a~ éléments : **il y a $a^p$ rangées**. Parmi elles, ~a~ sont unicolores, une par couleur : **il y en a donc $a^p-a$ qui ne sont pas unicolores**.

      Ces $a^p-a$ rangées sont réparties en familles sans élément commun, car chaque rangée appartient à une seule famille. D'après la question 2), chacune de ces familles contient exactement ~p~ rangées. Le nombre $a^p-a$ est donc ~p~ fois le nombre de ces familles : **~p~ divise $a^p-a$**. C'est le petit théorème de Fermat.

   b. Un collier correspond à une famille. Il y a ~a~ familles de rangées unicolores, et $\dfrac{a^p-a}{p}$ familles de ~p~ rangées. **Le nombre de colliers est donc $\dfrac{a^p-a}{p}+a$.**

      Pour ~p=5~ et ~a=3~ :

      $$\dfrac{3^5-3}{5}+3=\dfrac{240}{5}+3=48+3=51$$

      **Il y a ~51~ colliers de ~5~ perles avec ~3~ couleurs.**

   c. On met ~a~ en facteur :

      $$a^p-a=a\times(a^{p-1}-1)$$

      Le nombre premier ~p~ divise ce produit. Il divise donc ~a~ ou $a^{p-1}-1$. Comme il ne divise pas ~a~, **il divise $a^{p-1}-1$**.

4.
   a. Si ~n~ était premier, il diviserait $2^n-2$, d'après la question 3) a) avec ~a=2~. Donc, **si ~n~ ne divise pas $2^n-2$, alors ~n~ n'est pas premier**.

      Pour ~n=9~, $2^9-2=510$ et $510=9\times56+6$. Le reste n'est pas nul, donc ~9~ ne divise pas ~510~ : **~9~ n'est pas premier**. On l'a montré sans chercher de diviseur.

   b. Le reste de $2^{341}$ dans la division par ~341~ est ~2~. Il existe donc un entier ~q~ tel que $2^{341}=341\times q+2$, et $2^{341}-2=341\times q$. **Le nombre ~341~ divise $2^{341}-2$ : il réussit le test.**

   c. On calcule $11\times31=341$ : le nombre ~341~ n'est pas premier, et pourtant il réussit le test. **Un nombre qui réussit le test n'est pas forcément premier** : la réciproque du théorème est fausse.

      Le test ne se trompe jamais quand il répond « non premier », mais il ne permet pas de répondre « premier ».

5.
   a. Chaque fois que l'on rencontre une rangée qui n'est dans aucune famille déjà vue, on compte un collier de plus, puis on note toutes les rangées de sa famille.

      ```python
      from itertools import product

      def colliers(p, a):
          vues = set()
          total = 0
          for x in product(range(a), repeat=p):
              if x not in vues:
                  total = total + 1
                  for k in range(p):
                      vues.add(x[k:] + x[:k])
          return total

      print(colliers(5, 3))
      ```

      Le programme affiche **~51~**, comme à la question 3) b).

   b. L'instruction `colliers(4, 2)` renvoie **~6~**. La formule donnerait $\dfrac{14}{4}+2=5.5$, qui n'est même pas un entier. Elle ne s'applique pas, car **~4~ n'est pas premier** : la famille de BOBO n'a que ~2~ rangées, et non ~4~.
