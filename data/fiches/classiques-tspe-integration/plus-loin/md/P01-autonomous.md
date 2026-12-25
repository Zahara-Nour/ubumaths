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

1. **Le théorème.** Soit $f$ une fonction continue et **croissante** sur $[0\,;1]$. En encadrant $f$ sur chaque intervalle $\left[\dfrac{k-1}{n}\,;\dfrac{k}{n}\right]$, où $k$ est un entier compris entre $1$ et $n$, démontrer que :

   $$0\leqslant R(n)-\int_0^1 f(x)\,\mathrm{d}x\leqslant\dfrac{f(1)-f(0)}{n}$$

   En déduire la limite de $R(n)$ quand $n$ tend vers $+\infty$.
2. **Une somme de racines.** Pour tout entier $n\geqslant1$, on pose :

   $$S(n)=\sqrt{1}+\sqrt{2}+\ldots+\sqrt{n}$$

   En dérivant $x\mapsto x\sqrt{x}$ sur $]0\,;1]$, trouver une primitive de la fonction racine carrée ; on admet qu'elle convient aussi en $0$. En écrivant $\dfrac{S(n)}{n\sqrt{n}}$ comme une somme de Riemann, déterminer sa limite, puis démontrer que $666.6\leqslant S(100)\leqslant676.7$.
3. **Un produit.** Pour tout réel $a>0$, on note $a^{\frac{1}{n}}$ le nombre positif dont la puissance $n$ est égale à $a$. Son logarithme est donc $\dfrac{\ln(a)}{n}$. Pour tout entier $n\geqslant1$, on pose :

   $$P(n)=\left(\left(1+\dfrac{1}{n}\right)\left(1+\dfrac{2}{n}\right)\ldots\left(1+\dfrac{n}{n}\right)\right)^{\frac{1}{n}}$$

   Déterminer la limite de $P(n)$ quand $n$ tend vers $+\infty$. On pourra étudier $\ln(P(n))$ et dériver $x\mapsto(1+x)\ln(1+x)$.
