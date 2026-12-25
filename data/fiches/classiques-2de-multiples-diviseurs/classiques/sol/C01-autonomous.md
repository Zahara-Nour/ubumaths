L'idée est d'écrire chaque puissance de ~10~ comme un multiple de ~9~ (ou de ~11~), plus ou moins ~1~, puis de mettre à part tout ce qui est multiple.

1. On note ~N~ le nombre $\overline{abcd}$ et ~S=a+b+c+d~ la somme de ses chiffres. Comme ~1000=999+1~, ~100=99+1~ et ~10=9+1~ :

   $$\begin{align*} N &= 1000a+100b+10c+d \\ &= 999a+99b+9c+a+b+c+d \\ &= 9(111a+11b+c)+S \end{align*}$$

   On note ~A=111a+11b+c~. C'est un entier, et ~N=9A+S~.

   **Premier sens.** Si ~S~ est un multiple de ~9~, il existe un entier ~k~ tel que ~S=9k~. Alors ~N=9A+9k=9(A+k)~ : ~N~ est un multiple de ~9~.

   **Second sens.** Si ~N~ est un multiple de ~9~, il existe un entier ~k~ tel que ~N=9k~. Alors ~S=9k-9A=9(k-A)~ : ~S~ est un multiple de ~9~.

   Donc **~N~ est un multiple de ~9~ si et seulement si ~S~ est un multiple de ~9~**.

2.
   a. Cette fois, on écrit ~1000=1001-1~, ~100=99+1~ et ~10=11-1~, avec ~1001=11*91~ et ~99=11*9~ :

      $$\begin{align*} N &= (1001-1)a+(99+1)b+(11-1)c+d \\ &= 1001a+99b+11c-a+b-c+d \\ &= 11(91a+9b+c)+T \end{align*}$$

      Si ~T~ est un multiple de ~11~, alors ~N~ est la somme de deux multiples de ~11~, donc un multiple de ~11~.

      Si ~N~ est un multiple de ~11~, alors ~T=N-11(91a+9b+c)~ est la différence de deux multiples de ~11~, donc un multiple de ~11~.

      Donc **~N~ est un multiple de ~11~ si et seulement si ~T~ est un multiple de ~11~**.

   b. Pour ~9174~, on trouve ~T=-9+1-7+4=-11~. Or ~-11=11*(-1)~, donc **~9174~ est un multiple de ~11~**. En effet, ~9174=11*834~.

3. **Critère par ~9~.** La somme des chiffres est ~x+y+7~, comprise entre ~7~ et ~25~. Elle vaut ~9~ ou ~18~, donc ~x+y=2~ ou ~x+y=11~.

   **Critère par ~11~.** Ici ~T=-5+x-y+2=x-y-3~, compris entre ~-12~ et ~6~. Il vaut ~0~ ou ~-11~, donc ~x-y=3~ ou ~x-y=-8~.

   On étudie les quatre cas, en remplaçant ~x~ par ~y+3~ ou par ~y-8~ :

   - ~x=y+3~ et ~x+y=2~ : ~2y+3=2~, impossible car ~y~ est un entier ;
   - ~x=y+3~ et ~x+y=11~ : ~2y+3=11~, donc ~y=4~ et ~x=7~ ;
   - ~x=y-8~ et ~x+y=2~ : ~2y-8=2~, donc ~y=5~ et ~x=-3~, impossible pour un chiffre ;
   - ~x=y-8~ et ~x+y=11~ : ~2y-8=11~, impossible car ~y~ est un entier.

   Un seul cas convient : **le nombre est ~5742~**. On vérifie : ~5742=9*638~ et ~5742=11*522~.

4.
   a. ~7352-2357=4995~, et ~4+9+9+5=27~. La somme de tous les chiffres de la différence est un multiple de ~9~. Si on cache par exemple le ~4~, on annonce ~23~, et ~27-23=4~.
   b. **Méthode.** Le magicien cherche le chiffre non nul qu'il faut ajouter au nombre annoncé pour obtenir un multiple de ~9~.

      **Preuve.** Les deux nombres ont les mêmes chiffres, donc la même somme de chiffres ~S~. D'après le calcul de la question 1), il existe deux entiers ~k~ et ~m~ tels que les deux nombres soient ~9k+S~ et ~9m+S~. Leur différence est :

      $$(9k+S)-(9m+S)=9(k-m)$$

      C'est un multiple de ~9~. D'après le critère, la somme de ses chiffres est aussi un multiple de ~9~. Le nombre annoncé et le chiffre caché ont donc pour somme un multiple de ~9~. Deux multiples de ~9~ différents ont au moins ~9~ d'écart, et le chiffre caché est compris entre ~1~ et ~9~ : une seule valeur convient.

   c. Si la somme annoncée est un multiple de ~9~, le chiffre caché pourrait être ~0~ ou ~9~, et le magicien ne pourrait pas choisir. En interdisant ~0~, il sait que c'est ~9~.
