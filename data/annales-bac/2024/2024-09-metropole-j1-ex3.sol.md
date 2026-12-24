**Affirmation 1 : vraie.**

Pour tout entier naturel $n$ :

$$\begin{array}{rcl}w_{n+1}&=&t_{n+1}-10\\
&=&-0{,}8\,t_n+18-10\\
&=&-0{,}8\,t_n+8\\
&=&-0{,}8\,(t_n-10)\\
&=&-0{,}8\,w_n\end{array}$$

La suite $(w_n)$ est donc géométrique, de raison $-0{,}8$.

**Affirmation 2 : vraie.**

Soit $n$ un entier naturel non nul. On divise l'encadrement de $S_n$ par $n$, qui est strictement positif :

$$3-\dfrac{4}{n}\leqslant u_n\leqslant3+\dfrac{4}{n}$$

Or $\lim\limits_{n\to+\infty}\dfrac{4}{n}=0$, donc les deux suites qui encadrent $(u_n)$ ont pour limite $3$. D'après le théorème des gendarmes, la suite $(u_n)$ converge vers $3$.

**Affirmation 3 : vraie.**

On démontre par récurrence, pour $n\geqslant1$, la propriété $\mathcal{P}(n)$ : $v_n=\dfrac{n+1}{n}$.

- **Initialisation.** $v_1=2$ et $\dfrac{1+1}{1}=2$, donc $\mathcal{P}(1)$ est vraie.
- **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $v_n=\dfrac{n+1}{n}$. Alors $\dfrac{1}{v_n}=\dfrac{n}{n+1}$ et :

  $$v_{n+1}=2-\dfrac{n}{n+1}=\dfrac{2(n+1)-n}{n+1}=\dfrac{n+2}{n+1}$$

  Comme $n+2=(n+1)+1$, $\mathcal{P}(n+1)$ est vraie.
- **Conclusion.** Pour tout entier $n\geqslant1$, $v_n=\dfrac{n+1}{n}$.

**Affirmation 4 : fausse.**

Quand $n$ tend vers $+\infty$, $\mathrm{e}^{n}-n$ est une forme indéterminée. On met $\mathrm{e}^{n}$ en facteur :

$$u_n=\mathrm{e}^{n}\left(1-\dfrac{n}{\mathrm{e}^{n}}\right)$$

Par croissances comparées, $\lim\limits_{n\to+\infty}\dfrac{n}{\mathrm{e}^{n}}=0$, donc la parenthèse a pour limite $1$. Comme $\lim\limits_{n\to+\infty}\mathrm{e}^{n}=+\infty$, on obtient par produit :

$$\lim\limits_{n\to+\infty}u_n=+\infty$$

La suite $(u_n)$ diverge.

**Affirmation 5 : vraie.**

D'après le script, $u_0=2$. À chaque passage dans la boucle, la valeur $u_n$ est remplacée par la suivante, donc pour tout entier naturel $n$ :

$$u_{n+1}=0{,}5\left(u_n+\dfrac{2}{u_n}\right)$$

La suite $(u_n)$ est décroissante et minorée par $\sqrt{2}$ : elle converge vers un réel $\ell$. De plus, $\sqrt{2}\leqslant u_n\leqslant2$ pour tout $n$, donc $\sqrt{2}\leqslant\ell\leqslant2$.

La fonction $g:x\mapsto0{,}5\left(x+\dfrac{2}{x}\right)$ est continue sur $[\sqrt{2}\,;\,2]$ et $u_{n+1}=g(u_n)$. La limite $\ell$ vérifie donc $g(\ell)=\ell$ :

$$\begin{array}{rcl}0{,}5\left(\ell+\dfrac{2}{\ell}\right)=\ell&\iff&\ell+\dfrac{2}{\ell}=2\ell\\
&\iff&\dfrac{2}{\ell}=\ell\\
&\iff&\ell^2=2\end{array}$$

Comme $\ell$ est positif, $\ell=\sqrt{2}$. La suite $(u_n)$ converge bien vers $\sqrt{2}$.
