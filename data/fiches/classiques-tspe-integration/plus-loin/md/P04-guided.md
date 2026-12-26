Aucune fraction d'entiers n'est égale à $\pi$. Johann Heinrich Lambert l'a démontré au XVIIIe siècle. Voici une autre preuve, avec des intégrales. L'idée : si $\pi$ était une fraction, on pourrait fabriquer un nombre entier compris strictement entre $0$ et $1$.

**La factorielle.** Pour tout entier $n\geqslant1$, on note $n!$ (« factorielle $n$ ») le produit $1\times2\times\ldots\times n$. On pose $0!=1$. Pour tout entier $n\geqslant1$, on a donc $n!=n\times(n-1)!$.

**Les intégrales.** Pour tout entier $n\geqslant0$ et tout réel $x$, on pose :

$$f_n(x)=\dfrac{(x(\pi-x))^n}{n!}$$

On a donc $f_0(x)=1$ et $f_1(x)=x(\pi-x)$. On pose aussi :

$$I_n=\int_0^{\pi} f_n(x)\sin(x)\,\mathrm{d}x$$

1. **Deux valeurs.**
   a. Calculer $I_0$.
   b. À l'aide de deux intégrations par parties, démontrer que $I_1=4$.
2. **Deux dérivées.** Soit $n$ un entier, $n\geqslant2$, et $x$ un réel.
   a. Démontrer que $f_n'(x)=(\pi-2x)f_{n-1}(x)$. (Cette égalité est vraie aussi pour $n=1$.)
   b. Vérifier que $(\pi-2x)^2=\pi^2-4x(\pi-x)$ et que $x(\pi-x)f_{n-2}(x)=(n-1)f_{n-1}(x)$.
   c. En déduire que :

      $$f_n''(x)=\pi^2f_{n-2}(x)-(4n-2)f_{n-1}(x)$$

3. **Une relation.** Soit $n$ un entier, $n\geqslant2$.
   a. À l'aide de deux intégrations par parties, démontrer que :

      $$I_n=-\int_0^{\pi} f_n''(x)\sin(x)\,\mathrm{d}x$$

   b. En déduire que $I_n=(4n-2)I_{n-1}-\pi^2I_{n-2}$. Calculer $I_2$.
4. **Un encadrement.** On admet que, si une fonction continue sur $[0\,;\pi]$ est positive et n'est pas la fonction nulle, alors son intégrale de $0$ à $\pi$ est strictement positive.
   a. Démontrer que $0\leqslant x(\pi-x)\leqslant\dfrac{\pi^2}{4}$ pour tout $x$ de $[0\,;\pi]$.
   b. En déduire que, pour tout entier $n\geqslant0$ :

      $$0<I_n\leqslant\dfrac{\pi}{n!}\left(\dfrac{\pi^2}{4}\right)^n$$

5. **Des entiers.** On suppose que $\pi=\dfrac{p}{q}$, où $p$ et $q$ sont deux entiers strictement positifs. Pour tout entier $n\geqslant0$, on pose $K_n=q^nI_n$.
   a. Calculer $K_0$ et $K_1$. Démontrer que, pour tout entier $n\geqslant2$ :

      $$K_n=(4n-2)q\times K_{n-1}-p^2\times K_{n-2}$$

   b. Démontrer par récurrence que $K_n$ est un entier pour tout entier $n\geqslant0$.
6. **La contradiction.**
   a. Soit $c$ un réel, $c>0$, et $N$ un entier tel que $N\geqslant2c$. Démontrer que, pour tout entier $n\geqslant N$ :

      $$\dfrac{c^{n+1}}{(n+1)!}\leqslant\dfrac{1}{2}\times\dfrac{c^n}{n!}$$

      En déduire que $\dfrac{c^n}{n!}$ tend vers $0$ quand $n$ tend vers $+\infty$.
   b. En choisissant $c=\dfrac{q\pi^2}{4}$, démontrer que $0<K_n<1$ à partir d'un certain rang. Conclure.
   c. **Pour aller encore plus loin.** On suppose maintenant que c'est $\pi^2$ qui est égal à $\dfrac{p}{q}$, et on garde $K_n=q^nI_n$. Que devient la relation de la question 5) a) ? Démontrer que $\pi^2$ est irrationnel.
