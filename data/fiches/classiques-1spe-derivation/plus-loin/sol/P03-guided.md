Tout repose sur une idée : entre deux points de même hauteur, une courbe sans cassure passe par un sommet ou par un creux, où sa tangente est horizontale. On ramène ensuite le cas général à celui-ci en retranchant la sécante.

1.
   a. Le nombre ~c~ est strictement compris entre ~a~ et ~b~, et ~f~ admet un maximum ou un minimum en ~c~. D'après le rappel, **~f'(c)=0~**.

   b. Le maximum de ~f~ vaut ~f(a)~ ou ~f(b)~, et le minimum aussi. Or ~f(a)=f(b)~ : le maximum et le minimum sont **égaux**. Toutes les valeurs de ~f~ sont comprises entre les deux, donc ~f~ est **constante** sur $[a\,;b]$. Sa dérivée est nulle partout, et n'importe quel nombre ~c~ strictement compris entre ~a~ et ~b~ convient.

      L'un des deux cas se produit toujours. Dans chacun, il existe un nombre ~c~ strictement compris entre ~a~ et ~b~ tel que ~f'(c)=0~ : **le théorème de Rolle est démontré**.

2.
   a. ~f(0)=0*(-4)^2=0~ et ~f(4)=4*0^2=0~, donc ~f(0)=f(4)~. On développe, puis on dérive :

      $$\begin{align*} f(x) &= x(x^2-8x+16) \\ &= x^3-8x^2+16x \\ f'(x) &= 3x^2-16x+16 \end{align*}$$

      Le discriminant vaut $\Delta=(-16)^2-4\times3\times16=64$. Les solutions de ~f'(x)=0~ sont :

      $$\dfrac{16-8}{6}=\dfrac{4}{3} \text{ et } \dfrac{16+8}{6}=4$$

      Le nombre ~4~ est une borne de l'intervalle. Le seul nombre strictement compris entre ~0~ et ~4~ est **$c=\dfrac{4}{3}$**.

   b. $g(-1)=|-1|=1$ et $g(1)=|1|=1$, donc ~g(-1)=g(1)~. Pour ~x<0~, ~g(x)=-x~ et ~g'(x)=-1~. Pour ~x>0~, ~g(x)=x~ et ~g'(x)=1~. La dérivée ne s'annule jamais : **aucun nombre ~c~ ne convient**.

      Cela ne contredit pas le théorème, car la fonction valeur absolue n'est **pas dérivable en ~0~** : sa courbe y a une pointe. Le théorème de Rolle ne s'applique pas sur $[-1\,;1]$.

3.
   a. ~g(a)=f(a)-f(a)-p*0=0~. Par définition de ~p~, on a ~p(b-a)=f(b)-f(a)~, donc :

      $$g(b)=f(b)-f(a)-(f(b)-f(a))=0$$

   b. ~f(a)~ est une constante et ~p(x-a)~ est une expression affine de coefficient directeur ~p~, donc ~g'(x)=f'(x)-p~.

      La fonction ~g~ est dérivable sur $[a\,;b]$ et ~g(a)=g(b)~. D'après le théorème de Rolle, il existe un nombre ~c~ strictement compris entre ~a~ et ~b~ tel que ~g'(c)=0~, c'est-à-dire :

      $$f'(c)=p=\dfrac{f(b)-f(a)}{b-a}$$

   c. La tangente au point d'abscisse ~c~ a pour pente ~f'(c)=p~, comme la sécante $(AB)$ : **ces deux droites sont parallèles**.

4.
   a. La pente de la sécante est :

      $$p=\dfrac{b^2-a^2}{b-a}=\dfrac{(b-a)(b+a)}{b-a}=a+b$$

      Comme ~f'(x)=2x~, l'égalité ~f'(c)=p~ s'écrit ~2c=a+b~, donc **$c=\dfrac{a+b}{2}$** : c'est le milieu de l'intervalle.

   b. La pente de la sécante est :

      $$p=\dfrac{\dfrac{1}{4}-1}{4-1}=-\dfrac{3}{4}\times\dfrac{1}{3}=-\dfrac{1}{4}$$

      Comme $f'(x)=-\dfrac{1}{x^2}$, l'égalité ~f'(c)=p~ s'écrit ~c^2=4~. Le nombre ~c~ est compris entre ~1~ et ~4~, donc **~c=2~**.

5.
   a. Soit ~a~ et ~b~ deux nombres de $I$ tels que ~a<b~. D'après le théorème des accroissements finis, il existe un nombre ~c~ compris entre ~a~ et ~b~ tel que :

      $$f(b)-f(a)=f'(c)(b-a)$$

      Le nombre ~c~ appartient à $I$, donc ~f'(c)>0~. De plus ~b-a>0~. Donc ~f(b)-f(a)>0~, c'est-à-dire ~f(a)<f(b)~. Ceci est vrai pour tous nombres ~a<b~ de $I$ : **~f~ est strictement croissante sur $I$**.

   b. $d'(t)$ est la **vitesse instantanée** de la voiture à l'instant ~t~, en km/h. Le trajet dure ~0.5~ h, avec $d(0)=0$ et $d(0.5)=75$. D'après le théorème des accroissements finis, il existe un instant ~c~ entre ~0~ et ~0.5~ tel que :

      $$d'(c)=\dfrac{d(0.5)-d(0)}{0.5-0}=\dfrac{75}{0.5}=150$$

      La voiture a roulé à **~150~ km/h à un instant au moins** : elle a dépassé la limite de ~130~ km/h, même si personne n'a mesuré sa vitesse à cet instant.

   c. La fonction $f(x)=\sqrt{x}$ est dérivable sur $]0\,;+\infty[$, donc sur $[x\,;x+1]$ puisque ~x>0~. L'intervalle a pour longueur ~1~ et $f'(c)=\dfrac{1}{2\sqrt{c}}$. Il existe donc un nombre ~c~ tel que ~x<c<x+1~ et :

      $$\sqrt{x+1}-\sqrt{x}=\dfrac{1}{2\sqrt{c}}$$

      La fonction racine carrée est strictement croissante, donc $0<2\sqrt{x}<2\sqrt{c}<2\sqrt{x+1}$. En passant à l'inverse, l'ordre change :

      $$\dfrac{1}{2\sqrt{x+1}}<\dfrac{1}{2\sqrt{c}}<\dfrac{1}{2\sqrt{x}}$$

      Le nombre du milieu est $\sqrt{x+1}-\sqrt{x}$ : l'encadrement est démontré.

   d. Pour ~x=10000~, $\sqrt{x}=100$. La borne de droite vaut $\dfrac{1}{200}=0.005$.

      Pour la borne de gauche, ~100.2^2=10040.04~, qui est supérieur à ~10001~, donc $\sqrt{10001}<100.2$. Ainsi :

      $$\dfrac{1}{2\sqrt{10001}}>\dfrac{1}{200.4}>0.00499$$

      car ~200.4*0.00499=0.999996~, qui est inférieur à ~1~. Donc :

      $$0.00499<\sqrt{10001}-100<0.005$$

      Sans calculatrice, on sait que $\sqrt{10001}$ est compris entre ~100.00499~ et ~100.005~.
