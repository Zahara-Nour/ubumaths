Tout repose sur le dernier chiffre du total : un code est valable quand ce total se termine par ~0~. Il suffit donc de regarder de combien une erreur change le total.

1.
   a. On sépare les chiffres multipliés par ~1~ et ceux multipliés par ~3~ :

      - multipliés par ~1~ : ~2+4+1+5+0+2=14~ ;
      - multipliés par ~3~ : ~0+7+3+6+9+8=33~, et ~3*33=99~.

      Donc ~S=14+99=113~. Le premier multiple de ~10~ à partir de ~113~ est ~120~, et ~120-113=7~. **La clé est ~7~.**

   b. On fait le même calcul :

      - multipliés par ~1~ : ~2+4+2+5+0+2=15~ ;
      - multipliés par ~3~ : ~0+7+3+6+9+8=33~, et ~3*33=99~.

      Donc ~S=114~, et le total est ~114+7=121~. Ce n'est pas un multiple de ~10~ : **le code n'est pas valable**, il y a eu une erreur.

2.
   a. Les chiffres multipliés par ~1~ sont ~2~, ~0~, ~4~, ~3~, ~5~ et ~1~ : leur somme est ~15~. Les chiffres multipliés par ~3~ sont ~1~, ~x~, ~6~, ~0~, ~2~ et ~8~ : leur somme est ~17+x~. La clé est ~2~. Le total est donc :

      $$\begin{align*} 15+3(17+x)+2 &= 15+51+3x+2 \\ &= 68+3x \end{align*}$$

   b. On trouve :

      | $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $3x$ | $0$ | $3$ | $6$ | $9$ | $12$ |
      | Dernier chiffre | $0$ | $3$ | $6$ | $9$ | $2$ |

      | $x$ | $5$ | $6$ | $7$ | $8$ | $9$ |
      | --- | --- | --- | --- | --- | --- |
      | $3x$ | $15$ | $18$ | $21$ | $24$ | $27$ |
      | Dernier chiffre | $5$ | $8$ | $1$ | $4$ | $7$ |

   c. Le total ~68+3x~ doit se terminer par ~0~, donc ~3x~ doit se terminer par ~2~. D'après le tableau, une seule valeur convient : **~x=4~**. Le total est alors ~68+12=80~.

      Dans le tableau, les dix derniers chiffres sont tous différents : chaque chiffre de ~0~ à ~9~ apparait une fois et une seule. Quel que soit le code, une seule valeur de ~x~ donne donc un total qui se termine par ~0~. **On retrouve toujours le chiffre effacé.**

3.
   a. Les deux chiffres sont des entiers compris entre ~0~ et ~9~, donc leur différence ~t~ est un entier compris entre ~-9~ et ~9~. Il y a une erreur, donc les deux chiffres sont différents et ~t~ n'est pas nul.
   b. Un chiffre multiplié par ~1~ (ou la clé, qui est ajoutée telle quelle) change le total de ~t~. Un chiffre multiplié par ~3~ change le total de ~3t~.
   c. On étudie les deux cas.

      **Cas de ~t~.** Entre ~-9~ et ~9~, le seul multiple de ~10~ est ~0~. Or ~t~ n'est pas nul, donc ~t~ n'est pas un multiple de ~10~.

      **Cas de ~3t~.** Ce nombre est compris entre ~-27~ et ~27~, et il n'est pas nul. S'il était un multiple de ~10~, il vaudrait ~-20~, ~-10~, ~10~ ou ~20~. Mais aucun de ces nombres n'est un multiple de ~3~. Donc ~3t~ n'est pas un multiple de ~10~.

      Le vrai total est un multiple de ~10~. Si le nouveau total en était un aussi, leur différence serait un multiple de ~10~, ce qui est faux dans les deux cas. **Une erreur sur un seul chiffre est donc toujours repérée.**

   d. **Avec ~2~.** Si un chiffre multiplié par ~2~ vaut ~1~ et qu'il est lu ~6~, alors ~t=5~ et le total change de ~2*5=10~. Il reste un multiple de ~10~ : l'erreur passe inaperçue.

      **Avec ~5~.** Si un chiffre multiplié par ~5~ vaut ~1~ et qu'il est lu ~3~, alors ~t=2~ et le total change de ~5*2=10~. L'erreur passe inaperçue.

      Le coefficient ~3~ est donc un meilleur choix.

4.
   a. Le troisième chiffre est ~4~ (multiplié par ~1~) et le quatrième est ~7~ (multiplié par ~3~). Ils apportent ~4+3*7=25~ au total. Après l'échange, ils apportent ~7+3*4=19~. Le total diminue de ~6~ : il passe de ~120~ à ~114~. Ce n'est pas un multiple de ~10~, donc **l'erreur est repérée**.
   b. **Cas 1 : ~a~ est multiplié par ~1~ et ~b~ par ~3~.** Avant l'échange, ils apportent ~a+3b~. Après l'échange, ils apportent ~b+3a~. Le total change de :

      $$\begin{align*} (b+3a)-(a+3b) &= 2a-2b \\ &= 2(a-b) \end{align*}$$

      **Cas 2 : ~a~ est multiplié par ~3~ et ~b~ par ~1~.** Avant l'échange, ils apportent ~3a+b~. Après l'échange, ils apportent ~3b+a~. Le total change de :

      $$\begin{align*} (3b+a)-(3a+b) &= 2b-2a \\ &= 2(b-a) \end{align*}$$

   c. L'échange passe inaperçu si et seulement si le total change d'un multiple de ~10~. Les nombres ~2(a-b)~ et ~2(b-a)~ sont opposés : il suffit d'étudier le premier.

      Si ~2(a-b)~ est un multiple de ~10~, il existe un entier ~k~ tel que ~2(a-b)=10k~, donc ~a-b=5k~ : ~a-b~ est un multiple de ~5~. Or ~a-b~ est compris entre ~-9~ et ~9~, et il n'est pas nul. Donc ~a-b=5~ ou ~a-b=-5~ : l'écart est ~5~.

      Réciproquement, si l'écart est ~5~, le total change de ~10~ ou de ~-10~ : il reste un multiple de ~10~.

      **L'échange passe inaperçu si et seulement si l'écart entre les deux chiffres est ~5~.** Par exemple, ~1~ et ~6~ échangés, ou ~2~ et ~7~ échangés, passent inaperçus.

5.
   a. La fonction commence par le chiffre de droite, c'est-à-dire le douzième. Les chiffres de rang pair sont multipliés par ~3~, donc le premier coefficient utilisé est `3`. Ensuite, ~4-3=1~ et ~4-1=3~ : la ligne `coef = 4 - coef` fait alterner `3` et `1`.
   b. Après avoir utilisé le dernier chiffre, on l'enlève du nombre avec `n // 10`.

      ```python
      def cle(n):
          S = 0
          coef = 3
          while n > 0:
              S = S + coef * (n % 10)
              n = n // 10
              coef = 4 - coef
          return (10 - S % 10) % 10
      ```

   c. Quand `S` vaut `120`, `S % 10` vaut `0` et la fonction renvoie `10`, qui n'est pas un chiffre. Or ~120~ est déjà un multiple de ~10~ : la clé doit être ~0~. Le dernier `% 10` transforme `10` en `0`, et il ne change pas les nombres de `1` à `9`.
