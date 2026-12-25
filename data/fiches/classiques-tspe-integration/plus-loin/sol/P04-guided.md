On raisonne par l'absurde : si $\pi$ est une fraction, les nombres $K_n$ sont des entiers strictement positifs qui tendent vers $0$, ce qui est impossible.

1.
   a. Une primitive de la fonction sinus est $x\mapsto-\cos(x)$ :

      $$I_0=\left[-\cos(x)\right]_0^{\pi}=1+1=2$$

      **$I_0=2$.**

   b. **Première intégration par parties.** On pose $u(x)=x(\pi-x)$ et $v'(x)=\sin(x)$. Alors $u'(x)=\pi-2x$ et $v(x)=-\cos(x)$. Les fonctions $u$ et $v$ sont dérivables, à dérivées continues. Comme $u(0)=u(\pi)=0$, le crochet est nul :

      $$I_1=\int_0^{\pi} (\pi-2x)\cos(x)\,\mathrm{d}x$$

      **Seconde intégration par parties.** On pose maintenant $u(x)=\pi-2x$ et $v'(x)=\cos(x)$. Alors $u'(x)=-2$ et $v(x)=\sin(x)$. Ces fonctions sont dérivables, à dérivées continues. Comme $\sin(0)=\sin(\pi)=0$, le crochet est encore nul :

      $$I_1=2\int_0^{\pi} \sin(x)\,\mathrm{d}x=2I_0=4$$

      **$I_1=4$.**

2.
   a. La fonction $f_n$ est de la forme $\dfrac{1}{n!}u^n$, avec $u(x)=x(\pi-x)=\pi x-x^2$ et $u'(x)=\pi-2x$. Comme $n!=n\times(n-1)!$ :

      $$\begin{align*} f_n'(x) &= \dfrac{n(\pi-2x)(x(\pi-x))^{n-1}}{n!} \\ &= (\pi-2x)\times\dfrac{(x(\pi-x))^{n-1}}{(n-1)!} \end{align*}$$

      **Donc $f_n'(x)=(\pi-2x)f_{n-1}(x)$.**

   b. On développe : $(\pi-2x)^2=\pi^2-4\pi x+4x^2$ et $\pi^2-4x(\pi-x)=\pi^2-4\pi x+4x^2$. **La première égalité est vérifiée.**

      Pour la seconde, on utilise $(n-1)!=(n-1)\times(n-2)!$, c'est-à-dire $\dfrac{1}{(n-2)!}=\dfrac{n-1}{(n-1)!}$ :

      $$\begin{align*} x(\pi-x)f_{n-2}(x) &= \dfrac{(x(\pi-x))^{n-1}}{(n-2)!} \\ &= (n-1)\times\dfrac{(x(\pi-x))^{n-1}}{(n-1)!} \\ &= (n-1)f_{n-1}(x) \end{align*}$$

   c. On dérive le produit $(\pi-2x)f_{n-1}(x)$. D'après la question a), $f_{n-1}'(x)=(\pi-2x)f_{n-2}(x)$. Donc :

      $$\begin{align*} & f_n''(x) \\ &= -2f_{n-1}(x)+(\pi-2x)^2f_{n-2}(x) \\ &= -2f_{n-1}(x)+\pi^2f_{n-2}(x) \\ & -4x(\pi-x)f_{n-2}(x) \\ &= -2f_{n-1}(x)+\pi^2f_{n-2}(x) \\ & -4(n-1)f_{n-1}(x) \end{align*}$$

      Comme $2+4(n-1)=4n-2$, on obtient **$f_n''(x)=\pi^2f_{n-2}(x)-(4n-2)f_{n-1}(x)$**.

3.
   a. Les fonctions $f_n$ et $f_n'$ sont des polynômes : elles sont dérivables, à dérivées continues.

      **Première intégration par parties**, avec $u=f_n$ et $v'(x)=\sin(x)$, donc $v(x)=-\cos(x)$. Comme $n\geqslant2$, $f_n(0)=f_n(\pi)=0$ et le crochet est nul :

      $$I_n=\int_0^{\pi} f_n'(x)\cos(x)\,\mathrm{d}x$$

      **Seconde intégration par parties**, avec $u=f_n'$ et $v'(x)=\cos(x)$, donc $v(x)=\sin(x)$. Comme $\sin(0)=\sin(\pi)=0$, le crochet est nul :

      $$I_n=-\int_0^{\pi} f_n''(x)\sin(x)\,\mathrm{d}x$$

   b. D'après la question 2) c), $-f_n''(x)=(4n-2)f_{n-1}(x)-\pi^2f_{n-2}(x)$. On multiplie par $\sin(x)$ et on intègre de $0$ à $\pi$. Par linéarité, **$I_n=(4n-2)I_{n-1}-\pi^2I_{n-2}$**.

      Pour $n=2$, $I_2=6I_1-\pi^2I_0$, donc **$I_2=24-2\pi^2$**, environ $4.26$.

