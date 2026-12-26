La dérivée de $S_n$ est une somme de cosinus qui se réduit à un quotient très simple. Son signe donne la place des bosses, et l'ordinateur donne leur hauteur.

1.
   a. Pour tout entier $m$, $\sin(m(-x))=-\sin(mx)$. Tous les termes de la somme changent de signe, donc $S_n(-x)=-S_n(x)$ : la fonction est **impaire**.

      De plus, $\sin(m(x+2\pi))=\sin(mx+2m\pi)=\sin(mx)$, car $m$ est entier. Aucun terme ne change, donc $S_n(x+2\pi)=S_n(x)$.

   b. On a $m(\pi-x)=m\pi-mx$. Comme $m$ est impair, $m\pi$ est égal à $\pi$ plus un multiple de $2\pi$. Donc :

      $$\sin(m\pi-mx)=\sin(\pi-mx)=\sin(mx)$$

      C'est vrai pour chaque terme de la somme, donc **$S_n(\pi-x)=S_n(x)$**. Les réels $x$ et $\pi-x$ sont symétriques par rapport à $\dfrac{\pi}{2}$ : la courbe a pour axe de symétrie la droite d'équation $x=\dfrac{\pi}{2}$.

   c. Si on connaît $S_n$ sur $\left[0\,;\dfrac{\pi}{2}\right]$, la symétrie d'axe $x=\dfrac{\pi}{2}$ la donne sur $[0\,;\pi]$. L'imparité la donne ensuite sur $[-\pi\,;\pi]$, un intervalle de longueur $2\pi$. La période donne le reste.

2.
   a. Les sinus de $\dfrac{\pi}{2}$, $\dfrac{3\pi}{2}$, $\dfrac{5\pi}{2}$ et $\dfrac{7\pi}{2}$ valent $1$, $-1$, $1$ et $-1$. Donc :

      $$\begin{align*} S_1\left(\dfrac{\pi}{2}\right) &= \dfrac{4}{\pi}\approx1.273 \\ S_2\left(\dfrac{\pi}{2}\right) &= \dfrac{4}{\pi}\left(1-\dfrac{1}{3}\right)\approx0.849 \\ S_3\left(\dfrac{\pi}{2}\right) &= \dfrac{4}{\pi}\left(1-\dfrac{1}{3}+\dfrac{1}{5}\right)\approx1.103 \\ S_4\left(\dfrac{\pi}{2}\right) &= \dfrac{4}{\pi}\left(1-\dfrac{1}{3}+\dfrac{1}{5}-\dfrac{1}{7}\right)\approx0.922 \end{align*}$$

      Ces valeurs sont tour à tour au-dessus et au-dessous de $c\left(\dfrac{\pi}{2}\right)=1$, et elles s'en rapprochent.

   b. La somme de $n$ termes est égale à $\dfrac{\pi}{4}S_n\left(\dfrac{\pi}{2}\right)$. D'après le résultat admis, $S_n\left(\dfrac{\pi}{2}\right)$ tend vers $c\left(\dfrac{\pi}{2}\right)=1$. Par produit, la somme tend vers **$\dfrac{\pi}{4}$**.

