Tout vient d'une factorisation : l'écart vertical entre la corde et la parabole est $(x-a)(b-x)$.

1. On a $A(a\,;a^2)$ et $B(b\,;b^2)$. Le coefficient directeur de $(AB)$ est $\dfrac{b^2-a^2}{b-a}=a+b$. La droite d'équation $y=(a+b)x-ab$ a ce coefficient directeur, et elle passe par ~A~, car $(a+b)a-ab=a^2$ : c'est $(AB)$.

   L'écart entre la corde et la parabole est $(a+b)x-ab-x^2=(x-a)(b-x)$ : on le vérifie en développant. Sur $[a\,;b]$, les deux facteurs sont positifs : la corde est au-dessus de la parabole. L'aire est donc l'intégrale de cet écart, une fonction continue.

   On écrit $b-x=(b-a)-(x-a)$, donc :

   $$(x-a)(b-x)=(b-a)(x-a)-(x-a)^2$$

   Des primitives de $x-a$ et de $(x-a)^2$ sont $\dfrac{(x-a)^2}{2}$ et $\dfrac{(x-a)^3}{3}$ : on le vérifie en dérivant. L'aire est :

   $$\begin{align*} &\left[(b-a)\dfrac{(x-a)^2}{2}-\dfrac{(x-a)^3}{3}\right]_a^b \\ &= \dfrac{(b-a)^3}{2}-\dfrac{(b-a)^3}{3} \end{align*}$$

   **L'aire comprise entre la corde et la parabole est $\dfrac{(b-a)^3}{6}$.**

2. On pose $c=\dfrac{a+b}{2}$. La verticale passant par ~C~ coupe $[AB]$ en ~D~. D'après la question 1), $CD=(c-a)(b-c)$. Or $c-a=b-c=\dfrac{b-a}{2}$, donc $CD=\dfrac{(b-a)^2}{4}$.

   Le segment $[CD]$ coupe ~ABC~ en deux triangles de base ~CD~. Leurs hauteurs, horizontales, sont $c-a$ et $b-c$ : leur somme est $b-a$. L'aire de ~ABC~ est donc :

   $$\dfrac{1}{2}\times\dfrac{(b-a)^2}{4}\times(b-a)=\dfrac{(b-a)^3}{8}$$

   Or $\dfrac{4}{3}\times\dfrac{(b-a)^3}{8}=\dfrac{(b-a)^3}{6}$. **L'aire comprise entre la corde et la parabole est égale aux $\dfrac{4}{3}$ de celle du triangle.**

3.
   a. D'après la question 2), l'aire d'un triangle construit ainsi sur une corde est $\dfrac{1}{8}$ du cube de l'écart entre les abscisses des extrémités. À chaque étape, cet écart est divisé par ~2~, donc l'aire d'un triangle est divisée par ~8~. Chaque triangle en donne deux : l'aire ajoutée est divisée par ~4~ d'une étape à la suivante. C'est une somme de termes d'une suite géométrique :

      $$\begin{align*} S_n &= T\left(1+\dfrac{1}{4}+\ldots+\dfrac{1}{4^n}\right) \\ &= T\times\dfrac{1-\frac{1}{4^{n+1}}}{1-\frac{1}{4}} \end{align*}$$

      **Donc $S_n=\dfrac{4}{3}T\left(1-\dfrac{1}{4^{n+1}}\right)$.**
   b. D'après la question 2), l'aire du domaine est $\dfrac{4}{3}T$. Après ~n~ étapes, il reste à couvrir :

      $$\dfrac{4}{3}T-S_n=\dfrac{4}{3}T\times\dfrac{1}{4^{n+1}}$$

      Comme $-1<\dfrac{1}{4}<1$, ce reste tend vers ~0~. **Oui : l'aire non couverte devient aussi petite que l'on veut**, et $S_n$ tend vers $\dfrac{4}{3}T$. Il reste pourtant toujours une aire strictement positive : aucun nombre fini d'étapes ne suffit.
