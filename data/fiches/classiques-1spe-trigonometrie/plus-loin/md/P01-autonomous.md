La calculatrice, réglée en radians, affiche $\sin0.1\approx0.0998$ : c'est presque ~0.1~. Pourquoi $\sin x$ est-il si proche de ~x~ quand ~x~ est petit ? La réponse conduit à la dérivée de la fonction sinus, étudiée en Terminale. Les angles sont en radians, sauf mention contraire.

Soit ~x~ un nombre de $\left]0\,;\dfrac{\pi}{2}\right[$. On note $M$ l'image de ~x~ sur le cercle trigonométrique de centre $O$, $I(1\,;0)$, $H(\cos x\,;0)$ et $T$ le point de la demi-droite $[OM)$ d'abscisse ~1~.

```figure
fenetre: -0.25 ; 1.3 ; -0.18 ; 1.12
taille: moyenne
description: Un quart du cercle trigonométrique de centre O. Le point M est sur le cercle, H est sur [OI] à la verticale de M. Le point T est sur la demi-droite [OM), à la verticale de I. Le triangle OIM, le secteur OIM et le triangle OIT sont emboîtés.
---
O = point(0, 0, etiquette="bas-gauche")
I = point(1, 0, etiquette="bas-droite")
M = point(0.7648, 0.6442, etiquette="aucune")
T = point(1, 0.8423, etiquette="droite")
H = point(0.7648, 0, etiquette="bas")
J = point(0, 1, visible=faux)
X = point(1.25, 0, visible=faux)
Y = point(0, 1.1, visible=faux)
polygone(O, I, T, couleur="vert", remplissage="vert", opacite_fond=0.15)
c = arc(I, O, M, couleur="bleu", epaisseur=2)
zone(O, I, c, M, remplissage="bleu", opacite_fond=0.25)
polygone(O, I, M, couleur="orange", remplissage="orange", opacite_fond=0.35)
arc(M, O, J, couleur="noir")
segment(O, X, couleur="noir")
segment(O, Y, couleur="noir")
segment(M, H, couleur="noir", trait="tirets")
arc(O, rayon=0.17, debut=0, fin=40.107, couleur="noir")
texte(0.23, 0.08, "x")
texte(0.77, 0.75, "M")
```

**Trois outils.** L'aire d'un secteur de disque est proportionnelle à son angle. *Exemple.* Dans un disque de rayon ~1~, d'aire $\pi$, un secteur d'angle $\dfrac{\pi}{2}$ est un quart du disque : son aire est $\dfrac{\pi}{4}$.

On admet qu'un nombre compris entre deux nombres qui se rapprochent d'une même valeur se rapproche aussi de cette valeur. *Exemple.* Si $1-h\leqslant q\leqslant1+h$ et si ~h~ se rapproche de ~0~, alors ~q~ se rapproche de ~1~.

On admet enfin que, pour tous réels ~a~ et ~h~ :

$$\sin(a+h)=\sin a\cos h+\cos a\sin h$$

*Exemple.* Pour $a=\dfrac{\pi}{6}$ et $h=\dfrac{\pi}{3}$, on a $a+h=\dfrac{\pi}{2}$. Le membre de gauche vaut ~1~, et celui de droite aussi : $\dfrac{1}{2}\times\dfrac{1}{2}+\dfrac{\sqrt{3}}{2}\times\dfrac{\sqrt{3}}{2}=1$.

1. En comparant les aires du triangle $OIM$, du secteur $OIM$ et du triangle $OIT$, démontrer que $\sin x<x<\dfrac{\sin x}{\cos x}$. En déduire que $\cos x<\dfrac{\sin x}{x}<1$.
2. Exprimer $IM^2$ en fonction de $\cos x$. En comparant le segment $[IM]$ et l'arc de cercle qui joint $I$ à $M$, démontrer que $\cos x\geqslant1-\dfrac{x^2}{2}$, puis que $0<x-\sin x<\dfrac{x^3}{2}$. À combien près peut-on remplacer $\sin0.1$ par ~0.1~ ?
3. Rappel : une fonction ~f~ est dérivable en ~a~ si son taux de variation $\dfrac{f(a+h)-f(a)}{h}$ se rapproche d'un nombre quand ~h~, positif ou négatif, se rapproche de ~0~.
   a. Démontrer que la fonction sinus est dérivable en ~0~, et donner l'équation de la tangente à sa courbe au point d'abscisse ~0~.
   b. Démontrer que $\dfrac{\cos h-1}{h}$ se rapproche de ~0~ quand ~h~ se rapproche de ~0~. En déduire que la dérivée de la fonction sinus est la fonction cosinus, puis une équation de la tangente à la courbe au point d'abscisse $\dfrac{\pi}{3}$.
4. Deux applications.
   a. Un objet de longueur $\ell$, vu de face à une grande distance $D$, se confond presque avec un arc de cercle de rayon $D$. Sous quel angle, en degrés, voit-on la Lune (diamètre ~3474~ km, distance ~384400~ km) ?
   b. On note $s(x)$ le sinus de l'angle de ~x~ **degrés**. De quel nombre $\dfrac{s(x)}{x}$ se rapproche-t-il quand ~x~ se rapproche de ~0~ ? Pourquoi préfère-t-on les radians pour dériver ?