4.
   a. Pour $x$ dans $[0\,;\pi]$, $x\geqslant0$ et $\pi-x\geqslant0$, donc $x(\pi-x)\geqslant0$. De plus, d'après la question 2) b) :

      $$x(\pi-x)=\dfrac{\pi^2-(\pi-2x)^2}{4}\leqslant\dfrac{\pi^2}{4}$$

      **Donc $0\leqslant x(\pi-x)\leqslant\dfrac{\pi^2}{4}$.**

   b. **À gauche.** Sur $[0\,;\pi]$, $f_n(x)\geqslant0$ et $\sin(x)\geqslant0$. La fonction $x\mapsto f_n(x)\sin(x)$ est continue et positive. Elle n'est pas la fonction nulle : en $\dfrac{\pi}{2}$, elle vaut $f_n\left(\dfrac{\pi}{2}\right)>0$. Donc $I_n>0$.

      **À droite.** Pour tout $x$ de $[0\,;\pi]$, la fonction $t\mapsto t^n$ étant croissante sur $[0\,;+\infty[$, la question a) donne $f_n(x)\leqslant\dfrac{1}{n!}\left(\dfrac{\pi^2}{4}\right)^n$. Comme $0\leqslant\sin(x)\leqslant1$, on a aussi :

      $$f_n(x)\sin(x)\leqslant\dfrac{1}{n!}\left(\dfrac{\pi^2}{4}\right)^n$$

      Les fonctions sont continues et $0\leqslant\pi$ : on intègre de $0$ à $\pi$. Le membre de droite est une constante : son intégrale est cette constante multipliée par $\pi$. **On obtient l'encadrement demandé.**

5.
   a. $K_0=q^0I_0=2$ et $K_1=qI_1=4q$ : **$K_0=2$ et $K_1=4q$**.

      Soit $n\geqslant2$. On multiplie par $q^n$ la relation de la question 3) b) :

      $$\begin{align*} K_n &= (4n-2)q^nI_{n-1}-q^n\pi^2I_{n-2} \\ &= (4n-2)q\times q^{n-1}I_{n-1} \\ & -q^2\pi^2\times q^{n-2}I_{n-2} \end{align*}$$

      Or $q\pi=p$, donc $q^2\pi^2=p^2$. **On obtient $K_n=(4n-2)q\times K_{n-1}-p^2\times K_{n-2}$.**

   b. On démontre par récurrence la propriété « $K_n$ et $K_{n+1}$ sont des entiers », pour tout entier $n\geqslant0$.

      **Initialisation.** $K_0=2$ et $K_1=4q$ sont des entiers.

      **Hérédité.** Soit $n\geqslant0$. On suppose que $K_n$ et $K_{n+1}$ sont des entiers. La relation, écrite avec $n+2$ à la place de $n$, donne :

      $$K_{n+2}=(4n+6)q\times K_{n+1}-p^2\times K_n$$

      Les nombres $n$, $p$ et $q$ sont des entiers, donc $K_{n+2}$ est un entier. Ainsi, $K_{n+1}$ et $K_{n+2}$ sont des entiers.

      **Conclusion.** Pour tout entier $n\geqslant0$, **$K_n$ est un entier**.

6.
   a. Pour $n\geqslant N$, on a $n+1\geqslant2c$, donc $\dfrac{c}{n+1}\leqslant\dfrac{1}{2}$. Ainsi :

      $$\dfrac{c^{n+1}}{(n+1)!}=\dfrac{c}{n+1}\times\dfrac{c^n}{n!}\leqslant\dfrac{1}{2}\times\dfrac{c^n}{n!}$$

      À partir du rang $N$, on passe donc d'un terme au suivant en multipliant par au plus $\dfrac{1}{2}$. Pour tout entier $k\geqslant0$ :

      $$0<\dfrac{c^{N+k}}{(N+k)!}\leqslant\left(\dfrac{1}{2}\right)^k\times\dfrac{c^N}{N!}$$

      Le nombre $\dfrac{c^N}{N!}$ ne dépend pas de $k$ et $\left(\dfrac{1}{2}\right)^k$ tend vers $0$. D'après le théorème des gendarmes, **$\dfrac{c^n}{n!}$ tend vers $0$**.

   b. On multiplie par $q^n$, qui est strictement positif, l'encadrement de la question 4) b) :

      $$0<K_n\leqslant\pi\times\dfrac{c^n}{n!} \text{ avec } c=\dfrac{q\pi^2}{4}$$

      D'après la question a), le membre de droite tend vers $0$, donc il est strictement inférieur à $1$ à partir d'un certain rang. À partir de ce rang, **$0<K_n<1$**.

      Or $K_n$ est un entier, et aucun entier n'est strictement compris entre $0$ et $1$. C'est une contradiction : l'hypothèse $\pi=\dfrac{p}{q}$ est fausse. **Le nombre $\pi$ est irrationnel.**

   c. Cette fois, $q^2\pi^2=q^2\times\dfrac{p}{q}=pq$. La relation devient, pour tout entier $n\geqslant2$ :

      $$K_n=(4n-2)q\times K_{n-1}-pq\times K_{n-2}$$

      On a toujours $K_0=2$ et $K_1=4q$. Donc tous les $K_n$ sont encore des entiers, par la même récurrence. Les questions 4), 6) a) et 6) b) n'utilisent pas la valeur de $\pi$ comme fraction : on a encore $0<K_n<1$ à partir d'un certain rang. C'est impossible. **Le nombre $\pi^2$ est irrationnel.**

      Ce résultat est plus fort : si $\pi$ était une fraction, son carré en serait une aussi.
