L'idée d'Euclide : à partir de n'importe quelle liste finie de nombres premiers, on fabrique un entier dont les diviseurs premiers ne sont pas dans la liste.

1. On note ~d~ le plus petit diviseur de ~n~ strictement supérieur à ~1~. Par exemple, pour ~n=15~, ~d=3~.

   On suppose que ~d~ n'est pas premier. Il a alors un diviseur ~q~ tel que ~1<q<d~. Il existe des entiers ~s~ et ~t~ tels que ~n=d*s~ et ~d=q*t~. Donc ~n=q*t*s~ : ~q~ est un diviseur de ~n~.

   Ainsi ~q~ est un diviseur de ~n~ strictement supérieur à ~1~ et plus petit que ~d~. C'est impossible, car ~d~ est le plus petit. **Donc ~d~ est premier.** En particulier, tout entier supérieur ou égal à ~2~ a un diviseur premier.

2. On suppose qu'il n'y a qu'un nombre fini de nombres premiers. On note ~P~ leur produit et ~N=P+1~.

   Comme ~N>=2~, il a un diviseur premier ~p~, d'après la question 1). Ce nombre ~p~ est l'un des facteurs de ~P~, puisque ~P~ est le produit de tous les nombres premiers. Donc ~p~ divise ~P~ et ~N~.

   Il existe alors deux entiers ~a~ et ~b~ tels que ~N=p*a~ et ~P=p*b~. Donc ~1=N-P=p(a-b)~ : ~p~ divise ~1~. C'est impossible, car ~p>=2~.

   **Il y a donc une infinité de nombres premiers.**

3. Le nombre ~2~ est un facteur de ~A~, donc ~A~ est un multiple de ~2~. Alors ~A+2~ est la somme de deux multiples de ~2~ : c'est un multiple de ~2~ plus grand que ~2~, il n'est pas premier. De même, ~A+3~ est un multiple de ~3~ plus grand que ~3~ : il n'est pas premier.

   Plus généralement, soit ~k~ un entier compris entre ~2~ et ~101~. Il est l'un des facteurs de ~A~ : il existe un entier ~c~ tel que ~A=k*c~. Donc ~A+k=k(c+1)~ est un multiple de ~k~, et ~A+k>k~. Comme ~k>=2~, le nombre ~A+k~ n'est pas premier.

   **Les ~100~ entiers de ~A+2~ à ~A+101~ se suivent, et aucun n'est premier.** Il y a pourtant toujours un nombre premier plus loin, d'après la question 2).

4.
   a. Soit ~4m+1~ et ~4r+1~ deux nombres de cette forme. On développe leur produit :

      $$\begin{align*} (4m+1)(4r+1) &= 16mr+4m+4r+1 \\ &= 4(4mr+m+r)+1 \end{align*}$$

      Comme ~4mr+m+r~ est un entier naturel, **le produit est encore un multiple de ~4~, plus ~1~**.

   b. On suppose qu'il n'y a qu'un nombre fini de nombres premiers de la forme ~4m+3~. On note ~B~ leur produit et ~C=4B-1~. On remarque que ~C=4(B-1)+3~.

      **~C~ a un diviseur premier de la forme ~4m+3~.** En effet, ~C~ est impair, donc ses facteurs premiers sont impairs : chacun est de la forme ~4m+1~ ou ~4m+3~. Si tous étaient de la forme ~4m+1~, leur produit ~C~ serait aussi de cette forme, d'après la question a). Son reste dans la division par ~4~ serait ~1~. Or ce reste est ~3~ : c'est impossible.

      **Contradiction.** On note ~p~ ce diviseur premier. Il est l'un des facteurs de ~B~, donc il divise ~4B~. Il divise aussi ~C~, donc il divise ~4B-C=1~. C'est impossible, car ~p>=2~.

      **Il y a donc une infinité de nombres premiers de la forme ~4m+3~.**
