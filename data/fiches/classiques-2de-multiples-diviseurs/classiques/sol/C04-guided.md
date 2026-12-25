Un nombre qui n'est pas premier a toujours un petit diviseur premier. C'est pourquoi il suffit de barrer les multiples de quelques nombres.

1.
   a. Les nombres premiers sont en gras. Tous les autres sont à barrer.

      | Col. 1 | Col. 2 | Col. 3 | Col. 4 | Col. 5 | Col. 6 |
      | --- | --- | --- | --- | --- | --- |
      | $1$ | $\mathbf{2}$ | $\mathbf{3}$ | $4$ | $\mathbf{5}$ | $6$ |
      | $\mathbf{7}$ | $8$ | $9$ | $10$ | $\mathbf{11}$ | $12$ |
      | $\mathbf{13}$ | $14$ | $15$ | $16$ | $\mathbf{17}$ | $18$ |
      | $\mathbf{19}$ | $20$ | $21$ | $22$ | $\mathbf{23}$ | $24$ |
      | $25$ | $26$ | $27$ | $28$ | $\mathbf{29}$ | $30$ |
      | $\mathbf{31}$ | $32$ | $33$ | $34$ | $35$ | $36$ |
      | $\mathbf{37}$ | $38$ | $39$ | $40$ | $\mathbf{41}$ | $42$ |
      | $\mathbf{43}$ | $44$ | $45$ | $46$ | $\mathbf{47}$ | $48$ |
      | $49$ | $50$ | $51$ | $52$ | $\mathbf{53}$ | $54$ |
      | $55$ | $56$ | $57$ | $58$ | $\mathbf{59}$ | $60$ |
      | $\mathbf{61}$ | $62$ | $63$ | $64$ | $65$ | $66$ |
      | $\mathbf{67}$ | $68$ | $69$ | $70$ | $\mathbf{71}$ | $72$ |
      | $\mathbf{73}$ | $74$ | $75$ | $76$ | $77$ | $78$ |
      | $\mathbf{79}$ | $80$ | $81$ | $82$ | $\mathbf{83}$ | $84$ |
      | $85$ | $86$ | $87$ | $88$ | $\mathbf{89}$ | $90$ |
      | $91$ | $92$ | $93$ | $94$ | $95$ | $96$ |
      | $\mathbf{97}$ | $98$ | $99$ | $100$ | $\mathbf{101}$ | $102$ |
      | $\mathbf{103}$ | $104$ | $105$ | $106$ | $\mathbf{107}$ | $108$ |
      | $\mathbf{109}$ | $110$ | $111$ | $112$ | $\mathbf{113}$ | $114$ |
      | $115$ | $116$ | $117$ | $118$ | $119$ | $120$ |

   b. Il reste **~30~ nombres premiers** : ~2~, ~3~, ~5~, ~7~, ~11~, ~13~, ~17~, ~19~, ~23~, ~29~, ~31~, ~37~, ~41~, ~43~, ~47~, ~53~, ~59~, ~61~, ~67~, ~71~, ~73~, ~79~, ~83~, ~89~, ~97~, ~101~, ~103~, ~107~, ~109~, ~113~.

2.
   a. ~91=7*13~, donc ~d=7~ et ~q=13~.
   b. Comme ~d<=q~ et que ~d~ est positif, ~d*d<=d*q~, c'est-à-dire ~d^2<=n~. Or ~n<=120~, donc ~d^2<=120~. Comme ~11^2=121~, le nombre ~d~ est plus petit que ~11~. C'est un entier, donc ~d<=10~.
   c. L'entier ~d~ est supérieur ou égal à ~2~, donc il a un diviseur premier. Ce diviseur est inférieur ou égal à ~d~, donc à ~10~ : c'est ~2~, ~3~, ~5~ ou ~7~. Comme il divise ~d~ et que ~d~ divise ~n~, il divise aussi ~n~. Donc ~n~ est un multiple de ~2~, de ~3~, de ~5~ ou de ~7~.

      Ce nombre ~n~ n'est pas premier, donc il est différent de ~2~, ~3~, ~5~ et ~7~ : il a été barré. **Tous les nombres non premiers sont donc barrés quand on a fini avec ~7~.** Ceux qui restent sont premiers.

