L'idée d'Euclide : à partir de n'importe quelle liste finie de nombres premiers, on fabrique un entier dont les diviseurs premiers ne sont pas dans la liste.

1.
   a. ~2*3+1=7~, ~2*3*5+1=31~ et ~2*3*5*7+1=211~.

      ~7~ est premier. ~31~ n'est multiple ni de ~2~, ni de ~3~, ni de ~5~, et ~7^2=49>31~ : il est premier. ~211~ n'est multiple ni de ~2~, ni de ~3~, ni de ~5~, ni de ~7~, ni de ~11~, ni de ~13~, et ~17^2=289>211~ : il est premier.

   b. On trouve $2\times3\times5\times7\times11\times13+1=30\,031$. Or $30\,031=59\times509$ : ce nombre n'est pas premier. C'est un contre-exemple : **l'affirmation est fausse**.

2.
   a. Pour ~n=15~, ~d=3~. Pour ~n=49~, ~d=7~. Pour ~n=13~, ~d=13~.
   b. Comme ~d~ divise ~n~, il existe un entier ~s~ tel que ~n=d*s~. Comme ~q~ divise ~d~, il existe un entier ~t~ tel que ~d=q*t~. Alors ~n=q*t*s~, et ~t*s~ est un entier : ~q~ est un diviseur de ~n~.
   c. ~q~ serait un diviseur de ~n~ strictement supérieur à ~1~ et plus petit que ~d~. Or ~d~ est le plus petit : c'est impossible. Donc ~d~ est premier.

      On a démontré que **tout entier supérieur ou égal à ~2~ a au moins un diviseur premier**.

3.
   a. ~N=P+1~ est supérieur ou égal à ~2~. D'après la question 2), il a un diviseur premier ~p~. La liste contient tous les nombres premiers, donc ~p~ est dans la liste. Comme ~P~ est le produit des nombres de la liste, ~p~ est l'un de ses facteurs : ~p~ divise ~P~.
   b. Il existe deux entiers ~a~ et ~b~ tels que ~N=p*a~ et ~P=p*b~. Donc ~N-P=p*a-p*b=p(a-b)~ : ~p~ divise ~N-P~. Or ~N-P=1~, et le seul diviseur positif de ~1~ est ~1~. Comme ~p>=2~, c'est impossible.
   c. En supposant qu'il y a un nombre fini de nombres premiers, on arrive à une contradiction. **Il y a donc une infinité de nombres premiers.**

4.
   a. On calcule étape par étape :

      - ~2+1=3~, qui est premier ;
      - ~2*3+1=7~, qui est premier ;
      - ~2*3*7+1=43~, qui est premier.

   b. **Premier nombre.** ~2*3*7*43+1=1807~. Il n'est multiple ni de ~2~, ni de ~3~, ni de ~5~, ni de ~7~, ni de ~11~, et ~1807=13*139~. On garde **~13~**.

      **Second nombre.** $2\times3\times7\times43\times13+1=23\,479$. On cherche à partir de ~53~, le premier nombre premier après ~50~ : $23\,479=53\times443$. On garde **~53~**.

   c. À chaque étape, les nombres déjà trouvés divisent tous leur produit. Si l'un d'eux divisait aussi ce produit plus ~1~, il diviserait leur différence, qui est ~1~ : c'est impossible, comme à la question 3) b). **Le nombre gardé est donc nouveau.**

      En revanche, la machine ne donne pas les nombres premiers dans l'ordre : ~13~ arrive après ~43~, et ~5~ n'est pas encore apparu.

5.
   a. ~120~ est un multiple de ~2~, de ~3~, de ~4~ et de ~5~. La somme de deux multiples d'un même nombre est un multiple de ce nombre. Donc ~122=120+2~ est un multiple de ~2~, ~123=120+3~ de ~3~, ~124=120+4~ de ~4~ et ~125=120+5~ de ~5~. Chacun a un diviseur autre que ~1~ et lui-même : aucun n'est premier.
   b. L'entier ~k~ est l'un des facteurs de ~A~ : il existe un entier ~c~ tel que ~A=k*c~. Donc ~A+k=k*c+k=k(c+1)~ : ~A+k~ est un multiple de ~k~.

      De plus, ~k>=2~ et ~A+k>k~. Donc ~k~ est un diviseur de ~A+k~, autre que ~1~ et ~A+k~. **~A+k~ n'est pas premier.**

   c. Les nombres vont de ~A+2~ à ~A+101~ : cela fait **~100~ entiers qui se suivent, dont aucun n'est premier**.

      Il n'y a pas de contradiction. La question 3) dit qu'il y a toujours un nombre premier plus loin ; elle ne dit pas qu'il est tout près.

6.
   a. Ce sont **~3~, ~7~, ~11~, ~19~ et ~23~** : ~3=4*0+3~, ~7=4*1+3~, ~11=4*2+3~, ~19=4*4+3~ et ~23=4*5+3~.
   b. On développe :

      $$\begin{align*} (4m+1)(4r+1) &= 16mr+4m+4r+1 \\ &= 4(4mr+m+r)+1 \end{align*}$$

      Comme ~4mr+m+r~ est un entier, le produit est un multiple de ~4~, plus ~1~.

   c. ~4(B-1)+3=4B-4+3=4B-1=C~.
   d. ~C=4(B-1)+3~ est impair, donc ses facteurs premiers sont impairs : chacun est de la forme ~4m+1~ ou ~4m+3~.

      On raisonne par l'absurde. Si tous étaient de la forme ~4m+1~, leur produit serait encore un multiple de ~4~, plus ~1~ : il suffit d'appliquer la question b) plusieurs fois. Le reste de ~C~ dans la division par ~4~ serait ~1~. Or, d'après la question c), ce reste est ~3~. C'est impossible.

      **~C~ a donc au moins un diviseur premier de la forme ~4m+3~.**

   e. On note ~p~ ce diviseur premier. Il est dans la liste, donc il divise ~B~, et aussi ~4B~. Il divise ~4B~ et ~C~, donc il divise leur différence ~4B-C=1~. C'est impossible, car ~p>=2~.

      **Il y a donc une infinité de nombres premiers de la forme ~4m+3~.**
