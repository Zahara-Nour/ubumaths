Un polynôme de degré impair tend vers $-\infty$ d'un côté et vers $+\infty$ de l'autre : il prend des valeurs négatives et des valeurs positives. Comme il est continu, il s'annule entre les deux.

1. Soit ~n~ un entier impair et ~P~ un polynôme de degré ~n~. Le coefficient de ~x^n~ n'est pas nul, puisque ~P~ est de degré ~n~. On divise ~P(x)~ par ce coefficient : on obtient un polynôme de même degré, qui s'annule pour les mêmes valeurs de ~x~. **Il a les mêmes racines que ~P~, et son coefficient de ~x^n~ est ~1~.**

   On suppose donc que :

   $$P(x)=x^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0$$

   Pour $x\neq0$ :

   $$P(x)=x^n\left(1+\dfrac{a_{n-1}}{x}+\cdots+\dfrac{a_0}{x^n}\right)$$

   Quand ~x~ tend vers $+\infty$ ou vers $-\infty$, la parenthèse tend vers ~1~, donc ~P(x)~ a la même limite que ~x^n~. Comme ~n~ est impair, ~x^n~ tend vers $+\infty$ en $+\infty$ et vers $-\infty$ en $-\infty$. Donc ~P(x)~ aussi.

   En particulier, ~P(x)~ est strictement positif dès que ~x~ est assez grand : il existe un réel ~v>0~ tel que ~P(v)>0~. De même, il existe un réel ~u<0~ tel que ~P(u)<0~. La fonction ~P~ est continue sur $[u\,;v]$, car c'est un polynôme, et ~0~ est compris entre ~P(u)~ et ~P(v)~. D'après le théorème des valeurs intermédiaires, il existe un réel de $[u\,;v]$ en lequel ~P~ s'annule.

   **Tout polynôme de degré impair a donc au moins une racine réelle.**

   **Où sert le mot « impair » ?** On utilise que ~n~ est impair pour la limite en $-\infty$ : une puissance impaire d'un nombre négatif est négative, donc ~x^n~ tend vers $-\infty$. Si ~n~ était pair, ~x^n~ tendrait vers $+\infty$ des deux côtés, et on ne serait plus sûr que ~P~ prend des valeurs négatives.

2. **Oui**, un polynôme de degré pair peut n'avoir aucune racine réelle. Le polynôme ~x^2+1~ convient : pour tout réel ~x~, $x^2+1\geqslant1$, donc **il n'a pas de racine réelle**.

   Soit maintenant ~P~ un polynôme de degré pair ~n~, dont le coefficient de ~x^n~ est ~1~, tel que ~P(0)<0~. Comme à la question 1), ~P(x)~ a la même limite que ~x^n~ en $+\infty$ et en $-\infty$. Comme ~n~ est pair, ces deux limites sont égales à $+\infty$. Il existe donc un réel ~u<0~ tel que ~P(u)>0~ et un réel ~v>0~ tel que ~P(v)>0~.

   La fonction ~P~ est continue sur $[u\,;0]$ et sur $[0\,;v]$, car c'est un polynôme.

   - Sur $[u\,;0]$ : ~P(u)>0~ et ~P(0)<0~, donc ~0~ est une valeur intermédiaire. D'après le théorème des valeurs intermédiaires, ~P~ a une racine dans cet intervalle.
   - Sur $[0\,;v]$ : ~P(0)<0~ et ~P(v)>0~. De même, ~P~ a une racine dans cet intervalle.

   Comme $P(0)\neq0$, aucune de ces racines n'est ~0~. **~P~ a au moins deux racines, une strictement négative et une strictement positive.**

