Près de ~a~, une fonction dérivable qui s'annule en ~a~ ressemble à sa tangente. Le quotient de deux fonctions de ce type ressemble donc au quotient des pentes : c'est toute l'idée de la règle.

1.
   a. Comme ~f(a)=0~ et ~g(a)=0~, on a ~f(x)=f(x)-f(a)~ et ~g(x)=g(x)-g(a)~. De plus $x-a\neq0$ : on peut diviser le numérateur et le dénominateur par ~x-a~ sans changer le quotient. On obtient l'égalité demandée.

   b. Quand ~x~ se rapproche de ~a~, le premier taux de variation se rapproche de ~f'(a)~ et le second de ~g'(a)~, par définition du nombre dérivé. Comme $g'(a)\neq0$, la propriété sur la limite d'un quotient s'applique :

      $$\lim_{x\to a}\dfrac{f(x)}{g(x)}=\dfrac{f'(a)}{g'(a)}$$

2.
   a. Soit ~f(x)=x^2+x-6~ et ~g(x)=x^2-4~. On a ~f(2)=4+2-6=0~ et ~g(2)=4-4=0~ : c'est la forme $\dfrac{0}{0}$. De plus ~f'(x)=2x+1~ et ~g'(x)=2x~, donc ~f'(2)=5~ et ~g'(2)=4~, qui n'est pas nul. D'après la règle :

      $$\lim_{x\to2}\dfrac{x^2+x-6}{x^2-4}=\dfrac{5}{4}$$

   b. On a ~x^2+x-6=(x-2)(x+3)~ et ~x^2-4=(x-2)(x+2)~. Pour $x\neq2$, on simplifie par ~x-2~ :

      $$\dfrac{x^2+x-6}{x^2-4}=\dfrac{x+3}{x+2}$$

      Quand ~x~ se rapproche de ~2~, ce quotient se rapproche de $\dfrac{5}{4}$ : on retrouve le même résultat.

   c. Soit $f(x)=\sqrt{x}-1$ et ~g(x)=x^3-1~. On a ~f(1)=g(1)=0~, $f'(x)=\dfrac{1}{2\sqrt{x}}$ et ~g'(x)=3x^2~. Donc $f'(1)=\dfrac{1}{2}$ et ~g'(1)=3~, qui n'est pas nul :

      $$\lim_{x\to1}\dfrac{\sqrt{x}-1}{x^3-1}=\dfrac{1}{2}\times\dfrac{1}{3}=\dfrac{1}{6}$$

   d. Le numérateur et le dénominateur s'annulent en ~1~. Leurs dérivées sont $nx^{n-1}$ et $mx^{m-1}$, qui valent ~n~ et ~m~ en ~1~. Comme $m\neq0$ :

      $$\lim_{x\to1}\dfrac{x^n-1}{x^m-1}=\dfrac{n}{m}$$

3. Quand ~x~ se rapproche de ~1~, le numérateur se rapproche de ~2~ et le dénominateur de ~3~, qui n'est pas nul. La limite est donc **$\dfrac{2}{3}$**.

   Les dérivées de ~x+1~ et de ~x+2~ valent toutes les deux ~1~ : leur quotient vaut ~1~, ce qui n'est pas la limite. La règle ne s'applique pas, car **ce n'est pas une forme $\dfrac{0}{0}$** : le numérateur et le dénominateur ne s'annulent pas en ~1~. Il faut toujours vérifier cette condition avant de dériver.

4.
   a. Comme ~f(a)=g(a)=0~ :

      $$\begin{align*} k(a) &= 0\times g(x)-0\times f(x)=0 \\ k(x) &= f(x)g(x)-g(x)f(x)=0 \end{align*}$$

   b. Les nombres ~f(x)~ et ~g(x)~ sont des constantes, donc :

      $$k'(t)=f'(t)\times g(x)-g'(t)\times f(x)$$

      La fonction ~k~ est dérivable et $k(a)=k(x)$. D'après le théorème de Rolle, il existe un nombre ~c~ strictement compris entre ~a~ et ~x~ tel que $k'(c)=0$, c'est-à-dire :

      $$f'(c)\times g(x)=g'(c)\times f(x)$$

      Les nombres ~x~ et ~c~ sont proches de ~a~ et différents de ~a~, donc $g(x)\neq0$ et $g'(c)\neq0$. On divise les deux membres par $g(x)\times g'(c)$ :

      $$\dfrac{f(x)}{g(x)}=\dfrac{f'(c)}{g'(c)}$$

   c. Le nombre ~c~ est coincé entre ~a~ et ~x~. Quand ~x~ se rapproche de ~a~, **~c~ se rapproche aussi de ~a~**, sans être égal à ~a~. Donc $\dfrac{f'(c)}{g'(c)}$ se rapproche de ~L~. Or ce quotient est égal à $\dfrac{f(x)}{g(x)}$. Donc :

      $$\lim_{x\to a}\dfrac{f(x)}{g(x)}=L$$

5.
   a. ~f(1)=1-3+2=0~ et ~g(1)=1-2+1=0~. De plus ~f'(x)=3x^2-3~ et ~g'(x)=2x-2~, donc ~f'(1)=0~ et ~g'(1)=0~ : la règle simple ne s'applique pas. Pour $x\neq1$ :

      $$\dfrac{f'(x)}{g'(x)}=\dfrac{3(x-1)(x+1)}{2(x-1)}=\dfrac{3(x+1)}{2}$$

      Près de ~1~, ~g(x)=(x-1)^2~ et ~g'(x)=2(x-1)~ ne s'annulent qu'en ~1~ : la règle générale s'applique. Quand ~x~ se rapproche de ~1~, $\dfrac{3(x+1)}{2}$ se rapproche de ~3~, donc :

      $$\lim_{x\to1}\dfrac{x^3-3x+2}{x^2-2x+1}=3$$

   b. On développe :

      $$\begin{align*} (x-1)^2(x+2) &= (x^2-2x+1)(x+2) \\ &= x^3-3x+2 \end{align*}$$

      Pour $x\neq1$, le quotient est donc égal à $\dfrac{(x-1)^2(x+2)}{(x-1)^2}=x+2$, qui se rapproche de ~3~ quand ~x~ se rapproche de ~1~ : le résultat est confirmé.

   c. On a $f'(x)=\dfrac{1}{\sqrt{x}}-1=\dfrac{1-\sqrt{x}}{\sqrt{x}}$. Comme ~g(x)=x^2-2x+1~, on a ~g'(x)=2x-2=2(x-1)~. Pour $x\neq1$ :

      $$\begin{align*} \dfrac{f'(x)}{g'(x)} &= \dfrac{1-\sqrt{x}}{\sqrt{x}}\times\dfrac{1}{2(\sqrt{x}-1)(\sqrt{x}+1)} \\ &= -\dfrac{1}{2\sqrt{x}(1+\sqrt{x})} \end{align*}$$

      car $\dfrac{1-\sqrt{x}}{\sqrt{x}-1}=-1$.

   d. On a $f(1)=2-1-1=0$ et ~g(1)=0~, et ~g~ et ~g'~ ne s'annulent qu'en ~1~ : la règle générale s'applique. Quand ~x~ se rapproche de ~1~, $\sqrt{x}$ se rapproche de ~1~, donc $2\sqrt{x}(1+\sqrt{x})$ se rapproche de ~4~ :

      $$\lim_{x\to1}\dfrac{2\sqrt{x}-x-1}{(x-1)^2}=-\dfrac{1}{4}$$
