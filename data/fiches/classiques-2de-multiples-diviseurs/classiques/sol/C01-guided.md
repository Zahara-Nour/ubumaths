L'idée est d'écrire chaque puissance de ~10~ comme un multiple de ~9~, plus ~1~. Tout ce qui est multiple de ~9~ se met à part, et il reste la somme des chiffres.

1.
   a. On développe, puis on regroupe les multiples de ~9~ :

      $$\begin{align*} 4518 &= 4\times999+5\times99+1\times9 \\ &\ \ \ +4+5+1+8 \\ &= 9\times(4\times111+5\times11+1)+18 \\ &= 9\times500+18 \end{align*}$$

      Les deux nombres manquants sont **~500~ et ~18~**.

   b. ~9*500~ est un multiple de ~9~, et ~18=9*2~ aussi. La somme de deux multiples de ~9~ est un multiple de ~9~, donc **~4518~ est un multiple de ~9~**. Plus précisément, ~4518=9*502~.

2.
   a. On remplace ~1000~ par ~999+1~, ~100~ par ~99+1~ et ~10~ par ~9+1~ :

      $$\begin{align*} N &= 1000a+100b+10c+d \\ &= 999a+99b+9c+a+b+c+d \\ &= 9(111a+11b+c)+S \end{align*}$$

   b. On suppose que ~S~ est un multiple de ~9~ : il existe un entier ~k~ tel que ~S=9k~. Alors :

      $$\begin{align*} N &= 9(111a+11b+c)+9k \\ &= 9(111a+11b+c+k) \end{align*}$$

      Comme ~111a+11b+c+k~ est un entier, ~N~ est un multiple de ~9~.

   c. On suppose que ~N~ est un multiple de ~9~ : il existe un entier ~k~ tel que ~N=9k~. Alors :

      $$\begin{align*} S &= N-9(111a+11b+c) \\ &= 9k-9(111a+11b+c) \\ &= 9(k-111a-11b-c) \end{align*}$$

      Donc ~S~ est un multiple de ~9~. On a démontré les deux sens : **~N~ est un multiple de ~9~ si et seulement si ~S~ est un multiple de ~9~.**

      Pour ~3~, on écrit ~9(111a+11b+c)=3*3(111a+11b+c)~ : c'est aussi un multiple de ~3~. Le même raisonnement donne donc : **~N~ est un multiple de ~3~ si et seulement si ~S~ est un multiple de ~3~.**

   d. On note ~r~ le reste de la division de ~S~ par ~9~ : il existe un entier ~k~ tel que ~S=9k+r~, avec ~0<=r<9~. Alors :

      $$\begin{align*} N &= 9(111a+11b+c)+9k+r \\ &= 9(111a+11b+c+k)+r \end{align*}$$

      Comme ~0<=r<9~, le nombre ~r~ est aussi le reste de la division de ~N~ par ~9~. **Les deux restes sont égaux.**

      Pour ~7352~, la somme des chiffres est ~7+3+5+2=17~, et ~17=9*1+8~. **Le reste de ~7352~ est ~8~.**

   e. Il suffit d'un contre-exemple. La somme des chiffres de ~16~ est ~1+6=7~, qui est un multiple de ~7~. Pourtant ~16~ n'est pas un multiple de ~7~, car ~16=7*2+2~. **L'affirmation est fausse.**

3.
   a. ~99=11*9~ et ~1001=11*91~ : ce sont bien des multiples de ~11~.
   b. On remplace ~1000~, ~100~ et ~10~ :

      $$\begin{align*} N &= (1001-1)a+(99+1)b+(11-1)c+d \\ &= 1001a+99b+11c-a+b-c+d \\ &= 11(91a+9b+c)+T \end{align*}$$

   c. Si ~T~ est un multiple de ~11~, alors ~N~ est la somme de deux multiples de ~11~ : c'est un multiple de ~11~.

      Réciproquement, si ~N~ est un multiple de ~11~, alors ~T=N-11(91a+9b+c)~ est la différence de deux multiples de ~11~ : c'est un multiple de ~11~.

      Donc **~N~ est un multiple de ~11~ si et seulement si ~T~ est un multiple de ~11~.**

   d. Pour ~9174~, on trouve ~T=-9+1-7+4=-11~. Or ~-11=11*(-1)~ est un multiple de ~11~, donc **~9174~ est un multiple de ~11~**. En effet, ~9174=11*834~.

      Pour $\overline{abba}$, on trouve ~T=-a+b-b+a=0~, qui est un multiple de ~11~. **Un nombre de la forme $\overline{abba}$ est toujours un multiple de ~11~.** Par exemple, ~3773=11*343~.

