On porte une échelle à plat dans un couloir qui tourne à angle droit. Les deux parties du couloir sont larges de ~2.56~ m et de ~1.08~ m. Quelle est la plus longue échelle qui passe le tournant ? On néglige l'épaisseur de l'échelle. La figure montre le couloir vu de dessus. Un segment $[AB]$ s'appuie sur les deux murs extérieurs et touche le coin intérieur ~C~. On note ~\theta~ l'angle, en radians, entre $[AB]$ et le mur extérieur du couloir large de ~2.56~ m, avec $0<\theta<\dfrac{\pi}{2}$.

```figure
fenetre: -0.6 ; 6.3 ; -0.6 ; 4.8
taille: moyenne
description: Le couloir vu de dessus. La partie horizontale est large de 2.56 m, la partie verticale de 1.08 m. Le segment [AB] a son extrémité A sur le mur extérieur de la première partie, B sur celui de la seconde, et touche le coin intérieur C. L'angle θ est en A, entre [AB] et le mur.
---
W0 = point(0, 0, visible=faux)
segment(point(0, 4.7, visible=faux), W0, couleur="noir", epaisseur=3)
segment(W0, point(6, 0, visible=faux), couleur="noir", epaisseur=3)
C = point(1.08, 2.56, etiquette="haut-droite")
segment(point(1.08, 4.7, visible=faux), C, couleur="noir", epaisseur=3)
segment(C, point(6, 2.56, visible=faux), couleur="noir", epaisseur=3)
A = point(4.131, 0, etiquette="bas")
B = point(0, 3.466, etiquette="gauche")
segment(A, B, couleur="orange", epaisseur=3)
angle(B, A, W0, couleur="rouge", arcRadiusPx=26)
texte(3.144, 0.359, "θ", couleur="rouge")
vecteur(point(5.1, 0, visible=faux), point(5.1, 2.56, visible=faux), couleur="bleu")
vecteur(point(5.1, 2.56, visible=faux), point(5.1, 0, visible=faux), couleur="bleu")
texte(5.7, 1.28, "2.56 m", couleur="bleu")
vecteur(point(0, 4.4, visible=faux), point(1.08, 4.4, visible=faux), couleur="bleu")
vecteur(point(1.08, 4.4, visible=faux), point(0, 4.4, visible=faux), couleur="bleu")
texte(1.72, 4.4, "1.08 m", couleur="bleu")
```

1. La longueur du segment $[AB]$, en mètres, est notée $L(\theta)$.
   a. Exprimer ~AC~ et ~CB~ en fonction de ~\theta~. En déduire que $L(\theta)=\dfrac{2.56}{\sin\theta}+\dfrac{1.08}{\cos\theta}$.
   b. Déterminer les limites de $L(\theta)$ quand ~\theta~ tend vers ~0~ et quand ~\theta~ tend vers $\dfrac{\pi}{2}$.
2. Les variations de ~L~ sur $\left]0\,;\dfrac{\pi}{2}\right[$.
   a. Montrer que :

      $$L'(\theta)=\dfrac{N(\theta)}{\sin^2\theta\cos^2\theta}$$

      avec $N(\theta)=1.08\sin^3\theta-2.56\cos^3\theta$.

   b. Justifier que la fonction ~N~ est strictement croissante sur $\left]0\,;\dfrac{\pi}{2}\right[$.
   c. Montrer que le point de coordonnées $\left(\dfrac{3}{5}\,;\dfrac{4}{5}\right)$ est sur le cercle trigonométrique. C'est le point image d'un angle $\theta_0$ de $\left]0\,;\dfrac{\pi}{2}\right[$. Calculer $N(\theta_0)$.
   d. Dresser le tableau de variations de ~L~. Calculer la valeur exacte de son minimum. Donner un arrondi de $\theta_0$ à ~0.001~ radian près, puis à ~0.1~ degré près.
3. L'échelle passe-t-elle ? Pendant le tournant, l'angle ~\theta~ prend toutes les valeurs entre ~0~ et $\dfrac{\pi}{2}$.
   a. Un élève affirme : « ~L~ n'a pas de maximum, donc on peut faire passer une échelle aussi longue qu'on veut. » Expliquer son erreur.
   b. Quelle est la longueur de la plus longue échelle qui passe, tenue à plat ?
4. Le plafond est à ~2.40~ m du sol. On incline l'échelle : une extrémité est au sol, l'autre touche le plafond.
   a. Vue de dessus, une échelle inclinée paraît plus courte. Exprimer sa longueur apparente en fonction de sa vraie longueur $\ell$, en mètres.
   b. Une échelle de ~5.50~ m passe-t-elle ? Quelle est la longueur maximale, au centimètre près par défaut ?
5. Le cas général. Les couloirs sont larges de ~p^3~ et ~q^3~ mètres, où ~p~ et ~q~ sont deux réels strictement positifs : ~p^3~ remplace ~2.56~ et ~q^3~ remplace ~1.08~. On pose $r=\sqrt{p^2+q^2}$.
   a. Montrer que le point de coordonnées $\left(\dfrac{q}{r}\,;\dfrac{p}{r}\right)$ est sur le cercle trigonométrique, et que l'angle dont il est le point image annule la dérivée de ~L~.
   b. En déduire que la plus longue échelle qui passe à plat mesure ~r^3~ mètres. Traiter le cas de deux couloirs de même largeur ~p^3~.
