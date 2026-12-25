On connaît les valeurs exactes du cosinus et du sinus de $\dfrac{\pi}{6}$, c'est-à-dire $30^\circ$. Une figure suffit pour trouver celles de l'angle moitié. Le triangle ~ABC~ est rectangle en ~B~, avec $\widehat{BAC}=\dfrac{\pi}{6}$ et ~BC=1~. Le point ~D~ est sur la droite ~(AB)~, de l'autre côté de ~A~ par rapport à ~B~, et ~AD=AC~.

```figure
fenetre: -2.35 ; 2.1 ; -0.45 ; 1.4
taille: grande
description: Un triangle ABC rectangle en B. Le point D est sur la droite (AB), de l'autre côté de A par rapport à B, et AD = AC. Le segment [DC] complète le triangle ACD.
---
A = point(0, 0, etiquette="bas")
B = point(1.732, 0, etiquette="bas")
C = point(1.732, 1, etiquette="haut")
D = point(-2, 0, etiquette="bas")
polygone(A, B, C, couleur="bleu", remplissage="bleu", opacite_fond=0.2, epaisseur=2)
polygone(D, A, C, couleur="orange", remplissage="orange", opacite_fond=0.2, epaisseur=2)
angle(A, B, C, marque="carre", couleur="bleu", arcRadiusPx=12)
marque_segment(A, C, traits=2)
marque_segment(A, D, traits=2)
```

1. À l'aide des longueurs de cette figure, démontrer que $\cos\dfrac{\pi}{12}=\dfrac{\sqrt{6}+\sqrt{2}}{4}$ et déterminer $\sin\dfrac{\pi}{12}$. On pourra développer $(\sqrt{6}+\sqrt{2})^2$.
2. En déduire les valeurs exactes de $\cos\dfrac{5\pi}{12}$, $\cos\dfrac{11\pi}{12}$ et $\sin\dfrac{13\pi}{12}$.
3. Soit ~x~ un réel de $\left]0\,;\dfrac{\pi}{2}\right[$. En remplaçant l'angle $\dfrac{\pi}{6}$ par ~x~, avec ~AC=AD=1~, exprimer $\cos^2\dfrac{x}{2}$ en fonction de $\cos x$. En déduire les valeurs exactes de $\cos\dfrac{\pi}{8}$ et de $\sin\dfrac{\pi}{8}$.
4. Un polygone régulier à douze côtés est inscrit dans un cercle de rayon ~1~. Calculer les valeurs exactes de son côté et de son aire. Qu'en déduit-on pour le nombre $\pi$ ?
