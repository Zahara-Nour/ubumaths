Chaque récurrence se rédige en quatre temps : on nomme la propriété, on fait l'initialisation, puis l'hérédité, et on conclut.

1.
   a. ~S_1=1~, ~S_2=1+3=4~, ~S_3=4+5=9~ et ~S_4=9+7=16~. On reconnaît les carrés de ~1~, ~2~, ~3~ et ~4~ : on conjecture que ~S_n=n^2~.

   b. Le ~n~-ième nombre impair est ~2n-1~ ; le suivant est ~2(n+1)-1=2n+1~. Donc ~S_{n+1}=S_n+2n+1~.

      Pour tout entier ~n>=1~, on note $P(n)$ la propriété « ~S_n=n^2~ ».

      **Initialisation** : ~S_1=1~ et ~1^2=1~, donc $P(1)$ est vraie.

      **Hérédité** : soit ~n>=1~ un entier tel que $P(n)$ est vraie, c'est-à-dire ~S_n=n^2~. On veut démontrer $P(n+1)$, c'est-à-dire ~S_{n+1}=(n+1)^2~.

      $$\begin{align*} S_{n+1} &= S_n+2n+1 \\ &= n^2+2n+1 \\ &= (n+1)^2 \end{align*}$$

      Donc $P(n+1)$ est vraie.

      **Conclusion** : $P(1)$ est vraie et la propriété est héréditaire, donc, pour tout entier ~n>=1~, **~S_n=n^2~**.

2.
   a. On applique la relation avec ~n=0~, puis ~n=1~, ~n=2~ et ~n=3~ :

      $$\begin{align*} u_1 &= 2\times1-0+1=3 \\ u_2 &= 2\times3-1+1=6 \\ u_3 &= 2\times6-2+1=11 \\ u_4 &= 2\times11-3+1=20 \end{align*}$$

      | $n$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $u_n$ | $1$ | $3$ | $6$ | $11$ | $20$ |
      | $2^n$ | $1$ | $2$ | $4$ | $8$ | $16$ |
      | $u_n-2^n$ | $0$ | $1$ | $2$ | $3$ | $4$ |

      On conjecture que ~u_n=2^n+n~.

   b. Pour tout entier naturel ~n~, on note $P(n)$ la propriété « ~u_n=2^n+n~ ».

      **Initialisation** : ~u_0=1~ et ~2^0+0=1~, donc $P(0)$ est vraie.

      **Hérédité** : soit ~n~ un entier naturel tel que $P(n)$ est vraie, c'est-à-dire ~u_n=2^n+n~. On veut démontrer que ~u_{n+1}=2^{n+1}+n+1~.

      $$\begin{align*} u_{n+1} &= 2u_n-n+1 \\ &= 2(2^n+n)-n+1 \\ &= 2^{n+1}+2n-n+1 \\ &= 2^{n+1}+n+1 \end{align*}$$

      Donc $P(n+1)$ est vraie.

      **Conclusion** : $P(0)$ est vraie et la propriété est héréditaire, donc, pour tout entier naturel ~n~, **~u_n=2^n+n~**.

3. Le réel ~x>0~ est fixé. Pour tout entier naturel ~n~, on note $P(n)$ la propriété « ~(1+x)^n>=1+nx~ ».

   **Initialisation** : ~(1+x)^0=1~ et ~1+0*x=1~. On a bien ~1>=1~, donc $P(0)$ est vraie.

   **Hérédité** : soit ~n~ un entier naturel tel que $P(n)$ est vraie, c'est-à-dire ~(1+x)^n>=1+nx~. Comme ~1+x>0~, multiplier par ~1+x~ conserve le sens de l'inégalité :

   $$\begin{align*} (1+x)^{n+1} &\geqslant (1+nx)(1+x) \\ (1+x)^{n+1} &\geqslant 1+x+nx+nx^2 \\ (1+x)^{n+1} &\geqslant 1+(n+1)x+nx^2 \end{align*}$$

   Or ~nx^2>=0~, donc ~1+(n+1)x+nx^2>=1+(n+1)x~. Ainsi ~(1+x)^{n+1}>=1+(n+1)x~ : $P(n+1)$ est vraie.

   **Conclusion** : $P(0)$ est vraie et la propriété est héréditaire, donc, pour tout entier naturel ~n~, **~(1+x)^n>=1+nx~**.

4.
   a. On développe : ~10(10^n+1)-9=10^{n+1}+10-9=10^{n+1}+1~.

      Supposons $Q(n)$ vraie : il existe un entier ~k~ tel que ~10^n+1=9k~. Alors :

      $$\begin{align*} 10^{n+1}+1 &= 10\times9k-9 \\ &= 9(10k-1) \end{align*}$$

      Comme ~10k-1~ est un entier, ~10^{n+1}+1~ est divisible par ~9~ : $Q(n+1)$ est vraie. La propriété est donc héréditaire.

   b. On écrit ~10^n+1=(10^n-1)+2~. Le nombre ~10^n-1~ vaut ~0~ si ~n=0~ et s'écrit avec ~n~ chiffres ~9~ sinon : il est toujours divisible par ~9~. Le reste de la division de ~10^n+1~ par ~9~ est donc toujours ~2~, jamais ~0~ : $Q(n)$ n'est vraie pour aucun entier naturel ~n~.

      C'est l'**initialisation** qui est impossible : aucun rang ne convient pour commencer. Chaque domino ferait bien tomber le suivant, mais aucun ne tombe. L'hérédité seule ne démontre rien.