3.
   a. Comme $\cos(-b)=\cos(b)$ et $\sin(-b)=-\sin(b)$ :

      $$\sin(a-b)=\sin(a)\cos(b)-\cos(a)\sin(b)$$

      On prend $a=mx$ et $b=x$ dans les deux formules, puis on soustrait. Les termes $\sin(mx)\cos(x)$ s'annulent :

      $$\begin{align*} &\sin(mx+x)-\sin(mx-x) \\ &= 2\cos(mx)\sin(x) \end{align*}$$

      C'est l'égalité demandée, car $mx+x=(m+1)x$ et $mx-x=(m-1)x$.

   b. La dérivée de $\dfrac{\sin(3x)}{3}$ est $\dfrac{3\cos(3x)}{3}=\cos(3x)$. De même pour le terme suivant. Donc :

      $$S_3'(x)=\dfrac{4}{\pi}\left(\cos(x)+\cos(3x)+\cos(5x)\right)$$

      On applique l'égalité de la question a) avec $m=1$, $m=3$ et $m=5$ :

      $$\begin{align*} 2\sin(x)\cos(x) &= \sin(2x)-\sin(0) \\ 2\sin(x)\cos(3x) &= \sin(4x)-\sin(2x) \\ 2\sin(x)\cos(5x) &= \sin(6x)-\sin(4x) \end{align*}$$

      On additionne : $\sin(2x)$ et $\sin(4x)$ disparaissent, et $\sin(0)=0$. Il reste $\sin(6x)$. En multipliant par $\dfrac{4}{\pi}$, on obtient **$2\sin(x)S_3'(x)=\dfrac{4}{\pi}\sin(6x)$**.

   c. Pour $n$ quelconque, $m$ prend les valeurs $1$, $3$, …, $2n-1$. Chaque ligne commence par le sinus que la ligne suivante retranche. Il ne reste que le premier terme de la dernière ligne, $\sin((2n-1+1)x)=\sin(2nx)$, et $-\sin(0)=0$. Donc :

      $$2\sin(x)S_n'(x)=\dfrac{4}{\pi}\sin(2nx)$$

      Sur $]0\,;\pi[$, $\sin(x)$ n'est pas nul. On divise par $2\sin(x)$ :

      $$S_n'(x)=\dfrac{2}{\pi}\times\dfrac{\sin(2nx)}{\sin(x)}$$

4.
   a. Quand $x$ parcourt $\left]0\,;\dfrac{\pi}{2}\right]$, $4x$ parcourt $]0\,;2\pi]$.

      - Si $0<x<\dfrac{\pi}{4}$, alors $0<4x<\pi$ et $\sin(4x)>0$.
      - Si $\dfrac{\pi}{4}<x<\dfrac{\pi}{2}$, alors $\pi<4x<2\pi$ et $\sin(4x)<0$.
      - $\sin(4x)=0$ pour $x=\dfrac{\pi}{4}$ et pour $x=\dfrac{\pi}{2}$.

   b. Sur $\left]0\,;\dfrac{\pi}{2}\right]$, $\sin(x)>0$, donc $S_2'(x)=\dfrac{2}{\pi}\times\dfrac{\sin(4x)}{\sin(x)}$ est du signe de $\sin(4x)$. En $0$, $S_2'(0)=\dfrac{4}{\pi}(1+1)=\dfrac{8}{\pi}>0$. On calcule les valeurs :

      $$\begin{align*} S_2\left(\dfrac{\pi}{4}\right) &= \dfrac{4}{\pi}\left(\dfrac{\sqrt{2}}{2}+\dfrac{1}{3}\times\dfrac{\sqrt{2}}{2}\right) \\ &= \dfrac{4}{\pi}\times\dfrac{2\sqrt{2}}{3} \\ &= \dfrac{8\sqrt{2}}{3\pi}\approx1.200 \end{align*}$$

      et $S_2\left(\dfrac{\pi}{2}\right)=\dfrac{4}{\pi}\times\dfrac{2}{3}=\dfrac{8}{3\pi}\approx0.849$.

      ```variation
      variable: x
      domain: 0, \frac{\pi}{4}, \frac{\pi}{2}

      sign: S_2'(x)
        0,\frac{\pi}{4}: +
        \frac{\pi}{4}: z
        \frac{\pi}{4},\frac{\pi}{2}: -
        \frac{\pi}{2}: z

      variation: S_2(x)
        0: 0, bottom
        \frac{\pi}{4}: \frac{8\sqrt{2}}{3\pi}, top
        \frac{\pi}{2}: \frac{8}{3\pi}, bottom
      ```

