Le sinus et le cosinus se lisent sur le cercle trigonométrique. Leur quotient, la **tangente**, s'y lit aussi. Il sert à mesurer des pentes, et à suivre la lumière d'un phare. Les angles sont en radians, sauf mention contraire.

**Définition.** Pour tout réel ~x~ tel que $\cos(x)\neq0$, on pose :

$$\tan(x)=\dfrac{\sin(x)}{\cos(x)}$$

Au collège, la tangente d'un angle aigu est le quotient du côté opposé par le côté adjacent. C'est le même nombre : dans un triangle rectangle d'hypoténuse ~1~, le côté opposé à l'angle ~x~ mesure $\sin(x)$ et le côté adjacent mesure $\cos(x)$.

**Sur le cercle.** Soit ~x~ un réel de $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$ et $M$ son image sur le cercle trigonométrique de centre $O$. La droite tracée est la tangente au cercle au point $I(1\,;0)$. La demi-droite $[OM)$ la coupe en $T$. On admet que l'ordonnée de $T$ est $\tan(x)$.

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

1. **Étudier la fonction.**
   a. Déterminer l'ensemble de définition de la fonction tangente. Démontrer qu'elle est impaire et périodique, de période $\pi$.
   b. Étudier ses variations et ses limites sur $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$. On vérifiera que sa dérivée peut s'écrire $1+\tan^2(x)$. Est-elle croissante sur son ensemble de définition ?
   c. Étudier sa convexité sur le même intervalle. En déduire que $\tan(x)\geqslant x$ pour tout ~x~ de $\left[0\,;\dfrac{\pi}{2}\right[$.
2. **Retrouver un angle.** Soit ~m~ un réel.
   a. Démontrer que l'équation $\tan(x)=m$ a une unique solution $\alpha$ dans $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$, puis donner toutes ses solutions dans $\mathbb{R}$. La touche $\tan^{-1}$ de la calculatrice donne $\alpha$.
   b. Une route a une pente de ~10~ % : elle monte de ~10~ m quand on avance de ~100~ m à l'horizontale. Quel angle fait-elle avec l'horizontale, en radians puis en degrés ?
3. **Le phare.** Un phare est à ~100~ m d'un long mur rectiligne. Son faisceau tourne régulièrement et fait un tour en ~12~ s. À l'instant ~t=0~, il éclaire le point du mur le plus proche du phare. On étudie la tache de lumière sur le mur pour $0\leqslant t<3$, où ~t~ est en secondes.

   Démontrer que la vitesse de la tache est exactement quatre fois plus grande à l'instant ~2~ qu'à l'instant ~0~. Que se passe-t-il quand ~t~ tend vers ~3~ ?
