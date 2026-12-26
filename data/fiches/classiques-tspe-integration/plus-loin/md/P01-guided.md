Pour calculer l'aire sous une courbe, on peut additionner des aires de rectangles, de plus en plus fins. On va ici utiliser cette idée à l'envers : reconnaître une aire dans une longue somme, et en déduire la limite de cette somme.

**Définition.** Soit $f$ une fonction continue sur $[0\,;1]$ et $n$ un entier, $n\geqslant1$. On pose :

$$R(n)=\dfrac{1}{n}\left(f\left(\dfrac{1}{n}\right)+f\left(\dfrac{2}{n}\right)+\ldots+f\left(\dfrac{n}{n}\right)\right)$$

Ce nombre s'appelle une **somme de Riemann** de $f$. On coupe $[0\,;1]$ en $n$ intervalles de longueur $\dfrac{1}{n}$. Si $f$ est positive, on construit sur chacun un rectangle, dont la hauteur est la valeur de $f$ au bord droit : $R(n)$ est l'aire totale des $n$ rectangles. C'est aussi la moyenne des $n$ valeurs $f\left(\dfrac{1}{n}\right)$, …, $f\left(\dfrac{n}{n}\right)$.

```courbe
x: -0.1 ; 1.1
y: -0.1 ; 1.1
grille: 0.2 ; 0.2
a(x) = 0.04 sur [0 ; 0.2]   orange
b(x) = 0.16 sur [0.2 ; 0.4]   orange
c(x) = 0.36 sur [0.4 ; 0.6]   orange
d(x) = 0.64 sur [0.6 ; 0.8]   orange
h(x) = 1 sur [0.8 ; 1]   orange
f(x) = x^2 sur [0 ; 1]   bleu
aire: a ; 0 ; 0.2 hachures
aire: b ; 0.2 ; 0.4 hachures
aire: c ; 0.4 ; 0.6 hachures
aire: d ; 0.6 ; 0.8 hachures
aire: h ; 0.8 ; 1 hachures
taille: moyenne
description: La courbe de la fonction carré entre 0 et 1. Cinq rectangles hachurés de largeur 0.2 sont construits à partir de l'axe des abscisses. Le coin en haut à droite de chaque rectangle est sur la courbe.
```

La figure montre le cas $f(x)=x^2$ et $n=5$.

1. **Premiers calculs.** On prend $f(x)=x^2$.
   a. Calculer $R(4)$ et $R(10)$.
   b. Calculer $\displaystyle\int_0^1 x^2\,\mathrm{d}x$. Comparer.
2. **Le théorème.** Soit $f$ une fonction continue et **croissante** sur $[0\,;1]$.
   a. Soit $k$ un entier compris entre $1$ et $n$. En encadrant $f$ sur l'intervalle $\left[\dfrac{k-1}{n}\,;\dfrac{k}{n}\right]$, démontrer que :

      $$\dfrac{1}{n}f\left(\dfrac{k-1}{n}\right)\leqslant\int_{\frac{k-1}{n}}^{\frac{k}{n}} f(x)\,\mathrm{d}x\leqslant\dfrac{1}{n}f\left(\dfrac{k}{n}\right)$$

   b. En additionnant ces $n$ encadrements, démontrer que :

      $$0\leqslant R(n)-\int_0^1 f(x)\,\mathrm{d}x\leqslant\dfrac{f(1)-f(0)}{n}$$

      En déduire la limite de $R(n)$ quand $n$ tend vers $+\infty$.
   c. On suppose maintenant que $f$ est continue et décroissante sur $[0\,;1]$. En appliquant ce qui précède à la fonction $-f$, déterminer la limite de $R(n)$.

   On admet que ce résultat est vrai pour **toute** fonction continue sur $[0\,;1]$.
3. **Lire une somme.** Pour reconnaître une somme de Riemann, on met $\dfrac{1}{n}$ en facteur, puis on cherche une fonction $f$ telle que les termes soient $f\left(\dfrac{1}{n}\right)$, $f\left(\dfrac{2}{n}\right)$, …, $f\left(\dfrac{n}{n}\right)$.
   a. Déterminer la limite de $\dfrac{1^2+2^2+\ldots+n^2}{n^3}$ quand $n$ tend vers $+\infty$.
   b. Soit $p$ un entier, $p\geqslant1$. Déterminer la limite de $\dfrac{1^p+2^p+\ldots+n^p}{n^{p+1}}$.
4. **Une somme de racines.** Pour tout entier $n\geqslant1$, on pose :

   $$S(n)=\sqrt{1}+\sqrt{2}+\ldots+\sqrt{n}$$

   a. Soit $F(x)=\dfrac{2}{3}x\sqrt{x}$. Vérifier que $F'(x)=\sqrt{x}$ pour tout $x$ de $]0\,;1]$. On admet que cette égalité est encore vraie en $0$. Calculer $\displaystyle\int_0^1 \sqrt{x}\,\mathrm{d}x$.
   b. Démontrer que $\dfrac{S(n)}{n\sqrt{n}}$ est une somme de Riemann de la fonction racine carrée. En déduire sa limite.
   c. À l'aide de la question 2) b), démontrer que :

      $$\dfrac{2}{3}n\sqrt{n}\leqslant S(n)\leqslant\dfrac{2}{3}n\sqrt{n}+\sqrt{n}$$

      En déduire un encadrement de $S(100)$.
5. **Un produit.** Pour tout réel $a>0$, on note $a^{\frac{1}{n}}$ le nombre positif dont la puissance $n$ est égale à $a$. Son logarithme est donc $\dfrac{\ln(a)}{n}$. Pour tout entier $n\geqslant1$, on pose :

   $$P(n)=\left(\left(1+\dfrac{1}{n}\right)\left(1+\dfrac{2}{n}\right)\ldots\left(1+\dfrac{n}{n}\right)\right)^{\frac{1}{n}}$$

   a. Démontrer que $\ln(P(n))$ est une somme de Riemann de la fonction $x\mapsto\ln(1+x)$.
   b. Soit $G(x)=(1+x)\ln(1+x)-x$. Calculer $G'(x)$, puis $\displaystyle\int_0^1 \ln(1+x)\,\mathrm{d}x$.
   c. En déduire que $P(n)$ tend vers $\dfrac{4}{\mathrm{e}}$.
6. **La vitesse.** On reprend $f(x)=x^2$. Dans ce programme, `c` est un nombre compris entre $0$ et $1$.

   ```python
   def f(x):
       return x ** 2

   def somme(n, c):
       s = 0
       for k in range(1, n + 1):
           s = s + f((k - 1 + c) / n)
       return s / n
   ```

   a. En quel point de l'intervalle $\left[\dfrac{k-1}{n}\,;\dfrac{k}{n}\right]$ la hauteur du rectangle est-elle calculée quand `c` vaut $1$ ? Et quand `c` vaut $0.5$ ?
   b. Pour chacune de ces deux valeurs de `c`, calculer l'écart entre `somme(n, c)` et $\dfrac{1}{3}$ quand `n` vaut $10$, $100$, puis $1000$. Par combien l'écart est-il à peu près divisé quand `n` est multiplié par $10$ ? Quelle méthode choisir ?
