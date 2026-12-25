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

1. Observer. Calculer $\dfrac{\sin x}{x}$ à ~10^{-6}~ près pour ~x=0.5~, ~x=0.1~ et ~x=0.01~. De quel nombre ce quotient semble-t-il se rapprocher quand ~x~ se rapproche de ~0~ ?
2. Comparer des aires.
   a. Justifier que l'aire du triangle $OIM$ est $\dfrac{\sin x}{2}$.
   b. Le disque entier correspond à un angle de $2\pi$, et l'aire d'un secteur est proportionnelle à son angle. En déduire que l'aire du secteur $OIM$ est $\dfrac{x}{2}$.
   c. À l'aide du théorème de Thalès, démontrer que $IT=\dfrac{\sin x}{\cos x}$. En déduire l'aire du triangle $OIT$.
   d. Ranger ces trois aires, puis démontrer que :

      $$\cos x<\dfrac{\sin x}{x}<1$$

3. Mesurer l'erreur.
   a. Calculer $IM^2$ et vérifier que $IM^2=2-2\cos x$. Le segment $[IM]$ est plus court que l'arc de cercle qui joint $I$ à $M$ : en déduire que $\cos x\geqslant1-\dfrac{x^2}{2}$.
   b. Démontrer que $1-\dfrac{x^2}{2}<\dfrac{\sin x}{x}<1$, puis que $0<x-\sin x<\dfrac{x^3}{2}$. Que peut-on en conclure pour ~x=0.1~ ?
   c. On admet qu'un nombre compris entre deux nombres qui se rapprochent d'une même valeur se rapproche aussi de cette valeur. De quel nombre $\dfrac{\sin x}{x}$ se rapproche-t-il quand ~x~, positif, se rapproche de ~0~ ? Comparer les quotients obtenus pour ~x~ et pour ~-x~, et conclure pour ~x~ négatif.
4. La dérivée en ~0~.
   a. Démontrer que la fonction sinus est dérivable en ~0~ et que son nombre dérivé en ~0~ est ~1~. Donner l'équation de la tangente à sa courbe au point d'abscisse ~0~.
   b. Déduire de la question 3) a) que, pour tout ~h~ de $\left]0\,;\dfrac{\pi}{2}\right[$ :

      $$-\dfrac{h}{2}\leqslant\dfrac{\cos h-1}{h}\leqslant0$$

      Que devient ce quotient quand on remplace ~h~ par ~-h~ ? De quel nombre se rapproche-t-il quand ~h~ se rapproche de ~0~ ?
5. La dérivée partout. **Un outil nouveau**, admis ici : pour tous réels ~a~ et ~h~,

   $$\sin(a+h)=\sin a\cos h+\cos a\sin h$$

   a. Contrôler cette formule pour $a=\dfrac{\pi}{6}$ et $h=\dfrac{\pi}{3}$.
   b. Soit ~a~ un réel et $h\neq0$. Démontrer que :

      $$\begin{align*} &\dfrac{\sin(a+h)-\sin a}{h} \\ &=\sin a\times\dfrac{\cos h-1}{h}+\cos a\times\dfrac{\sin h}{h} \end{align*}$$

   c. En déduire que la fonction sinus est dérivable sur $\mathbb{R}$ et que sa dérivée est la fonction cosinus. Déterminer une équation de la tangente à la courbe de la fonction sinus au point d'abscisse $\dfrac{\pi}{3}$.
6. Applications.
   a. Convertir ~1~ degré en radians. À l'aide de la question 3) b), donner sans la touche sinus une valeur approchée de $\sin1^\circ$ à ~10^{-5}~ près.
   b. Un objet de longueur $\ell$, vu de face à une grande distance $D$, se confond presque avec un arc de cercle de rayon $D$ : on le voit donc sous un angle d'environ $\dfrac{\ell}{D}$ radians. Calculer cet angle en radians, puis en degrés, pour un objet de ~1~ m vu à ~60~ m, puis pour la Lune (diamètre ~3474~ km, distance ~384400~ km).
   c. On note $s(x)$ le sinus de l'angle de ~x~ **degrés**. Justifier que $s(x)=\sin\left(\dfrac{\pi x}{180}\right)$. De quel nombre $\dfrac{s(x)}{x}$ se rapproche-t-il quand ~x~ se rapproche de ~0~ ? Pourquoi préfère-t-on les radians pour dériver ?
