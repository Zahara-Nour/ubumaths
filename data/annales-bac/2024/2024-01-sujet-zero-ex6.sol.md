**Affirmation 1 : vraie.**

On calcule les termes un par un, à partir de $u_0=1$ :

$$u_1=\dfrac{1}{1+2}=\dfrac{1}{3}$$

Pour $u_2$, le dénominateur est $1+\dfrac{2}{3}=\dfrac{5}{3}$, donc :

$$u_2=\dfrac{1}{3}\times\dfrac{3}{5}=\dfrac{1}{5}$$

Pour $u_3$, le dénominateur est $1+\dfrac{2}{5}=\dfrac{7}{5}$, donc :

$$u_3=\dfrac{1}{5}\times\dfrac{5}{7}=\dfrac{1}{7}$$

Pour $u_4$, le dénominateur est $1+\dfrac{2}{7}=\dfrac{9}{7}$, donc :

$$u_4=\dfrac{1}{7}\times\dfrac{7}{9}=\dfrac{1}{9}.$$

**Affirmation 2 : vraie.**

Soit $\mathcal{P}(n)$ la propriété : $u_n=\dfrac{1}{2n+1}$. On la démontre par récurrence.

- **Initialisation.** $u_0=1$ et $\dfrac{1}{2\times0+1}=1$ : $\mathcal{P}(0)$ est vraie.
- **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n=\dfrac{1}{2n+1}$. On calcule d'abord le dénominateur de $u_{n+1}$ :

  $$1+2u_n=1+\dfrac{2}{2n+1}=\dfrac{2n+3}{2n+1}$$

  Donc :

  $$u_{n+1}=\dfrac{1}{2n+1}\times\dfrac{2n+1}{2n+3}=\dfrac{1}{2n+3}$$

  Comme $2(n+1)+1=2n+3$, $\mathcal{P}(n+1)$ est vraie.
- **Conclusion.** Pour tout entier naturel $n$, $u_n=\dfrac{1}{2n+1}$.

**Affirmation 3 : fausse.**

D'après l'affirmation 2, $\lim\limits_{n\to+\infty}u_n=0$, car $2n+1$ tend vers $+\infty$. Les termes de la suite finissent donc par être plus petits que $10^{-10}$.

Voici un tel terme. Pour $n=10^{10}$, on a $2n+1>10^{10}$. La fonction inverse est strictement décroissante sur $]0\,;\,+\infty[$, donc :

$$u_n=\dfrac{1}{2n+1}<\dfrac{1}{10^{10}}$$

Ce terme est strictement inférieur à $10^{-10}$ : la suite n'est pas minorée par $10^{-10}$.