4.
   a. La somme des chiffres est ~5+x+y+2=x+y+7~. Comme ~x~ et ~y~ sont compris entre ~0~ et ~9~, cette somme est comprise entre ~7~ et ~25~. Elle est multiple de ~9~ : elle vaut donc ~9~ ou ~18~. Ainsi **~x+y=2~ ou ~x+y=11~**.
   b. Ici ~T=-5+x-y+2=x-y-3~. Comme ~x-y~ est compris entre ~-9~ et ~9~, le nombre ~T~ est compris entre ~-12~ et ~6~. Les seuls multiples de ~11~ possibles sont ~0~ et ~-11~. Si ~x-y-3=0~, alors ~x-y=3~. Si ~x-y-3=-11~, alors ~x-y=-8~. Donc **~x-y=3~ ou ~x-y=-8~**.
   c. On exprime ~x~ en fonction de ~y~, puis on remplace dans la somme.

      - Cas ~x=y+3~ et ~x+y=2~ : ~2y+3=2~, donc ~2y=-1~. Impossible, car ~y~ est un entier.
      - Cas ~x=y+3~ et ~x+y=11~ : ~2y+3=11~, donc ~y=4~ et ~x=7~.
      - Cas ~x=y-8~ et ~x+y=2~ : ~2y-8=2~, donc ~y=5~ et ~x=-3~. Impossible, car un chiffre n'est pas négatif.
      - Cas ~x=y-8~ et ~x+y=11~ : ~2y-8=11~, donc ~2y=19~. Impossible, car ~y~ est un entier.

      Un seul cas convient : **le nombre est ~5742~**. On vérifie : ~5742=9*638~ et ~5742=11*522~.

5.
   a. ~7352-2357=4995~, et ~4+9+9+5=27~.
   b. Les deux nombres sont écrits avec les mêmes chiffres : ils ont la même somme de chiffres ~S~. D'après la question 2), chacun est la somme d'un multiple de ~9~ et de ~S~. Il existe donc deux entiers ~k~ et ~m~ tels que les deux nombres soient ~9k+S~ et ~9m+S~. Leur différence est :

      $$(9k+S)-(9m+S)=9(k-m)$$

      **La différence est donc toujours un multiple de ~9~.**

   c. La différence est un multiple de ~9~, donc la somme de tous ses chiffres aussi. Le magicien cherche le chiffre non nul qu'il faut ajouter au nombre annoncé pour obtenir un multiple de ~9~. Avec ~13~, le multiple de ~9~ suivant est ~18~, et ~18-13=5~ : **le chiffre caché est ~5~**. Le suivant, ~27~, demanderait d'ajouter ~14~, qui n'est pas un chiffre.
   d. Si la somme annoncée est un multiple de ~9~, le chiffre caché pourrait être ~0~ ou ~9~ : ajouter l'un ou l'autre donne encore un multiple de ~9~. Le magicien ne pourrait pas choisir. En interdisant ~0~, il sait que c'est ~9~.

6.
   a. ~4518=10*451+8~, donc `4518 % 10` vaut `8` (le chiffre des unités) et `4518 // 10` vaut `451` (le nombre sans son dernier chiffre).
   b. À chaque tour, on ajoute le chiffre des unités, puis on l'enlève du nombre.

      ```python
      def somme(n):
          s = 0
          while n > 0:
              s = s + n % 10
              n = n // 10
          return s
      ```

   c. D'après le critère, `n` est un multiple de `9` quand la somme de ses chiffres en est un. Le test est **`somme(n) % 9 == 0`** : le reste de la division par ~9~ doit être nul.
