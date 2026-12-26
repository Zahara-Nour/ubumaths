On fabrique une gouttière avec une longue bande de tôle, large de ~30~ cm. On la plie en trois bandes de ~10~ cm : un fond horizontal et deux côtés relevés. Chaque côté fait le même angle ~\theta~, en radians, avec l'horizontale, et $0\leqslant\theta\leqslant\dfrac{\pi}{2}$. Quel pliage laisse passer le plus d'eau ? La figure montre la section de la gouttière.

```figure
fenetre: -3.1 ; 3.1 ; -0.6 ; 1.7
taille: moyenne
description: Section de la gouttière : un fond horizontal de 10 cm et deux côtés relevés de 10 cm. Chaque côté fait l'angle θ avec l'horizontale, tracée en tirets. Le trait en pointillés, en haut, est l'ouverture.
---
S0 = point(-2.532, 1.286, visible=faux)
S1 = point(-1, 0, visible=faux)
S2 = point(1, 0, visible=faux)
S3 = point(2.532, 1.286, visible=faux)
polygone(S0, S1, S2, S3, couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.15)
segment(S0, S3, couleur="bleu", trait="pointilles", epaisseur=2)
segment(S0, S1, couleur="noir", epaisseur=3)
segment(S1, S2, couleur="noir", epaisseur=3)
segment(S2, S3, couleur="noir", epaisseur=3)
H1 = point(2.7, 0, visible=faux)
H2 = point(-2.7, 0, visible=faux)
segment(S2, H1, couleur="gris", trait="tirets")
segment(S1, H2, couleur="gris", trait="tirets")
angle(H1, S2, S3, couleur="rouge")
angle(S0, S1, H2, couleur="rouge")
texte(1.752, 0.274, "θ", couleur="rouge")
texte(-1.752, 0.274, "θ", couleur="rouge")
texte(0, -0.25, "10 cm")
texte(1.223, 0.84, "10 cm")
texte(-1.223, 0.84, "10 cm")
```

1. L'aire de la section.
   a. Exprimer, en fonction de ~\theta~, la hauteur de la section et la largeur de l'ouverture, en cm.
   b. On note $A(\theta)$ l'aire de la section, en cm². Montrer que $A(\theta)=100\sin\theta\,(1+\cos\theta)$.
   c. Calculer $A(0)$, $A\left(\dfrac{\pi}{4}\right)$ et $A\left(\dfrac{\pi}{2}\right)$. Des côtés verticaux sont-ils le meilleur choix ?
2. Le meilleur angle.
   a. Montrer que $A'(\theta)=100(2\cos^2\theta+\cos\theta-1)$.
   b. Vérifier que $A'(\theta)=100(2\cos\theta-1)(\cos\theta+1)$.
   c. Dresser le tableau de variations de ~A~ sur $\left[0\,;\dfrac{\pi}{2}\right]$. Donner le meilleur angle, puis l'aire maximale : valeur exacte et arrondi au dixième.
   d. Calculer la largeur de l'ouverture pour cet angle. De quel polygone régulier la section est-elle la moitié ?
3. La gouttière est pliée avec ce meilleur angle. Elle est pleine, et l'eau y coule à ~0.5~ m/s. Calculer le volume d'eau qui passe en une seconde, en litres, au dixième près.
4. Faut-il vraiment trois bandes égales ? On plie maintenant deux côtés de largeur ~x~, en cm, avec ~0<x<15~. L'angle ~\theta~ est dans $\left]0\,;\dfrac{\pi}{2}\right]$.
   a. Quelle est la largeur du fond ? Montrer que l'aire de la section, en cm², est :

      $$B(x)=30x\sin\theta-x^2\sin\theta\,(2-\cos\theta)$$

   b. On fixe ~\theta~. Montrer que $B(x)$ est maximale pour $x=\dfrac{15}{2-\cos\theta}$, et que ce maximum est $225\,g(\theta)$, avec $g(\theta)=\dfrac{\sin\theta}{2-\cos\theta}$.
   c. Montrer que $g'(\theta)=\dfrac{2\cos\theta-1}{(2-\cos\theta)^2}$. En déduire l'angle pour lequel $g(\theta)$ est maximal.
   d. Quel est le meilleur de tous ces pliages ?
5. On arrondit maintenant la même tôle en demi-cercle, sans la plier. Calculer le rayon, puis l'aire de la section, au dixième près. Comparer avec le meilleur pliage.
