L'idée : au lieu d'additionner les nombres un par un, on les groupe par paires qui ont toutes la même somme. Il suffit alors d'une multiplication.

1.
   a. ~1+100=101~, ~2+99=101~ et ~3+98=101~. **On trouve toujours ~101~.** C'est normal : quand on passe à la paire suivante, le premier nombre augmente de ~1~ et le second diminue de ~1~.
   b. Chaque paire utilise ~2~ nombres, et $100\div2=50$. **On forme ~50~ paires.**
   c. Il y a ~50~ paires, et chacune a pour somme ~101~. Donc :

      $$1+2+3+\ldots+100=50\times101=5\,050$$

      **La somme des entiers de ~1~ à ~100~ est $5\,050$.**

2.
   a. L'escalier bleu compte ~1+2+3+4~ carreaux, c'est-à-dire ~S(4)~. L'escalier orange est le même, retourné : il compte aussi ~S(4)~ carreaux. Ensemble, ils forment un rectangle de ~4~ lignes et ~5~ colonnes, sans trou. Ce rectangle compte ~4*5~ carreaux. **Donc ~2*S(4)=4*5~.**
   b. Avec ~n~ lignes, la ligne la plus longue d'un escalier compte ~n~ carreaux. L'autre escalier y ajoute ~1~ carreau. Le rectangle a donc ~n~ lignes et ~n+1~ colonnes : $2\times S(n)=n\times(n+1)$. On divise par ~2~ :

      $$S(n)=\dfrac{n(n+1)}{2}$$

   c. On remplace ~n~ par ~100~, puis par $1\,000$ :

      $$\begin{align*} S(100) &= \dfrac{100\times101}{2}=5\,050 \\ S(1\,000) &= \dfrac{1\,000\times1\,001}{2}=500\,500 \end{align*}$$

      **On retrouve $5\,050$, et la somme des entiers de ~1~ à $1\,000$ est $500\,500$.**

3.
   a. On calcule ~S(52)~ :

      $$S(52)=\dfrac{52\times53}{2}=1\,378$$

      **Au bout d'une année, la tirelire contient $1\,378$ €.**

   b. On utilise la formule deux fois :

      $$\begin{align*} S(44) &= \dfrac{44\times45}{2}=990 \\ S(45) &= \dfrac{45\times46}{2}=1\,035 \end{align*}$$

      Le contenu de la tirelire augmente chaque semaine. Au bout de ~44~ semaines, il manque encore ~10~ €. **La tirelire contient au moins $1\,000$ € pour la première fois au bout de ~45~ semaines.**

   c. ~S(1)=1~, ~S(2)=1+2=3~ et ~S(3)=1+2+3=6~. On regarde les différences : ~3-1=2~, puis ~6-3=3~. La différence n'est pas constante. **La suite ~S~ n'est pas arithmétique.**

      Les sommes versées sont ~1~, ~2~, ~3~, et ainsi de suite : on verse chaque semaine ~1~ € de plus que la semaine précédente. La différence est constante. **La suite des versements est arithmétique, de raison ~1~.**

4.
   a. Chaque rang a ~2~ places de plus que le précédent : **~u(n+1)=u(n)+2~**. La différence entre deux termes consécutifs est constante, égale à ~2~. **La suite ~u~ est arithmétique, de raison ~2~.** Son premier terme est ~u(1)=20~.

      Pour aller du rang ~1~ au rang ~n~, on ajoute ~n-1~ fois le nombre ~2~ :

      $$\begin{align*} u(n) &= 20+2(n-1) \\ &= 20+2n-2 \\ &= 18+2n \end{align*}$$

      Alors ~u(30)=18+2*30=78~. **Le dernier rang a ~78~ places.**

   b. On cherche les entiers ~n~ tels que ~u(n)>=50~ :

      $$\begin{align*} 18+2n &\geqslant 50 \\ 2n &\geqslant 32 \\ n &\geqslant 16 \end{align*}$$

      Vérification : ~u(16)=18+2*16=50~ et ~u(15)=18+2*15=48~. **Le premier rang qui a au moins ~50~ places est le rang ~16~.**

   c. Le premier et le dernier rang ont ensemble ~20+78=98~ places. Le deuxième a ~22~ places et l'avant-dernier ~76~ : ensemble, ~22+76=98~ places.

      Quand on passe à la paire suivante, on avance d'un rang d'un côté : ~2~ places de plus. On recule d'un rang de l'autre côté : ~2~ places de moins. Le total ne change pas. **Chaque paire de rangs a ~98~ places.**

   d. Les ~30~ rangs forment ~15~ paires, et $15\times98=1\,470$. **L'amphithéâtre compte $1\,470$ places.**
