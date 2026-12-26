L'idée est de reconnaître le début d'un carré : on obtient la forme canonique, et **c'est elle qui donne le signe**. Si on peut la factoriser, on finit par un tableau de signes.

1.
   a. On a ~(x-2)^2=x^2-4x+4~, donc ~x^2-4x=(x-2)^2-4~ :

      $$\begin{align*} x^2-4x-5 &= (x-2)^2-4-5 \\ &= (x-2)^2-9 \end{align*}$$

      Comme $9=3^2$, on factorise la différence de deux carrés :

      $$\begin{align*} (x-2)^2-9 &= (x-2)^2-3^2 \\ &= (x-2-3)(x-2+3) \\ &= (x-5)(x+1) \end{align*}$$

      Le nombre ~x+1~ est nul pour ~x=-1~, et ~x-5~ est nul pour ~x=5~. Leur coefficient est ~1~, positif : chacun est négatif avant la valeur qui l'annule, et positif après.

      ```variation
      variable: x
      domain: -inf, -1, 5, +inf

      sign: x+1
        -inf,-1: -
        -1: z
        -1,5: +
        5,+inf: +

      sign: x-5
        -inf,-1: -
        -1,5: -
        5: z
        5,+inf: +

      sign: x^2-4x-5
        -inf,-1: +
        -1: z
        -1,5: -
        5: z
        5,+inf: +
      ```

      Le trinôme est **strictement négatif sur $]-1\,;5[$**, nul en ~-1~ et en ~5~, et strictement positif sur $]-\infty\,;-1[$ et sur $]5\,;+\infty[$.

   b. On a ~(x+1)^2=x^2+2x+1~, donc ~x^2+2x=(x+1)^2-1~ :

      $$\begin{align*} x^2+2x+5 &= (x+1)^2-1+5 \\ &= (x+1)^2+4 \end{align*}$$

      Un carré est toujours positif ou nul, donc $(x+1)^2+4\geqslant4$. Le trinôme est **strictement positif pour tout réel ~x~** : il n'est jamais nul, jamais négatif, et aucun tableau n'est nécessaire.

   c. On met ~-1~ en facteur : ~-x^2+6x-8=-(x^2-6x+8)~. On étudie d'abord le trinôme entre parenthèses. Comme ~x^2-6x=(x-3)^2-9~ :

      $$\begin{align*} x^2-6x+8 &= (x-3)^2-9+8 \\ &= (x-3)^2-1 \end{align*}$$

      $$\begin{align*} (x-3)^2-1 &= (x-3)^2-1^2 \\ &= (x-3-1)(x-3+1) \\ &= (x-4)(x-2) \end{align*}$$

      La forme canonique est donc ~-x^2+6x-8=-(x-3)^2+1~, et la forme factorisée est ~-(x-2)(x-4)~. Le nombre ~x-2~ est nul pour ~x=2~, et ~x-4~ est nul pour ~x=4~. Chacun est négatif avant, et positif après. La dernière ligne est l'opposé de la précédente.

      ```variation
      variable: x
      domain: -inf, 2, 4, +inf

      sign: x-2
        -inf,2: -
        2: z
        2,4: +
        4,+inf: +

      sign: x-4
        -inf,2: -
        2,4: -
        4: z
        4,+inf: +

      sign: x^2-6x+8
        -inf,2: +
        2: z
        2,4: -
        4: z
        4,+inf: +

      sign: -x^2+6x-8
        -inf,2: -
        2: z
        2,4: +
        4: z
        4,+inf: -
      ```

      Le trinôme ~-x^2+6x-8~ est **strictement positif sur $]2\,;4[$**, nul en ~2~ et en ~4~, et strictement négatif sur $]-\infty\,;2[$ et sur $]4\,;+\infty[$. Le signe « moins » a tout retourné.

   d. On a ~(x-1)^2=x^2-2x+1~, donc ~x^2-2x=(x-1)^2-1~ :

      $$\begin{align*} x^2-2x-2 &= (x-1)^2-1-2 \\ &= (x-1)^2-3 \end{align*}$$

      Le nombre ~3~ n'est pas le carré d'un entier, mais $3=(\sqrt{3})^2$ :

      $$\begin{align*} (x-1)^2-3 &= (x-1)^2-(\sqrt{3})^2 \\ &= (x-1-\sqrt{3})(x-1+\sqrt{3}) \end{align*}$$

      Le nombre $x-1+\sqrt{3}$ est nul pour $x=1-\sqrt{3}$, et $x-1-\sqrt{3}$ est nul pour $x=1+\sqrt{3}$. Chacun est négatif avant, et positif après. La plus petite des deux valeurs est $1-\sqrt{3}$ : on la place en premier.

      ```variation
      variable: x
      domain: -inf, 1-\sqrt{3}, 1+\sqrt{3}, +inf

      sign: x-1+\sqrt{3}
        -inf,1-\sqrt{3}: -
        1-\sqrt{3}: z
        1-\sqrt{3},1+\sqrt{3}: +
        1+\sqrt{3},+inf: +

      sign: x-1-\sqrt{3}
        -inf,1-\sqrt{3}: -
        1-\sqrt{3},1+\sqrt{3}: -
        1+\sqrt{3}: z
        1+\sqrt{3},+inf: +

      sign: x^2-2x-2
        -inf,1-\sqrt{3}: +
        1-\sqrt{3}: z
        1-\sqrt{3},1+\sqrt{3}: -
        1+\sqrt{3}: z
        1+\sqrt{3},+inf: +
      ```

      Le trinôme est **strictement négatif sur $]1-\sqrt{3}\,;1+\sqrt{3}[$**, nul en $1-\sqrt{3}$ et en $1+\sqrt{3}$, et strictement positif sur $]-\infty\,;1-\sqrt{3}[$ et sur $]1+\sqrt{3}\,;+\infty[$.

2.
   a. On a ~x^2+6x=(x+3)^2-9~, donc ~x^2+6x+c=(x+3)^2+c-9~.

      Un carré est toujours positif ou nul, donc $(x+3)^2+c-9\geqslant c-9$. On distingue deux cas.

      Si $c>9$, alors ~c-9>0~ : le trinôme est strictement positif pour tout réel ~x~.

      Si $c\leqslant9$, on choisit ~x=-3~. Le carré est nul, et le trinôme vaut ~c-9~, qui est négatif ou nul : ~x=-3~ ne convient pas.

      Le trinôme est donc strictement positif pour tout réel ~x~ **exactement quand $c>9$**.

   b. La moitié de $b$ est $\dfrac{b}{2}$. On développe :

      $$\begin{align*} \left(x+\dfrac{b}{2}\right)^2 &= x^2+2\times x\times\dfrac{b}{2}+\left(\dfrac{b}{2}\right)^2 \\ &= x^2+bx+\dfrac{b^2}{4} \end{align*}$$

      Donc $x^2+bx=\left(x+\dfrac{b}{2}\right)^2-\dfrac{b^2}{4}$. On ajoute $c$ pour obtenir la forme canonique :

      $$x^2+bx+c=\left(x+\dfrac{b}{2}\right)^2+c-\dfrac{b^2}{4}$$

      On raisonne comme avec ~x^2+6x+c~. Le carré est toujours positif ou nul, et il est nul pour $x=-\dfrac{b}{2}$. La plus petite valeur du trinôme est donc $c-\dfrac{b^2}{4}$.

      Si ce nombre est strictement positif, le trinôme est strictement positif pour tout réel ~x~. Sinon, le trinôme n'est pas strictement positif pour $x=-\dfrac{b}{2}$.

      La condition cherchée est donc $c-\dfrac{b^2}{4}>0$. On multiplie par ~4~, qui est positif, donc le sens ne change pas. On multiplie ensuite par ~-1~, qui est négatif, donc le sens change. Ces inéquations sont équivalentes :

      $$\begin{align*} c-\dfrac{b^2}{4} &> 0 \\ 4c-b^2 &> 0 \\ b^2-4c &< 0 \end{align*}$$

      **Le trinôme est strictement positif pour tout réel ~x~ si et seulement si ~b^2-4c<0~.**

      On contrôle avec ~x^2+2x+5~, toujours strictement positif : $2^2-4\times5=-16$, et ce nombre est bien négatif.

3.
   a. On étudie le signe de ~h(t)-16~ :

      $$\begin{align*} h(t)-16 &= -5t^2+20t+1-16 \\ &= -5t^2+20t-15 \\ &= -5(t^2-4t+3) \end{align*}$$

      On a ~(t-2)^2=t^2-4t+4~, donc ~t^2-4t=(t-2)^2-4~ :

      $$\begin{align*} t^2-4t+3 &= (t-2)^2-4+3 \\ &= (t-2)^2-1 \\ &= (t-2-1)(t-2+1) \\ &= (t-3)(t-1) \end{align*}$$

      Donc ~h(t)-16=-5(t-1)(t-3)~. Le nombre ~t-1~ est nul pour ~t=1~, négatif avant et positif après. Le nombre ~t-3~ est nul pour ~t=3~, négatif avant et positif après. On multiplie enfin par ~-5~, qui est négatif : les signes de la dernière ligne sont retournés.

      ```variation
      variable: t
      domain: 0, 1, 3, 4

      sign: t-1
        0,1: -
        1: z
        1,3: +
        3,4: +

      sign: t-3
        0,1: -
        1,3: -
        3: z
        3,4: +

      sign: t^2-4t+3
        0,1: +
        1: z
        1,3: -
        3: z
        3,4: +

      sign: h(t)-16
        0,1: -
        1: z
        1,3: +
        3: z
        3,4: -
      ```

      Le ballon est à ~16~ mètres ou plus quand $h(t)-16\geqslant0$, donc quand ~t~ est dans $[1\,;3]$. Les bornes sont comprises, car la hauteur y est exactement de ~16~ mètres. Comme ~3-1=2~, **le ballon est à ~16~ mètres ou plus pendant ~2~ secondes**, de ~1~ s à ~3~ s.

   b. On a ~t^2-4t=(t-2)^2-4~. On met ~-5~ en facteur dans les deux premiers termes :

      $$\begin{align*} h(t) &= -5(t^2-4t)+1 \\ &= -5((t-2)^2-4)+1 \\ &= -5(t-2)^2+20+1 \\ &= -5(t-2)^2+21 \end{align*}$$

      Le nombre ~-5(t-2)^2~ est négatif ou nul, car c'est le produit d'un nombre négatif et d'un carré. Donc $h(t)\leqslant21$, avec égalité seulement pour ~t=2~.

      **La hauteur maximale est de ~21~ mètres, atteinte au bout de ~2~ secondes.**
