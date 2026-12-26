Le sinus et le cosinus se lisent sur le cercle trigonométrique. Leur quotient, la **tangente**, s'y lit aussi. Il sert à mesurer des pentes, et à suivre la lumière d'un phare. Les angles sont en radians, sauf mention contraire.

**Définition.** Pour tout réel ~x~ tel que $\cos(x)\neq0$, on pose :

$$\tan(x)=\dfrac{\sin(x)}{\cos(x)}$$

Au collège, la tangente d'un angle aigu est le quotient du côté opposé par le côté adjacent. C'est le même nombre : dans un triangle rectangle d'hypoténuse ~1~, le côté opposé à l'angle ~x~ mesure $\sin(x)$ et le côté adjacent mesure $\cos(x)$.

**Sur le cercle.** Soit ~x~ un réel de $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$ et $M$ son image sur le cercle trigonométrique de centre $O$. La droite tracée est la tangente au cercle au point $I(1\,;0)$. La demi-droite $[OM)$ la coupe en $T$.

```figure
fenetre: -1.25 ; 1.55 ; -1.2 ; 1.55
taille: moyenne
description: Le cercle trigonométrique de centre O. Le point M est sur le cercle, dans le premier quart. La droite verticale passant par I est la tangente au cercle en I. La demi-droite [OM) la coupe en T.
---
O = point(0, 0, etiquette="bas-gauche")
I = point(1, 0, etiquette="bas-droite")
M = point(0.6428, 0.7660, etiquette="haut")
T = point(1, 1.1918, etiquette="droite")
segment(point(-1.2, 0, visible=faux), point(1.5, 0, visible=faux), couleur="gris")
segment(point(0, -1.15, visible=faux), point(0, 1.5, visible=faux), couleur="gris")
cercle(O, 1, couleur="noir")
segment(point(1, -1.15, visible=faux), point(1, 1.5, visible=faux), couleur="orange", epaisseur=2)
segment(O, point(1.2000, 1.4301, visible=faux), couleur="bleu")
arc(O, rayon=0.25, debut=0, fin=50, couleur="bleu")
texte(0.35, 0.16, "x", couleur="bleu")
```

1. **Premières propriétés.**
   a. Pour quels réels ~x~ le nombre $\tan(x)$ n'est-il pas défini ? Calculer les valeurs exactes de $\tan(0)$, $\tan\left(\dfrac{\pi}{6}\right)$, $\tan\left(\dfrac{\pi}{4}\right)$ et $\tan\left(\dfrac{\pi}{3}\right)$.
   b. Démontrer que la fonction tangente est impaire.
   c. Exprimer $\cos(x+\pi)$ et $\sin(x+\pi)$ en fonction de $\cos(x)$ et de $\sin(x)$. En déduire que la fonction tangente est périodique, de période $\pi$.
   d. Sur la figure, il existe un réel ~k>0~ tel que $\overrightarrow{OT}=k\overrightarrow{OM}$. À l'aide des coordonnées, démontrer que l'ordonnée de $T$ est $\tan(x)$.
2. **Variations.** On étudie la fonction tangente sur l'intervalle $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$.
   a. Démontrer que sa dérivée peut s'écrire de deux façons :

      $$\tan'(x)=\dfrac{1}{\cos^2(x)}=1+\tan^2(x)$$

   b. En déduire son sens de variation sur cet intervalle.
   c. Déterminer ses limites en $\dfrac{\pi}{2}$ et en $-\dfrac{\pi}{2}$. Interpréter graphiquement.
   d. Calculer $\tan\left(\dfrac{3\pi}{4}\right)$ et comparer avec $\tan\left(\dfrac{\pi}{4}\right)$. Un élève affirme : « La dérivée est positive partout, donc la fonction tangente est croissante sur son ensemble de définition. » Où est l'erreur ?
3. **Convexité.** On reste sur $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$.
   a. En dérivant $1+\tan^2(x)$, démontrer que :

      $$\tan''(x)=2\tan(x)\left(1+\tan^2(x)\right)$$

   b. Étudier la convexité de la fonction tangente. Montrer que sa courbe a un point d'inflexion et donner l'équation de la tangente à la courbe en ce point.
   c. En déduire que $\tan(x)\geqslant x$ pour tout ~x~ de $\left[0\,;\dfrac{\pi}{2}\right[$.
4. **Retrouver un angle.** Soit ~m~ un réel.
   a. Démontrer que l'équation $\tan(x)=m$ a une unique solution dans $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$. La touche $\tan^{-1}$ de la calculatrice donne cette solution.
   b. On note $\alpha$ cette solution. Déterminer toutes les solutions de l'équation dans $\mathbb{R}$.
   c. Dans un repère orthonormé, quand on avance de ~1~ sur une droite de pente ~m~, on monte de ~m~. L'angle que fait la droite avec l'axe des abscisses est donc le nombre $\alpha$ de la question b). Déterminer cet angle pour une pente $\dfrac{1}{\sqrt{3}}$.
   d. Une route a une pente de ~10~ % : elle monte de ~10~ m quand on avance de ~100~ m à l'horizontale. Quel angle fait-elle avec l'horizontale, en radians puis en degrés ?
5. **Le phare.** Un phare est à ~100~ m d'un long mur rectiligne. Son faisceau tourne régulièrement et fait un tour en ~12~ s. À l'instant ~t=0~, il éclaire le point du mur le plus proche du phare, noté $P$. On note ~d(t)~ la distance, en mètres, entre $P$ et la tache de lumière à l'instant ~t~, en secondes, pour $0\leqslant t<3$.
   a. De quel angle le faisceau a-t-il tourné à l'instant ~t~ ? En déduire que $d(t)=100\tan\left(\dfrac{\pi t}{6}\right)$.
   b. La vitesse de la tache, en m/s, est $d'(t)$. Calculer $d'(t)$, puis la vitesse à l'instant ~0~ et à l'instant ~2~. Par combien a-t-elle été multipliée ?
   c. Déterminer la limite de ~d(t)~ quand ~t~ tend vers ~3~. Interpréter.
6. **L'équation** $\tan(x)=x$. On pose $v(x)=\tan(x)-x$ sur $\left]\dfrac{\pi}{2}\,;\dfrac{3\pi}{2}\right[$.
   a. Démontrer que $v'(x)=\tan^2(x)$. En déduire que ~v~ est strictement croissante.
   b. Déterminer les limites de ~v~ en $\dfrac{\pi}{2}$ et en $\dfrac{3\pi}{2}$. On pourra utiliser la période de la fonction tangente.
   c. Démontrer que l'équation $\tan(x)=x$ a une unique solution dans cet intervalle. En donner une valeur approchée à ~0.001~ près.
