Un **trinôme** est une expression de la forme $ax^2+bx+c$, où $a$, $b$ et $c$ sont trois nombres fixés, avec $a\neq0$. Par exemple, ~x^2+6x+5~ est un trinôme. Pour quelles valeurs de ~x~ est-il positif ? négatif ? Voici une méthode qui répond, sur cet exemple.

**Étape 1 : le but.** Le trinôme ~x^2+6x+5~ est une somme. Or un tableau de signes demande un **produit**. On cherche donc à factoriser.

**Étape 2 : reconnaître le début d'un carré.** On sait que ~(x+3)^2=x^2+6x+9~. Les deux premiers termes sont justement ~x^2+6x~. On enlève ~9~ des deux côtés :

$$x^2+6x=(x+3)^2-9$$

Pour trouver ~3~, on prend la **moitié** de ~6~ : quand on développe ~(x+3)^2~, le terme du milieu est $2\times3\times x$. Avec un signe « moins », c'est pareil : ~x^2-10x~ est le début de ~(x-5)^2=x^2-10x+25~, donc ~x^2-10x=(x-5)^2-25~.

**Étape 3 : remplacer.** On remplace ~x^2+6x~ dans le trinôme :

$$\begin{align*} x^2+6x+5 &= (x+3)^2-9+5 \\ &= (x+3)^2-4 \end{align*}$$

Cette écriture, ~(x+3)^2-4~, s'appelle la **forme canonique** du trinôme : un carré, plus ou moins un nombre. La lettre ~x~ n'y apparaît plus qu'une seule fois.

**Étape 4 : factoriser.** On a $4=2^2$. On reconnaît une différence de deux carrés, et on utilise $A^2-B^2=(A-B)(A+B)$ avec ~A=x+3~ et ~B=2~ :

$$\begin{align*} (x+3)^2-4 &= (x+3)^2-2^2 \\ &= (x+3-2)(x+3+2) \\ &= (x+1)(x+5) \end{align*}$$

**Étape 5 : dresser le tableau de signes.** L'expression ~x+5~ est nulle pour ~x=-5~. C'est une expression affine de coefficient ~1~, positif : elle est négative avant ~-5~ et positive après. De même, ~x+1~ est nulle pour ~x=-1~, négative avant et positive après. La dernière ligne s'obtient avec la règle des signes d'un produit.

```variation
variable: x
domain: -inf, -5, -1, +inf

sign: x+5
  -inf,-5: -
  -5: z
  -5,-1: +
  -1,+inf: +

sign: x+1
  -inf,-5: -
  -5,-1: -
  -1: z
  -1,+inf: +

sign: x^2+6x+5
  -inf,-5: +
  -5: z
  -5,-1: -
  -1: z
  -1,+inf: +
```

**Conclusion.** Le trinôme ~x^2+6x+5~ est strictement négatif sur $]-5\,;-1[$, nul pour ~x=-5~ et pour ~x=-1~, et strictement positif sur $]-\infty\,;-5[$ et sur $]-1\,;+\infty[$. On contrôle avec deux valeurs : pour ~x=0~, il vaut ~5~, et pour ~x=-3~, il vaut ~-4~.

**Deux remarques utiles.** Si le nombre devant ~x^2~ n'est pas ~1~, on commence par le mettre en facteur : ~3x^2+18x+15=3(x^2+6x+5)~ ; de même, ~-x^2-6x-5=-(x^2+6x+5)~. Si un nombre positif n'est pas le carré d'un entier, il est quand même un carré, celui de sa racine carrée : $7=(\sqrt{7})^2$.

1. À soi. On étudie le signe de ~x^2-4x-5~.
   a. Trouver le carré dont ~x^2-4x~ est le début, puis écrire ~x^2-4x~ à l'aide de ce carré.
   b. Écrire la forme canonique de ~x^2-4x-5~, puis factoriser.
   c. Dresser le tableau de signes de ~x^2-4x-5~, puis résoudre l'inéquation ~x^2-4x-5<0~.
2. Deux surprises.
   a. Écrire ~x^2-6x+9~ sous la forme d'un carré. Pour quelles valeurs de ~x~ ce trinôme est-il nul ? Peut-il être négatif ?
   b. Écrire la forme canonique de ~x^2+2x+5~. En déduire son signe. A-t-on besoin d'un tableau ?
3. Un nombre devant ~x^2~.
   a. Mettre ~2~ en facteur dans ~2x^2+4x-6~, puis factoriser le trinôme entre parenthèses.
   b. Dresser le tableau de signes de ~2x^2+4x-6~. Pour quelles valeurs de ~x~ ce trinôme est-il strictement négatif ?
   c. Mettre ~-1~ en facteur dans ~-x^2+6x-8~, puis dresser son tableau de signes. Quel est l'effet du signe « moins » placé devant la parenthèse ?
4. Avec une racine carrée. On étudie le signe de ~x^2-2x-2~.
   a. Écrire la forme canonique de ce trinôme, puis le factoriser.
   b. Résoudre l'inéquation $x^2-2x-2\geqslant0$.
5. Toujours strictement positif ? Les lettres $b$ et $c$ désignent des nombres réels fixés.
   a. Écrire la forme canonique de ~x^2+6x+c~.
   b. Pour quelles valeurs de $c$ le trinôme ~x^2+6x+c~ est-il strictement positif pour tout réel ~x~ ? Pour les autres valeurs de $c$, donner une valeur de ~x~ qui ne convient pas.
   c. Développer $\left(x+\dfrac{b}{2}\right)^2$, puis écrire la forme canonique de ~x^2+bx+c~.
   d. Démontrer que ~x^2+bx+c~ est strictement positif pour tout réel ~x~ si et seulement si ~b^2-4c<0~. En 1re, ce nombre ~b^2-4c~, qui annonce le résultat sans refaire le calcul, aura un nom : le discriminant.
6. Un ballon est lancé vers le haut. Sa hauteur, en mètres, après ~t~ secondes est modélisée par ~h(t)=-5t^2+20t+1~, pour ~t~ entre ~0~ et ~4~.
   a. Montrer que ~h(t)-16=-5(t^2-4t+3)~.
   b. Factoriser ~t^2-4t+3~. Pendant combien de temps le ballon est-il à ~16~ mètres de hauteur ou plus ?
   c. Écrire ~h(t)~ à l'aide du carré ~(t-2)^2~. Quelle est la hauteur maximale du ballon, et à quel instant est-elle atteinte ?