3. On calcule :

   $$\begin{align*} P(-1) &= -1-3+1=-3 \\ P(0) &= 1 \\ P(1) &= 1-3+1=-1 \\ P(2) &= 32-12+1=21 \end{align*}$$

   **Les variations.** Pour tout réel ~x~ :

   $$P'(x)=5x^4-6x=x(5x^3-6)$$

   La fonction $x\mapsto5x^3$ est continue et strictement croissante sur $\mathbb{R}$. Elle vaut ~5~ pour ~x=1~ et ~40~ pour ~x=2~, et ~6~ est compris entre ~5~ et ~40~. D'après le théorème des valeurs intermédiaires, dans le cas strictement monotone, l'équation $5x^3=6$ a une unique solution $\beta$ dans $[1\,;2]$. Comme la fonction est strictement croissante sur $\mathbb{R}$, il n'y a pas d'autre solution ailleurs. **Donc $\beta$ est la seule solution réelle, et $1<\beta<2$.**

   Le signe de $P'(x)$ est celui du produit $x(5x^3-6)$. Le facteur $5x^3-6$ est négatif avant $\beta$ et positif après.

   ```variation
   variable: x
   domain: -inf, 0, \beta, +inf

   sign: x
     -inf,0: -
     0: z
     0,\beta: +
     \beta,+inf: +

   sign: 5x^3-6
     -inf,0: -
     0,\beta: -
     \beta: z
     \beta,+inf: +

   sign: P'(x)
     -inf,0: +
     0: z
     0,\beta: -
     \beta: z
     \beta,+inf: +

   variation: P(x)
     -inf: -inf, bottom
     0: 1, top
     \beta: P(\beta), bottom
     +inf: +inf, top
   ```

   La fonction ~P~ est strictement décroissante sur $[0\,;\beta]$ et $0<1<\beta$, donc $P(\beta)<P(1)=-1$. Ainsi, $P(\beta)<0$.

   La fonction ~P~ est continue. On applique le théorème des valeurs intermédiaires, dans le cas strictement monotone, sur trois intervalles.

   - Sur $]-\infty\,;0]$, ~P~ est strictement croissante. Sa limite en $-\infty$ est $-\infty$ et ~P(0)=1~ : elle s'annule une seule fois.
   - Sur $[0\,;\beta]$, ~P~ est strictement décroissante, de ~1~ à $P(\beta)<0$ : elle s'annule une seule fois.
   - Sur $[\beta\,;+\infty[$, ~P~ est strictement croissante. $P(\beta)<0$ et sa limite en $+\infty$ est $+\infty$ : elle s'annule une seule fois.

   Aucune de ces racines n'est ~0~ ni $\beta$, donc elles sont distinctes. **~P~ a exactement trois racines.**

4.
   a. Soit ~x~ un réel tel que ~|x|=M~. On a $M\geqslant1$, donc, pour tout entier ~k~ compris entre ~0~ et ~n-1~, $|x|^k=M^k\leqslant M^{n-1}$. D'après le rappel :

      $$\begin{align*} |P(x)-x^n| &\leqslant |a_{n-1}|M^{n-1}+\cdots+|a_0| \\ &\leqslant \left(|a_{n-1}|+\cdots+|a_0|\right)M^{n-1} \\ &\leqslant (M-1)M^{n-1} \end{align*}$$

      Or $(M-1)M^{n-1}=M^n-M^{n-1}$, qui est strictement inférieur à $M^n$. Donc $P(x)-x^n$ est strictement compris entre $-M^n$ et $M^n$.

      - Pour ~x=M~ : $P(M)-M^n>-M^n$, donc **~P(M)>0~**.
      - Pour ~x=-M~ : comme ~n~ est impair, $(-M)^n=-M^n$. Donc $P(-M)+M^n<M^n$, d'où **~P(-M)<0~**.

   b. Pour ~P(x)=x^5-3x^2+1~, on a ~M=1+3+1=5~ : on part de l'intervalle $[-5\,;5]$. On vérifie que ~P(-5)=-3199~ et que ~P(5)=3051~.

      ```python
      def p(x):
          return x**5 - 3*x**2 + 1

      def dichotomie(u, v, e):
          while v - u > e:
              m = (u+v) / 2
              if p(u) * p(m) <= 0:
                  v = m
              else:
                  u = m
          return u, v
      ```

      Le nombre `m` est le milieu de l'intervalle. Si le produit `p(u) * p(m)` est négatif ou nul, ~P~ change de signe ou s'annule entre `u` et `m` : il y a une racine dans la moitié gauche, et on la garde. Sinon, ~P~ a le même signe en `u` et en `m`, donc le changement de signe a lieu dans la moitié droite, et on garde celle-ci. La fonction ~P~ est continue, donc, d'après le théorème des valeurs intermédiaires, l'intervalle gardé contient toujours une racine. **La fonction renvoie les deux bornes d'un intervalle qui contient une racine de ~P~ et dont l'amplitude est inférieure ou égale à `e`.**

      On exécute `dichotomie(-5, 5, 0.001)`. Le programme renvoie `(-0.5615234375, -0.5609130859375)`. **On obtient la racine négative.** Au premier passage, le milieu de $[-5\,;5]$ est ~0~. Comme ~P(-5)<0~ et ~P(0)=1>0~, le programme garde $[-5\,;0]$ et abandonne $[0\,;5]$, où se trouvent les deux autres racines. La dichotomie ne donne qu'une racine à la fois.

      D'après les valeurs calculées à la question 3), ~P(0)>0~, ~P(1)<0~ et ~P(2)>0~. Les deux autres racines sont dans $]0\,;1[$ et dans $]1\,;2[$, et ~P~ change de signe sur chacun de ces intervalles. L'appel `dichotomie(0, 1, 0.001)` renvoie `(0.5986328125, 0.599609375)`. L'appel `dichotomie(1, 2, 0.001)` renvoie `(1.34765625, 1.3486328125)`.

      **Les trois racines sont environ ~-0.561~, ~0.599~ et ~1.348~.**
