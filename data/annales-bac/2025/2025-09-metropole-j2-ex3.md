On considère la fonction $f$ définie sur $]0\,;\,8]$ par

$$f(x)=\dfrac{10\ln\left(-x^2+7x+9\right)}{x}$$

Soit $C_f$ la représentation graphique de la fonction $f$ dans un repère orthonormé $(O\,;\vec{i},\vec{j}).$

**Partie A**

1. Résoudre dans $\mathbb{R}$ l'inéquation $-x^2+7x+8\geqslant0$.
2. En déduire que pour tout $x\in\,]0\,;\,8]$, on a $f(x)\geqslant0$.
3. Interpréter graphiquement ce résultat.

**Partie B**

La courbe $C_f$ est représentée ci-dessous.

Soit $M$ le point de $C_f$ d'abscisse $x$ avec $x\in\,]0\,;\,8]$.

On appelle $N$ et $P$ les projetés orthogonaux du point $M$ respectivement sur l'axe des abscisses et sur l'axe des ordonnées.

Dans cette partie, on s'intéresse à l'aire $A(x)$ du rectangle $ONMP$.

```figure
fenetre: -0.6 ; 8.6 ; -0.7 ; 10
taille: grande
axes: oui
grille: 1
graduations: 1
description: Courbe de f, décroissante, qui sort du cadre en haut vers x = 3 et arrive sur l'axe des abscisses en x = 8. M est un point de la courbe d'abscisse 6,8 environ. Le rectangle ONMP est grisé, avec N sur l'axe des abscisses, P sur l'axe des ordonnées et un angle droit codé en N et en P.
---
O = point(0, 0, etiquette="bas-gauche", visible=faux)
N = point(6.8, 0, etiquette="bas-gauche")
M = point(6.8, 3.438, etiquette="haut-droite")
P = point(0, 3.438, etiquette="haut-gauche")
r = polygone(O, N, M, P, couleur="noir", remplissage="gris", opacite_fond=0.2)
pour k de 0 a 49:
    a = 2.9 + 0.102 * k
    b = a + 0.102
    U = point(a, 10 * ln(-a^2 + 7 * a + 9) / a, visible=faux)
    V = point(b, 10 * ln(-b^2 + 7 * b + 9) / b, visible=faux)
    c = segment(U, V, couleur="rouge")
n = angle(M, N, O, marque="carre")
p = angle(O, P, M, marque="carre")
i = vecteur(1, 0, ancre=(0, 0), couleur="noir")
j = vecteur(0, 1, ancre=(0, 0), couleur="noir")
texte(4.6, 8, "C", couleur="rouge")
texte(4.83, 7.82, "f", couleur="rouge")
texte(0.55, -0.35, "i⃗")
texte(-0.38, 0.4, "j⃗")
```

1. Donner les coordonnées des points $N$ et $P$ en fonction de $x$.
2. Montrer que pour tout $x$ appartenant à l'intervalle $]0\,;\,8]$,

   $$A(x)=10\ln\left(-x^2+7x+9\right)$$
3. Existe-t-il une position du point $M$ pour laquelle l'aire du rectangle $ONMP$ est maximale ? Si elle existe, déterminer cette position.

**Partie C**

On considère un réel strictement positif $k$.

On souhaite déterminer la plus petite valeur de $x$, approchée au dixième, appartenant à $[3{,}5\,;\,8]$ pour laquelle l'aire $A(x)$ devient inférieure ou égale à $k$.

Pour ce faire, on considère l'algorithme ci-dessous.

Pour rappel, en langage Python, $\ln(x)$ s'écrit `log(x)`.

```python
from math import *

def A(x):
    return 10*log(-1 * x**2 + 7*x + 9)

def pluspetitevaleur(k):
    x = 3.5
    while A(x)............:
        x = x + 0.1
    return ............
```

1. Recopier et compléter les lignes 8 et 10 de l'algorithme.
2. Quel nombre renvoie alors l'instruction `pluspetitevaleur(30)` ?
3. Que se passe-t-il lorsque $k=35$ ? Justifier.
