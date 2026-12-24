$ABCDEFGH$ est un cube et ses arêtes ont pour longueur $1$ dans le repère choisi : ce repère est donc orthonormé.

**Partie A**

1. Le point $F$ a pour coordonnées $(1\,;\,0\,;\,1)$.

   $I$ est le centre du carré $ADHE$, donc le milieu de $[AH]$, avec $A(0\,;\,0\,;\,0)$ et $H(0\,;\,1\,;\,1)$. Donc $I\left(0\,;\,\dfrac{1}{2}\,;\,\dfrac{1}{2}\right)$.

   On a $C(1\,;\,1\,;\,0)$ et $\overrightarrow{CJ}\,=\dfrac{2}{3}\overrightarrow{CG}$, avec $\overrightarrow{CG}\,(0\,;\,0\,;\,1)$. Donc $J\left(1\,;\,1\,;\,\dfrac{2}{3}\right)$.
2. La droite $(d)$ est parallèle à $(FJ)$, donc $\overrightarrow{FJ}\,\left(0\,;\,1\,;\,-\dfrac{1}{3}\right)$ est un vecteur directeur de $(d)$. De plus, elle passe par $I$. Une représentation paramétrique de $(d)$ est :

   $$\begin{cases}x=0\\
   y=\tfrac{1}{2}+t\\
   z=\tfrac{1}{2}-\tfrac{1}{3}t\end{cases},\ t\in\mathbb{R}.$$
3.
   1. Le point $K$ est l'intersection de $(d)$ et de $(AE)$. On vérifie que le point de coordonnées $\left(0\,;\,0\,;\,\dfrac{2}{3}\right)$ appartient aux deux droites.

      **Droite $(AE)$.** C'est l'ensemble des points tels que $x=0$ et $y=0$ : le point lui appartient.

      **Droite $(d)$.** Avec $t=-\dfrac{1}{2}$, on obtient $x=0$, $y=0$ et :

      $$z=\tfrac{1}{2}+\tfrac{1}{3}\times\tfrac{1}{2}=\tfrac{1}{2}+\tfrac{1}{6}=\tfrac{2}{3}$$

      Le point lui appartient aussi.

      Les droites $(d)$ et $(AE)$ ne sont pas confondues, donc elles n'ont pas d'autre point commun : ce point est $K$.
   2. La droite $(DH)$ est l'ensemble des points tels que $x=0$ et $y=1$. Sur $(d)$, $y=1$ donne $\dfrac{1}{2}+t=1$, donc $t=\dfrac{1}{2}$. Alors :

      $$z=\tfrac{1}{2}-\tfrac{1}{3}\times\tfrac{1}{2}=\tfrac{1}{2}-\tfrac{1}{6}=\tfrac{1}{3}$$

      Donc $L\left(0\,;\,1\,;\,\dfrac{1}{3}\right)$.
4.
   1. Le vecteur $\overrightarrow{KL}$ a pour coordonnées $\left(0\,;\,1\,;\,\dfrac{1}{3}-\dfrac{2}{3}\right)$, c'est-à-dire $\left(0\,;\,1\,;\,-\dfrac{1}{3}\right)$. Ce sont les coordonnées de $\overrightarrow{FJ}$.

      Comme $\overrightarrow{FJ}\,=\,\overrightarrow{KL}$, le quadrilatère $FJLK$ est un parallélogramme.
   2. On compare deux côtés consécutifs, $FJ$ et $FK$. Le vecteur $\overrightarrow{FK}$ a pour coordonnées $\left(-1\,;\,0\,;\,-\dfrac{1}{3}\right)$. On calcule :

      $$FJ=\sqrt{0^2+1^2+\left(-\tfrac{1}{3}\right)^2}=\sqrt{\tfrac{10}{9}}$$

      De même :

      $$FK=\sqrt{(-1)^2+0^2+\left(-\tfrac{1}{3}\right)^2}=\sqrt{\tfrac{10}{9}}$$

      Le parallélogramme $FJLK$ a deux côtés consécutifs de même longueur : c'est un losange.
   3. Un losange est un carré lorsque deux côtés consécutifs sont perpendiculaires. Or :

      $$\begin{array}{l}\overrightarrow{FJ}\,\cdot\,\overrightarrow{FK}\\
      =0\times(-1)+1\times0+\left(-\tfrac{1}{3}\right)\times\left(-\tfrac{1}{3}\right)\\
      =\tfrac{1}{9}\end{array}$$

      Ce produit scalaire n'est pas nul, donc les droites $(FJ)$ et $(FK)$ ne sont pas perpendiculaires. **Le quadrilatère $FJLK$ n'est pas un carré.**

**Partie B**

1. On a $C(1\,;\,1\,;\,0)$ et $\overrightarrow{CJ}\,=a\,\overrightarrow{CG}$, avec $\overrightarrow{CG}\,(0\,;\,0\,;\,1)$. Donc $J(1\,;\,1\,;\,a)$.
2. Le vecteur $\overrightarrow{FJ}$ a pour coordonnées $(0\,;\,1\,;\,a-1)$.

   Le vecteur $\overrightarrow{KL}$ a pour première coordonnée $0$, pour deuxième coordonnée $1$ et pour troisième coordonnée :

   $$\dfrac{a}{2}-\left(1-\dfrac{a}{2}\right)=a-1$$

   Donc $\overrightarrow{FJ}\,=\,\overrightarrow{KL}$ : pour tout $a\in[0\,;\,1]$, le quadrilatère $FJLK$ est un parallélogramme.
3. Le parallélogramme $FJLK$ est un losange si et seulement si $FJ=FK$, c'est-à-dire $FJ^2=FK^2$, car des longueurs sont positives.

   Le vecteur $\overrightarrow{FK}$ a pour coordonnées $\left(-1\,;\,0\,;\,-\dfrac{a}{2}\right)$. Donc :

   $$FJ^2=1+(a-1)^2\quad\text{et}\quad FK^2=1+\dfrac{a^2}{4}$$

   On résout l'équation $FJ^2=FK^2$ :

   $$1+(a-1)^2=1+\dfrac{a^2}{4}$$

   Elle équivaut à :

   $$(a-1)^2=\left(\dfrac{a}{2}\right)^2$$

   Deux nombres ont le même carré lorsqu'ils sont égaux ou opposés, ce qui donne deux cas :
   - $a-1=\dfrac{a}{2}$, c'est-à-dire $\dfrac{a}{2}=1$, donc $a=2.$
   - $a-1=-\dfrac{a}{2}$, c'est-à-dire $\dfrac{3a}{2}=1$, donc $a=\dfrac{2}{3}$.

   Seule la valeur $\dfrac{2}{3}$ appartient à $[0\,;\,1]$. Le quadrilatère $FJLK$ est un losange **pour une seule valeur de $a$ :** $a=\dfrac{2}{3}$.
4. Un carré est un losange. D'après la question précédente, si $FJLK$ est un carré, alors $a=\dfrac{2}{3}$. Or, pour cette valeur, on a montré dans la partie A que $FJLK$ n'est pas un carré.

   **Il n'existe donc aucune valeur de $a$ telle que $FJLK$ soit un carré.**
