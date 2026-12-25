Le triangle isocèle ~ACD~ fait apparaître la moitié de l'angle de départ, dans un triangle rectangle ~DBC~ dont on sait calculer tous les côtés.

1. Dans le triangle ~ABC~ rectangle en ~B~, $\sin\dfrac{\pi}{6}=\dfrac{BC}{AC}=\dfrac{1}{2}$, donc ~AC=2~, puis $AB=2\cos\dfrac{\pi}{6}=\sqrt{3}$.

   Les points ~D~, ~A~, ~B~ sont alignés dans cet ordre, donc $\widehat{CAD}=\pi-\dfrac{\pi}{6}=\dfrac{5\pi}{6}$. Le triangle ~ACD~ est isocèle en ~A~, donc $\widehat{ADC}=\dfrac{1}{2}\left(\pi-\dfrac{5\pi}{6}\right)=\dfrac{\pi}{12}$.

   Dans le triangle ~DBC~ rectangle en ~B~, $DB=2+\sqrt{3}$ et ~BC=1~. D'après le théorème de Pythagore :

   $$\begin{align*} DC^2 &= (2+\sqrt{3})^2+1 \\ &= 8+4\sqrt{3} \end{align*}$$

   Or $(\sqrt{6}+\sqrt{2})^2=6+2\sqrt{12}+2=8+4\sqrt{3}$. Les deux nombres sont positifs, donc $DC=\sqrt{6}+\sqrt{2}$.

   On multiplie le numérateur et le dénominateur par $\sqrt{6}-\sqrt{2}$, avec $(\sqrt{6}+\sqrt{2})(\sqrt{6}-\sqrt{2})=4$ :

   $$\begin{align*} \cos\dfrac{\pi}{12} &= \dfrac{DB}{DC}=\dfrac{2+\sqrt{3}}{\sqrt{6}+\sqrt{2}} \\ &= \dfrac{(2+\sqrt{3})(\sqrt{6}-\sqrt{2})}{4} \\ &= \dfrac{2\sqrt{6}-2\sqrt{2}+3\sqrt{2}-\sqrt{6}}{4} \\ &= \dfrac{\sqrt{6}+\sqrt{2}}{4} \end{align*}$$

   De même :

   $$\sin\dfrac{\pi}{12}=\dfrac{BC}{DC}=\dfrac{1}{\sqrt{6}+\sqrt{2}}=\dfrac{\sqrt{6}-\sqrt{2}}{4}$$

2. On compare chaque angle à $\dfrac{\pi}{12}$, puis on lit les symétries sur le cercle trigonométrique.

   $\dfrac{5\pi}{12}=\dfrac{\pi}{2}-\dfrac{\pi}{12}$, donc :

   $$\cos\dfrac{5\pi}{12}=\sin\dfrac{\pi}{12}=\dfrac{\sqrt{6}-\sqrt{2}}{4}$$

   $\dfrac{11\pi}{12}=\pi-\dfrac{\pi}{12}$, donc :

   $$\cos\dfrac{11\pi}{12}=-\cos\dfrac{\pi}{12}=-\dfrac{\sqrt{6}+\sqrt{2}}{4}$$

   $\dfrac{13\pi}{12}=\pi+\dfrac{\pi}{12}$, donc :

   $$\sin\dfrac{13\pi}{12}=-\sin\dfrac{\pi}{12}=\dfrac{\sqrt{2}-\sqrt{6}}{4}$$

3. Maintenant $\widehat{CAD}=\pi-x$, donc $\widehat{ADC}=\dfrac{x}{2}$. Comme ~AC=1~, on a $AB=\cos x$, $BC=\sin x$ et $DB=1+\cos x$. D'après le théorème de Pythagore :

   $$\begin{align*} DC^2 &= (1+\cos x)^2+\sin^2 x \\ &= 1+2\cos x+\cos^2 x+\sin^2 x \\ &= 2+2\cos x \end{align*}$$

   Dans le triangle ~DBC~, $\cos\dfrac{x}{2}=\dfrac{DB}{DC}$. Comme $1+\cos x>0$ :

   $$\cos^2\dfrac{x}{2}=\dfrac{(1+\cos x)^2}{2(1+\cos x)}=\dfrac{1+\cos x}{2}$$

   Avec $x=\dfrac{\pi}{4}$, on obtient $\cos^2\dfrac{\pi}{8}=\dfrac{2+\sqrt{2}}{4}$, puis $\sin^2\dfrac{\pi}{8}=1-\dfrac{2+\sqrt{2}}{4}=\dfrac{2-\sqrt{2}}{4}$. Le cosinus et le sinus sont positifs, donc :

   $$\cos\dfrac{\pi}{8}=\dfrac{\sqrt{2+\sqrt{2}}}{2}$$

   $$\sin\dfrac{\pi}{8}=\dfrac{\sqrt{2-\sqrt{2}}}{2}$$

4. On note ~O~ le centre du cercle, ~M~ et ~N~ deux sommets consécutifs : $\widehat{MON}=\dfrac{2\pi}{12}=\dfrac{\pi}{6}$. La hauteur issue de ~O~ partage le triangle isocèle ~OMN~ en deux triangles rectangles d'hypoténuse ~1~, d'angle $\dfrac{\pi}{12}$ en ~O~. **Le côté mesure donc $2\sin\dfrac{\pi}{12}=\dfrac{\sqrt{6}-\sqrt{2}}{2}$.**

   La hauteur issue de ~M~ mesure $OM\sin\dfrac{\pi}{6}=\dfrac{1}{2}$ et ~ON=1~, donc l'aire du triangle ~OMN~ est $\dfrac{1}{4}$. L'aire du polygone est $12\times\dfrac{1}{4}$, soit **exactement ~3~**. Il est contenu dans le disque de rayon ~1~, d'aire $\pi$, et ne le remplit pas : **$\pi>3$**.