5.
   a. Sur $]0\,;\pi[$, $S_n'(x)=0$ équivaut à $\sin(2nx)=0$, c'est-à-dire à $2nx=j\pi$, où $j$ est un entier. Donc $x=\dfrac{j\pi}{2n}$. La condition $0<x<\pi$ donne $0<j<2n$ : $j$ va de $1$ à $2n-1$. L'équation a **$2n-1$ solutions**.

   b. Si $0<x<\dfrac{\pi}{2n}$, alors $0<2nx<\pi$, donc $\sin(2nx)>0$. Comme $\sin(x)>0$, on a $S_n'(x)>0$ : $S_n$ est **croissante** sur $\left[0\,;\dfrac{\pi}{2n}\right]$.

      Si $n\geqslant2$, on regarde $\dfrac{\pi}{2n}<x<\dfrac{\pi}{n}$. Cet intervalle est contenu dans $]0\,;\pi[$, et $\pi<2nx<2\pi$, donc $\sin(2nx)<0$ et $S_n'(x)<0$ : $S_n$ est **décroissante** juste après $\dfrac{\pi}{2n}$.

6.
   a. Le terme ajouté est $\dfrac{\sin(mx)}{m}$ :

      ```python
      s = s + sin(m * x) / m
      ```

      Le programme affiche, à ~0.0001~ près :

      | $n$ | $h_n$ | $n$ | $h_n$ |
      | --- | --- | --- | --- |
      | $1$ | $1.2732$ | $5$ | $1.1823$ |
      | $2$ | $1.2004$ | $10$ | $1.1798$ |
      | $3$ | $1.1884$ | $50$ | $1.1790$ |

   b. La position $\dfrac{\pi}{2n}$ tend vers $0$ : la bosse **se colle au saut**. Mais sa hauteur ne tend pas vers $1$. La suite est décroissante, donc tous ses termes sont supérieurs ou égaux à sa limite : la bosse **dépasse toujours $1$ d'au moins $0.17$**. Elle devient très étroite, sans jamais s'aplatir.

      ```courbe
      x: -pi ; pi
      y: -2 ; 2
      grille: pi/2 ; 1
      c(x) = -1 sur ]-pi ; 0[   noir
      d(x) = 1 sur ]0 ; pi[   noir
      f(x) = 4/pi*(sin(x))   vert pointillé
      g(x) = 4/pi*(sin(x)+sin(3*x)/3)   orange
      h(x) = 4/pi*(sin(x)+sin(3*x)/3+sin(5*x)/5+sin(7*x)/7+sin(9*x)/9)   bleu
      taille: grande
      description: Le signal carré (noir) et les sommes S₁ (vert, en tirets), S₂ (orange) et S₅ (bleu) entre -π et π. Quand n augmente, la courbe suit mieux le signal carré, mais sa première bosse, près de 0, dépasse toujours 1.
      ```

      En noir, le signal carré ; en vert, en tirets, $S_1$ ; en orange, $S_2$ ; en bleu, $S_5$.

   c. La bosse est à gauche de $0.1$ quand $\dfrac{\pi}{2n}<0.1$, c'est-à-dire $n>5\pi\approx15.7$. C'est vrai **à partir de $n=16$**.

      Il n'y a pas de contradiction. Dans la limite admise, $x$ est **fixé** : dès que $n>\dfrac{\pi}{2x}$, la bosse est passée à gauche de $x$, puis elle s'en éloigne en se rapprochant de $0$. La valeur $S_n(x)$ peut donc tendre vers $1$. La hauteur $h_n$, elle, est mesurée en un point qui **change avec $n$** et suit la bosse.

   d. Quand $x$ augmente de $2\pi$, $3x$ augmente de $3\times2\pi$ : le motif de $\sin(3x)$ se répète $3$ fois plus souvent. Sa fréquence est $3\times440=1320$ Hz. De même, celle de $\sin(5x)$ est $5\times440=2200$ Hz. Un signal carré de $440$ Hz contient ainsi les fréquences $440$, $1320$, $2200$ Hz, et ainsi de suite.
