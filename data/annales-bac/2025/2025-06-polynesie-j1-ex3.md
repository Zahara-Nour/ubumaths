On munit le plan d'un repère orthonormé.

Pour tout entier naturel $n$, on considère la fonction $f_n$ définie sur $[0\,;\,+\infty[$ par :

$$f_0(x)=\mathrm{e}^{-x}$$

et, pour $n\geqslant1$ :

$$f_n(x)=x^n\,\mathrm{e}^{-x}.$$

Pour tout entier naturel $n$, on note $\mathcal{C}_n$ la courbe représentative de la fonction $f_n$.

*Les parties A et B sont indépendantes.*

**Partie A : Étude des fonctions $f_n$ pour $n\geqslant1$**

On considère un entier naturel $n\geqslant1$.

1.
   1. On admet que la fonction $f_n$ est dérivable sur $[0\,;\,+\infty[$.

      Montrer que pour tout $x\geqslant0$,

      $$f'_n(x)=(n-x)\,x^{n-1}\,\mathrm{e}^{-x}.$$
   2. Justifier tous les éléments du tableau ci-dessous :

      ```variation
      variable: x
      domain: 0, n, +inf

      sign: f'_n(x)
        0,n: +
        n: z
        n,+inf: -

      variation: f_n
        0: 0, bottom
        n: \left(\frac{n}{\mathrm{e}}\right)^n, top
        +inf: 0, bottom
      ```
2. Justifier par le calcul que le point $A\left(1\,;\,\mathrm{e}^{-1}\right)$ appartient à la courbe $\mathcal{C}_n$.

**Partie B : Étude des intégrales $\displaystyle\int_0^1f_n(x)\,\mathrm{d}x$ pour $n\geqslant0$**

Dans cette partie, on étudie les fonctions $f_n$ sur $[0\,;\,1]$ et on considère la suite $(I_n)$ définie pour tout entier naturel $n$ par :

$$I_n=\displaystyle\int_0^1f_n(x)\,\mathrm{d}x=\displaystyle\int_0^1x^n\,\mathrm{e}^{-x}\,\mathrm{d}x.$$

1. Sur le graphique ci-dessous, on a représenté les courbes $\mathcal{C}_0$, $\mathcal{C}_1$, $\mathcal{C}_2$, $\mathcal{C}_{10}$ et $\mathcal{C}_{100}$.

   ```courbe
   x: -0.1 ; 1.05
   y: -0.05 ; 1.1
   grille: 0.1 ; 0.1
   taille: grande
   f(x) = exp(-x) sur [0 ; 1]   rouge   nom=\mathcal{C}_0
   g(x) = x*exp(-x) sur [0 ; 1]   bleu   nom=\mathcal{C}_1
   h(x) = x^2*exp(-x) sur [0 ; 1]   gris   nom=\mathcal{C}_2
   k(x) = x^10*exp(-x) sur [0 ; 1]   rose   nom=\mathcal{C}_{10}
   m(x) = x^100*exp(-x) sur [0 ; 1]   vert   nom=\mathcal{C}_{100}
   description: Cinq courbes sur [0 ; 1], qui se rejoignent toutes au point d'abscisse 1 et d'ordonnée environ 0,37. C0 descend depuis le point (0 ; 1). C1, C2, C10 et C100 montent depuis l'origine ; plus l'indice est grand, plus la courbe reste proche de l'axe des abscisses avant de remonter près de 1.
   ```

   1. Donner une interprétation graphique de $I_0$.
   2. Par lecture de ce graphique, quelle conjecture peut-on émettre sur la limite de la suite $(I_n)$ ?
2. Calculer $I_0$.
3.
   1. Soit $n$ un entier naturel.

      Démontrer que pour tout $x\in[0\,;\,1]$,

      $$0\leqslant x^{n+1}\leqslant x^n.$$
   2. En déduire que pour tout entier naturel $n,$ on a :

      $$0\leqslant I_{n+1}\leqslant I_n.$$
4. Démontrer que la suite $(I_n)$ est convergente, vers une limite positive ou nulle que l'on notera $\ell$.
5. En utilisant une intégration par parties, démontrer que pour tout entier naturel $n$ on a :

   $$I_{n+1}=(n+1)I_n-\dfrac{1}{\mathrm{e}}.$$
6.
   1. Démontrer que si $\ell>0$, l'égalité de la question 5 conduit à une contradiction.
   2. Démontrer que $\ell=0$. On pourra utiliser la question 6.a.
7. On donne ci-dessous le script de la fonction `mystere`, écrite en langage Python. On a importé la constante `e`.

   ```python
   def mystere(n):
       I = 1 - 1/e
       L = [I]
       for i in range(n):
           I = (i + 1)*I - 1/e
           L.append(I)
       return L
   ```

   Que renvoie `mystere(100)` dans le contexte de l'exercice ?
