On calcule la même distance de deux façons, avant et après une rotation : on obtient $\cos(a-b)$. Toutes les autres formules s'en déduisent.

1. Avec ~a=b=0~ : $\cos(0+0)=1$, mais $\cos0+\cos0=2$. **Le cosinus d'une somme n'est pas la somme des cosinus.**

2.
   a. On a $M(\cos a\,;\sin a)$ et $N(\cos b\,;\sin b)$. Donc :

      $$\begin{align*} MN^2 &= (\cos b-\cos a)^2+(\sin b-\sin a)^2 \\ &= \cos^2a+\sin^2a+\cos^2b+\sin^2b \\ &\ \ \ -2\cos a\cos b-2\sin a\sin b \\ &= 2-2(\cos a\cos b+\sin a\sin b) \end{align*}$$

      On a utilisé deux fois l'égalité $\cos^2t+\sin^2t=1$.

   b. On a $M'(\cos(a-b)\,;\sin(a-b))$ et $I(1\,;0)$. Donc :

      $$\begin{align*} IM'^2 &= (\cos(a-b)-1)^2+\sin^2(a-b) \\ &= 1-2\cos(a-b)+1 \\ &= 2-2\cos(a-b) \end{align*}$$

   c. La rotation conserve les distances, donc $IM'^2=MN^2$ :

      $$\begin{align*} &2-2\cos(a-b) \\ &=2-2(\cos a\cos b+\sin a\sin b) \end{align*}$$

      On retranche ~2~, puis on divise par ~-2~ : **$\cos(a-b)=\cos a\cos b+\sin a\sin b$**.

3.
   a. On a ~a+b=a-(-b)~, $\cos(-b)=\cos b$ et $\sin(-b)=-\sin b$. Donc :

      $$\cos(a+b)=\cos a\cos b-\sin a\sin b$$

   b. On applique la formule de la question 2) c) aux réels $\dfrac{\pi}{2}-a$ et ~b~ :

      $$\begin{align*} &\sin(a+b) \\ &=\cos\left(\left(\dfrac{\pi}{2}-a\right)-b\right) \\ &=\cos\left(\dfrac{\pi}{2}-a\right)\cos b+\sin\left(\dfrac{\pi}{2}-a\right)\sin b \\ &=\sin a\cos b+\cos a\sin b \end{align*}$$

   c. On remplace ~b~ par ~-b~ : **$\sin(a-b)=\sin a\cos b-\cos a\sin b$**.

   d. $\dfrac{\pi}{3}+\dfrac{\pi}{4}=\dfrac{4\pi}{12}+\dfrac{3\pi}{12}=\dfrac{7\pi}{12}$. Donc :

      $$\begin{align*} \cos\dfrac{7\pi}{12} &= \dfrac{1}{2}\times\dfrac{\sqrt{2}}{2}-\dfrac{\sqrt{3}}{2}\times\dfrac{\sqrt{2}}{2} \\ &= \dfrac{\sqrt{2}-\sqrt{6}}{4} \\ \sin\dfrac{7\pi}{12} &= \dfrac{\sqrt{3}}{2}\times\dfrac{\sqrt{2}}{2}+\dfrac{1}{2}\times\dfrac{\sqrt{2}}{2} \\ &= \dfrac{\sqrt{6}+\sqrt{2}}{4} \end{align*}$$

      Le cosinus est négatif : c'est normal, car $\dfrac{7\pi}{12}$ est compris entre $\dfrac{\pi}{2}$ et $\pi$.

4.
   a. Avec ~b=a~, la formule de $\sin(a+b)$ donne $\sin(2a)=2\sin a\cos a$, et celle de $\cos(a+b)$ donne $\cos(2a)=\cos^2a-\sin^2a$. On remplace $\sin^2a$ par $1-\cos^2a$, ou $\cos^2a$ par $1-\sin^2a$ :

      $$\begin{align*} \cos(2a) &= \cos^2a-(1-\cos^2a) \\ &= 2\cos^2a-1 \\ \cos(2a) &= (1-\sin^2a)-\sin^2a \\ &= 1-2\sin^2a \end{align*}$$

   b. On développe le membre de droite :

      $$\begin{align*} &\sqrt{2}\cos\left(x-\dfrac{\pi}{4}\right) \\ &=\sqrt{2}\left(\cos x\times\dfrac{\sqrt{2}}{2}+\sin x\times\dfrac{\sqrt{2}}{2}\right) \\ &=\cos x+\sin x \end{align*}$$

      Un cosinus est au plus égal à ~1~, donc $\cos x+\sin x\leqslant\sqrt{2}$. Il y a égalité pour $x=\dfrac{\pi}{4}$, car $\cos0=1$. **Le maximum est $\sqrt{2}$, atteint en $\dfrac{\pi}{4}$.**

5.
   a. Comme $2\sin\alpha\cos\alpha=\sin(2\alpha)$ :

      $$d(\alpha)=\dfrac{v^2\sin(2\alpha)}{g}$$

      Le nombre $\dfrac{v^2}{g}$ est positif et ne dépend pas de $\alpha$. La distance est donc la plus grande quand $\sin(2\alpha)=1$. Or $0<2\alpha<\pi$, donc $2\alpha=\dfrac{\pi}{2}$ et **$\alpha=\dfrac{\pi}{4}$**, c'est-à-dire $45^\circ$.

   b. On a $2\left(\dfrac{\pi}{2}-\alpha\right)=\pi-2\alpha$, et $\sin(\pi-2\alpha)=\sin(2\alpha)$. Donc $d\left(\dfrac{\pi}{2}-\alpha\right)=d(\alpha)$ : un tir tendu et un tir en cloche peuvent retomber au même endroit.

   c. Pour ~v=20~, $\dfrac{v^2}{g}=\dfrac{400}{9.81}$.

      - Pour $45^\circ$, $\sin90^\circ=1$ : la distance est environ ~40.8~ m.
      - Pour $30^\circ$, $\sin60^\circ=\dfrac{\sqrt{3}}{2}$ : la distance est environ ~35.3~ m.
      - Pour $60^\circ$, c'est la même distance, ~35.3~ m, car $60^\circ=90^\circ-30^\circ$.

6.
   a. On note $k=\cos a$. Alors $\cos(2a)=2k^2-1$ et $\sin(2a)\sin a=2\sin^2a\cos a=2(1-k^2)k$. On applique la formule de $\cos(a+b)$ aux réels ~2a~ et ~a~ :

      $$\begin{align*} \cos(3a) &= \cos(2a)\cos a-\sin(2a)\sin a \\ &= (2k^2-1)k-2(1-k^2)k \\ &= 2k^3-k-2k+2k^3 \\ &= 4k^3-3k \\ &= 4\cos^3a-3\cos a \end{align*}$$

   b. Pour $a=\dfrac{\pi}{9}$, on a $3a=\dfrac{\pi}{3}$ et $\cos(3a)=\dfrac{1}{2}$. Donc $4c^3-3c=\dfrac{1}{2}$. En multipliant par ~2~, on obtient ~8c^3-6c=1~, soit ~8c^3-6c-1=0~ : **~c~ est une solution de l'équation**. On contrôle à la calculatrice : $c\approx0.9397$.
