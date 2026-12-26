À chaque hauteur, la section est un disque ou un disque troué : son aire est un polynôme en ~z~, facile à intégrer.

1.
   a. Un point du bord de la section est à la distance ~R~ de ~O~. Le triangle formé par ~O~, le centre de la section et ce point est rectangle. D'après le théorème de Pythagore, le carré du rayon de la section est $R^2-z^2$. **Le rayon est $\sqrt{R^2-z^2}$, et l'aire est $S(z)=\pi(R^2-z^2)$.**
   b. La fonction ~S~ est continue. Le volume est :

      $$\displaystyle\int_{-R}^{R}\pi(R^2-z^2)\,\mathrm{d}z=\pi\left[R^2z-\dfrac{z^3}{3}\right]_{-R}^{R}$$

      Ce crochet vaut $\dfrac{2R^3}{3}+\dfrac{2R^3}{3}=\dfrac{4R^3}{3}$.

      **Le volume de la boule est $\dfrac{4}{3}\pi R^3$.**

2.
   a. Le cône a pour hauteur ~R~ et pour rayon de base ~R~. D'après le théorème de Thalès, à la distance ~z~ du sommet, le rayon ~r~ de la section vérifie $\dfrac{r}{R}=\dfrac{z}{R}$. **Donc ~r=z~.**

      La section du cylindre est un disque d'aire $\pi R^2$. Une fois le cône retiré, il reste $\pi R^2-\pi z^2=\pi(R^2-z^2)$. **C'est l'aire $S(z)$ de la section de la demi-boule.**
   b. Les deux volumes sont la même intégrale, celle de ~S~ de ~0~ à ~R~ : ils sont égaux. La demi-boule est la moitié de la boule, donc **le volume du solide restant est $\dfrac{2}{3}\pi R^3$**.

      Le cylindre a pour volume $\pi R^2\times R=\pi R^3$. Le cône a donc pour volume $\pi R^3-\dfrac{2}{3}\pi R^3$. **Le volume du cône est $\dfrac{1}{3}\pi R^3$** : c'est bien $\dfrac{1}{3}\times\text{base}\times\text{hauteur}$.
   c. Ce cylindre a pour volume $\pi R^2\times2R=2\pi R^3$. Or $\dfrac{4}{3}\pi R^3=\dfrac{2}{3}\times2\pi R^3$. **La boule occupe les deux tiers du cylindre.**

3.
   a. On intègre ~S~ de $R-h$ à ~R~ :

      $$\begin{align*} V(h) &= \pi\left[R^2z-\dfrac{z^3}{3}\right]_{R-h}^{R} \\ &= \pi\left(R^2h-\dfrac{R^3-(R-h)^3}{3}\right) \end{align*}$$

      On développe : $(R-h)^3=R^3-3R^2h+3Rh^2-h^3$. Donc :

      $$\begin{align*} V(h) &= \pi\left(R^2h-R^2h+Rh^2-\dfrac{h^3}{3}\right) \\ &= \pi\left(Rh^2-\dfrac{h^3}{3}\right) \end{align*}$$

      **On obtient $V(h)=\dfrac{\pi h^2(3R-h)}{3}$.**
   b. Pour ~h=R~, $V(R)=\dfrac{\pi R^2\times2R}{3}=\dfrac{2}{3}\pi R^3$ : **c'est la demi-boule**. Pour $h=2R$, $V(2R)=\dfrac{\pi\times4R^2\times R}{3}=\dfrac{4}{3}\pi R^3$ : **c'est la boule entière**.

4.
   a. La contenance est $\dfrac{2}{3}\pi\times15^3=2\,250\pi$. **Le bol contient $2\,250\pi$ cm³, soit environ ~7.07~ L**, car ~1~ L vaut $1\,000$ cm³.
   b. Avec ~R=15~, l'eau a pour volume $\dfrac{\pi h^2(45-h)}{3}$. La moitié de la contenance est $1\,125\pi$. On multiplie l'égalité par $\dfrac{3}{\pi}$ :

      $$h^2(45-h)=3\,375$$

      **C'est bien $45h^2-h^3=3\,375$.**

      On pose $g(h)=45h^2-h^3$ sur $[0\,;15]$. La fonction ~g~ est dérivable, et $g'(h)=90h-3h^2=3h(30-h)$ est strictement positif sur $]0\,;15]$ : ~g~ est strictement croissante sur $[0\,;15]$. Elle est continue, $g(0)=0$ et $g(15)=6\,750$. Le nombre $3\,375$ est compris entre ~0~ et $6\,750$. D'après le corollaire du théorème des valeurs intermédiaires, **l'équation a une seule solution dans $[0\,;15]$**.

      La calculatrice donne $g(9.785)<3\,375<g(9.795)$. **La hauteur de l'eau est environ ~9.79~ cm.**
   c. On calcule $\dfrac{V(7.5)}{2\,250\pi}$ :

      $$\dfrac{7.5^2\times(45-7.5)}{3\times2\,250}=\dfrac{2\,109.375}{6\,750}=\dfrac{5}{16}$$

      **On n'a versé que $\dfrac{5}{16}$ de la contenance, soit moins d'un tiers.** Le bol est plus étroit en bas : à mi-hauteur, il est loin d'être à moitié plein.

5.
   a. Le bord du trou, à la hauteur $\dfrac{H}{2}$, est sur la surface de la boule. D'après la question 1) a), son rayon est celui de la section à cette hauteur : **$\sqrt{R^2-\dfrac{H^2}{4}}$**.

      Pour ~z~ entre $-\dfrac{H}{2}$ et $\dfrac{H}{2}$, la section de l'anneau est le disque de la boule, privé du disque du trou. Son aire est :

      $$\pi(R^2-z^2)-\pi\left(R^2-\dfrac{H^2}{4}\right)=\pi\left(\dfrac{H^2}{4}-z^2\right)$$

      **Le rayon ~R~ a disparu.**
   b. Le volume de l'anneau est :

      $$\displaystyle\int_{-H/2}^{H/2}\pi\left(\dfrac{H^2}{4}-z^2\right)\mathrm{d}z=\pi\left[\dfrac{H^2}{4}z-\dfrac{z^3}{3}\right]_{-H/2}^{H/2}$$

      Ce crochet vaut $\dfrac{H^3}{4}-\dfrac{H^3}{12}=\dfrac{H^3}{6}$.

      **Le volume de l'anneau est $\dfrac{\pi H^3}{6}$ : il ne dépend pas de ~R~.** C'est le volume d'une boule de diamètre ~H~.

      Pour ~H=6~, c'est $36\pi$ cm³, soit environ ~113~ cm³. **L'anneau tiré de l'orange et celui tiré de la Terre ont le même volume.** Celui de la Terre est immense, mais extrêmement mince.
