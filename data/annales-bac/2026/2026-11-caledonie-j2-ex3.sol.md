1. **Affirmation 1 : fausse.**

   Pour écrire un mot, on choisit d'abord les 2 places des lettres A parmi les 6 places. L'ordre de ces deux places ne compte pas, car les deux A sont identiques. Le nombre de choix est :

   $$\dfrac{6\times5}{2}=15$$

   On range ensuite les lettres B, C, D et E dans les 4 places restantes : il y a $4!\;=4\times3\times2\times1=24$ façons de le faire.

   D'après le principe multiplicatif, $N=15\times24=360$, et non $120$.
2. **Affirmation 2 : vraie.**

   L'équation $(E)$ s'écrit $y'=-0{,}2y+4$. Elle est de la forme $y'=ay+b$, avec $a=-0{,}2$ et $b=4$.

   On cherche une solution constante $k$ : $0=-0{,}2k+4$ donne $k=20$. Les solutions de $(E)$ sont donc les fonctions :

   $$t\mapsto C\,\mathrm{e}^{-0{,}2t}+20,\quad\text{où }C\in\mathbb{R}$$

   La solution cherchée s'annule en $0$, donc $C\,\mathrm{e}^0+20=0$, d'où $C=-20$. C'est la fonction définie sur $\mathbb{R}$ par :

   $$-20\,\mathrm{e}^{-0{,}2t}+20=20\left(1-\mathrm{e}^{-0{,}2t}\right)$$

   C'est bien la fonction $f$ de l'énoncé.
3. **Affirmation 3 : vraie.**

   On démontre par récurrence la propriété $\mathcal{P}(n)$ : $0\leqslant u_n<u_{n+1}\leqslant10$.
   - **Initialisation.** $u_0=0$ et $u_1=0{,}75\times0+2=2$. On a bien $0\leqslant0<2\leqslant10$, donc $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $0\leqslant u_n<u_{n+1}\leqslant10$. On multiplie par $0{,}75$, qui est strictement positif, puis on ajoute $2$ :

     $$2\leqslant0{,}75u_n+2<0{,}75u_{n+1}+2\leqslant9{,}5$$

     Donc $2\leqslant u_{n+1}<u_{n+2}\leqslant9{,}5$. Comme $0\leqslant2$ et $9{,}5\leqslant10$, $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $0\leqslant u_n<u_{n+1}\leqslant10$.

   **Affirmation 4 : vraie.**

   D'après l'affirmation 3, la suite $(u_n)$ est croissante et majorée par $10$. D'après le théorème de la limite monotone, elle converge vers un réel $\ell$.

   La fonction $x\mapsto0{,}75x+2$ est continue sur $\mathbb{R}$ et $u_{n+1}=0{,}75u_n+2$, donc la limite $\ell$ vérifie :

   $$\ell=0{,}75\ell+2$$

   Cette équation s'écrit $0{,}25\ell=2$, d'où $\ell=8$. La suite $(u_n)$ converge bien vers $8$.
4. **Affirmation 5 : vraie.**

   On intègre par parties. On pose $v(x)=x$ et $w'(x)=\cos(x)$, donc $v'(x)=1$ et $w(x)=\sin(x)$. Ces fonctions sont dérivables et leurs dérivées sont continues sur $\mathbb{R}$. Donc :

   $$I(u)=\,\Big[x\sin(x)\Big]_{-u}^{u}\;-\;\displaystyle\int_{-u}^{u}\sin(x)\,\mathrm{d}x$$

   **Le crochet.** La fonction sinus est impaire : $\sin(-u)=-\sin(u)$. Donc $(-u)\sin(-u)=u\sin(u)$, et le crochet vaut $u\sin(u)-u\sin(u)=0$.

   **L'intégrale restante.** Une primitive de la fonction sinus est $x\mapsto-\cos(x)$. Cette intégrale vaut donc $-\cos(u)+\cos(-u)$. Comme la fonction cosinus est paire, $\cos(-u)=\cos(u)$, et l'intégrale est nulle.

   Donc $I(u)=0-0=0$ pour tout réel $u$.
