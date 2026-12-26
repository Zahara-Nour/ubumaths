L'idée : au lieu d'additionner les nombres un par un, on les groupe par paires qui ont toutes la même somme. Il suffit alors d'une multiplication.

1. On calcule les premières paires : ~1+100=101~, ~2+99=101~, ~3+98=101~. D'une paire à la suivante, le premier nombre augmente de ~1~ et le second diminue de ~1~ : la somme reste ~101~. Les ~100~ nombres forment ~50~ paires. Donc :

   $$1+2+3+\ldots+100=50\times101=5\,050$$

   **La somme des entiers de ~1~ à ~100~ est $5\,050$.**

2.
   a. Chaque escalier de ~n~ lignes compte ~S(n)~ carreaux. La ligne la plus longue d'un escalier compte ~n~ carreaux, et l'autre escalier y ajoute ~1~ carreau. Ensemble, les deux escaliers forment donc un rectangle de ~n~ lignes et ~n+1~ colonnes, sans trou. On compte ses carreaux de deux façons : $2\times S(n)=n(n+1)$. On divise par ~2~ :

      $$S(n)=\dfrac{n(n+1)}{2}$$

   b. On remplace ~n~ par $1\,000$ :

      $$S(1\,000)=\dfrac{1\,000\times1\,001}{2}=500\,500$$

      **La somme des entiers de ~1~ à $1\,000$ est $500\,500$.**

3. Au bout de ~n~ semaines, on a versé $1+2+\ldots+n$ euros : la tirelire contient ~S(n)~ euros.
   a. On calcule ~S(52)~ :

      $$S(52)=\dfrac{52\times53}{2}=1\,378$$

      **Au bout d'une année, la tirelire contient $1\,378$ €.**

   b. Le contenu de la tirelire augmente chaque semaine. On essaie plusieurs valeurs de ~n~, jusqu'à encadrer $1\,000$ :

      $$\begin{align*} S(40) &= \dfrac{40\times41}{2}=820 \\ S(44) &= \dfrac{44\times45}{2}=990 \\ S(45) &= \dfrac{45\times46}{2}=1\,035 \end{align*}$$

      Au bout de ~44~ semaines, il manque encore ~10~ €. **La tirelire contient au moins $1\,000$ € pour la première fois au bout de ~45~ semaines.**

   c. ~S(1)=1~, ~S(2)=1+2=3~ et ~S(3)=1+2+3=6~. Les différences sont ~3-1=2~, puis ~6-3=3~ : elles ne sont pas égales. **La suite ~S~ n'est pas arithmétique.** Ce qui est arithmétique, c'est la suite des sommes versées, ~1~, ~2~, ~3~, et ainsi de suite, de raison ~1~.

4.
   a. Chaque rang a ~2~ places de plus que le précédent : ~u(n+1)=u(n)+2~. La différence entre deux termes consécutifs est constante, donc la suite ~u~ est arithmétique, de raison ~2~ et de premier terme ~u(1)=20~. Pour aller du rang ~1~ au rang ~n~, on ajoute ~n-1~ fois le nombre ~2~ :

      $$\begin{align*} u(n) &= 20+2(n-1) \\ &= 20+2n-2 \\ &= 18+2n \end{align*}$$

      Alors ~u(30)=18+2*30=78~. **On a ~u(n)=18+2n~, et le dernier rang a ~78~ places.**

   b. On cherche les entiers ~n~ tels que ~u(n)>=50~ :

      $$\begin{align*} 18+2n &\geqslant 50 \\ 2n &\geqslant 32 \\ n &\geqslant 16 \end{align*}$$

      Vérification : ~u(16)=18+2*16=50~ et ~u(15)=18+2*15=48~. **Le premier rang qui a au moins ~50~ places est le rang ~16~.**

   c. On groupe le premier rang avec le dernier : ~20+78=98~ places. On groupe le deuxième avec l'avant-dernier : ~22+76=98~ places.

      D'une paire à la suivante, on avance d'un rang d'un côté, soit ~2~ places de plus. On recule d'un rang de l'autre côté, soit ~2~ places de moins. Le total de chaque paire est donc toujours ~98~ : c'est pour cela que la méthode fonctionne.

      Les ~30~ rangs forment ~15~ paires, et $15\times98=1\,470$. **L'amphithéâtre compte $1\,470$ places.**
