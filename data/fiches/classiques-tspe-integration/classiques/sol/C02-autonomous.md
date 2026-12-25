On exprime l'aire de chaque section avec le théorème de Pythagore, puis on intègre.

1. À la hauteur ~z~, la section est un disque. Le triangle formé par ~O~, le centre de ce disque et un point de son bord est rectangle, d'hypoténuse ~R~. D'après le théorème de Pythagore, le carré du rayon du disque est $R^2-z^2$ : **l'aire de la section est $\pi(R^2-z^2)$**.

   Cette fonction de ~z~ est continue. Le volume de la boule est :

   $$\displaystyle\int_{-R}^{R}\pi(R^2-z^2)\,\mathrm{d}z=\pi\left[R^2z-\dfrac{z^3}{3}\right]_{-R}^{R}$$

   Ce crochet vaut $\dfrac{2R^3}{3}+\dfrac{2R^3}{3}=\dfrac{4R^3}{3}$.

   **On retrouve $\dfrac{4}{3}\pi R^3$.**

2.
   a. Le bol est la moitié inférieure d'une boule de rayon ~15~. Son fond est à la hauteur ~-15~, et la surface de l'eau à la hauteur $h-15$. D'après la question 1), le volume d'eau est :

      $$\displaystyle\int_{-15}^{h-15}\pi(225-z^2)\,\mathrm{d}z=\pi\left[225z-\dfrac{z^3}{3}\right]_{-15}^{h-15}$$

      Ce crochet vaut $225h-\dfrac{(h-15)^3+15^3}{3}$.

      Or $(h-15)^3=h^3-45h^2+675h-15^3$. Il reste $\pi\left(15h^2-\dfrac{h^3}{3}\right)$. **Le volume d'eau est bien $\dfrac{\pi h^2(45-h)}{3}$.**
   b. Pour ~h=15~, on obtient la contenance : $\dfrac{\pi\times225\times30}{3}=2\,250\pi$. La moitié est $1\,125\pi$. On cherche donc ~h~ tel que :

      $$45h^2-h^3=3\,375$$

      On pose $g(h)=45h^2-h^3$ sur $[0\,;15]$. La fonction ~g~ est dérivable, et $g'(h)=3h(30-h)$ est strictement positif sur $]0\,;15]$ : ~g~ est strictement croissante. Elle est continue, $g(0)=0$ et $g(15)=6\,750$. Comme $3\,375$ est compris entre ces deux valeurs, le corollaire du théorème des valeurs intermédiaires donne **une solution et une seule dans $[0\,;15]$**.

      La calculatrice donne $g(9.785)<3\,375<g(9.795)$. **La hauteur est environ ~9.79~ cm** : bien plus que la moitié de ~15~ cm, car le bol est plus étroit en bas.

3. Le bord du trou est sur la surface de la boule, à la hauteur $\dfrac{H}{2}$. D'après la question 1), le carré du rayon du trou est $R^2-\dfrac{H^2}{4}$. Pour ~z~ entre $-\dfrac{H}{2}$ et $\dfrac{H}{2}$, la section de l'anneau est un disque troué, d'aire :

   $$\pi(R^2-z^2)-\pi\left(R^2-\dfrac{H^2}{4}\right)=\pi\left(\dfrac{H^2}{4}-z^2\right)$$

   Le volume de l'anneau est donc :

   $$\displaystyle\int_{-H/2}^{H/2}\pi\left(\dfrac{H^2}{4}-z^2\right)\mathrm{d}z=\pi\left[\dfrac{H^2}{4}z-\dfrac{z^3}{3}\right]_{-H/2}^{H/2}$$

   Ce crochet vaut $\dfrac{H^3}{4}-\dfrac{H^3}{12}=\dfrac{H^3}{6}$.

   **Le volume de l'anneau est $\dfrac{\pi H^3}{6}$.** Le rayon ~R~ a disparu : seule la hauteur compte. **À hauteur égale, l'anneau tiré de l'orange et celui tiré de la Terre ont le même volume**, celui d'une boule de diamètre ~H~. L'anneau de la Terre est immense, mais extrêmement mince.