3.
   a. À partir de la deuxième ligne, les nombres premiers sont seulement dans **les colonnes ~1~ et ~5~**.
   b. Soit ~p~ un nombre premier, avec ~p>=5~. Il est dans l'une des six colonnes. On élimine quatre d'entre elles :

      - ~6k+2=2(3k+1)~, ~6k+4=2(3k+2)~ et ~6k+6=2(3k+3)~ sont des multiples de ~2~ ;
      - ~6k+3=3(2k+1)~ est un multiple de ~3~.

      Un nombre premier ~p>=5~ n'est ni un multiple de ~2~, ni un multiple de ~3~. **Il s'écrit donc ~6k+1~ ou ~6k+5~.**

   c. **Non.** Par exemple, ~25=6*4+1~ et ~35=6*5+5~, mais ~25=5*5~ et ~35=5*7~ ne sont pas premiers. Un seul de ces contre-exemples suffit.
   d. D'après la question b), ~p~ s'écrit ~6k+1~ ou ~6k+5~.

      Si ~p=6k+1~, alors ~p+2=6k+3=3(2k+1)~ est un multiple de ~3~ plus grand que ~3~ : il n'est pas premier. Ce cas est impossible.

      Donc ~p=6k+5~, et ~p+1=6k+6=6(k+1)~. **Le nombre ~p+1~ est un multiple de ~6~.** Par exemple, ~12~ est entre ~11~ et ~13~.

4.
   a. ~5^2-1=24~, ~7^2-1=48=24*2~ et ~11^2-1=120=24*5~ : ce sont bien des multiples de ~24~.
   b. D'après la question 3) b), ~p~ s'écrit ~6k+1~ ou ~6k+5~. Dans le premier cas, on prend ~m=k~. Dans le second, on remarque que ~6k+5=6(k+1)-1~, et on prend ~m=k+1~.
   c. **Premier cas : ~p=6m+1~.**

      $$\begin{align*} p^2-1 &= (6m+1)(6m+1)-1 \\ &= 36m^2+6m+6m+1-1 \\ &= 36m^2+12m \\ &= 12m(3m+1) \end{align*}$$

      **Second cas : ~p=6m-1~.**

      $$\begin{align*} p^2-1 &= (6m-1)(6m-1)-1 \\ &= 36m^2-6m-6m+1-1 \\ &= 36m^2-12m \\ &= 12m(3m-1) \end{align*}$$

   d. **Si ~m~ est pair**, les produits ~m(3m+1)~ et ~m(3m-1)~ sont des multiples de ~m~, donc ils sont pairs.

      **Si ~m~ est impair**, il existe un entier ~r~ tel que ~m=2r+1~. Alors ~3m+1=6r+4=2(3r+2)~ et ~3m-1=6r+2=2(3r+1)~ sont pairs, donc les deux produits aussi.

      Dans tous les cas, il existe un entier ~s~ tel que le produit soit égal à ~2s~. Alors ~p^2-1=12*2s=24s~. **Pour tout nombre premier ~p>=5~, le nombre ~p^2-1~ est un multiple de ~24~.**

5.
   a. On essaie ~2~, ~3~, ~5~, ~7~, ~11~, ~13~, et ainsi de suite. Les divisions ne tombent pas juste, jusqu'à ~43~ : ~2021=43*47~. **~2021~ n'est pas premier.**
   b. Si ~2027~ n'était pas premier, on pourrait écrire ~2027=d*q~ avec ~1<d<=q~, donc ~d^2<=2027~. Comme ~47^2=2209~ dépasse ~2027~, on aurait ~d<47~. Alors ~2027~ aurait un diviseur premier plus petit que ~47~.

      Il suffit donc d'essayer **les ~14~ nombres premiers de ~2~ à ~43~**. Les restes des divisions de ~2027~ par ~2~, ~3~, ~5~, ~7~, ~11~, ~13~ et ~17~ sont ~1~, ~2~, ~2~, ~4~, ~3~, ~12~ et ~4~. Les restes par ~19~, ~23~, ~29~, ~31~, ~37~, ~41~ et ~43~ sont ~13~, ~3~, ~26~, ~12~, ~29~, ~18~ et ~6~.

      Aucun reste n'est nul : **~2027~ est premier**.

6.
   a. Si on trouve un diviseur, `n` n'est pas premier. Si la boucle se termine sans en trouver, `n` est premier.

      ```python
      def est_premier(n):
          if n < 2:
              return False
          d = 2
          while d * d <= n:
              if n % d == 0:
                  return False
              d = d + 1
          return True


      def compte(N):
          c = 0
          for n in range(2, N + 1):
              if est_premier(n):
                  c = c + 1
          return c
      ```

   b. Si `n` n'est pas premier, il a un diviseur ~d~ tel que ~d^2<=n~, comme à la question 2) b). Si on n'a trouvé aucun diviseur quand `d * d` dépasse `n`, il n'y en a donc aucun autre que ~1~ et `n`.
   c. D'après la question 1) b), `compte(120)` renvoie `30`. L'ordinateur donne **`168` pour `compte(1000)`** et **`1229` pour `compte(10000)`**. De ~1~ à ~1000~, il y a ~16.8~ % de nombres premiers. De ~1~ à $10\,000$, il n'y en a plus que ~12.29~ %. Oui, ils deviennent plus rares.
