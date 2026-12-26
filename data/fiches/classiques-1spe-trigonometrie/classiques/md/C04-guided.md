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

1. Les triangles de la figure.
   a. Calculer ~AC~ et ~AB~.
   b. Calculer l'angle $\widehat{CAD}$. En déduire que $\widehat{ADC}=\dfrac{\pi}{12}$, c'est-à-dire $15^\circ$.
2. L'angle $\dfrac{\pi}{12}$.
   a. Calculer ~DB~, puis montrer que $DC^2=8+4\sqrt{3}$.
   b. Développer $(\sqrt{6}+\sqrt{2})^2$. En déduire une écriture plus simple de ~DC~.
   c. Montrer que $\cos\dfrac{\pi}{12}=\dfrac{\sqrt{6}+\sqrt{2}}{4}$ et $\sin\dfrac{\pi}{12}=\dfrac{\sqrt{6}-\sqrt{2}}{4}$.
   d. Calculer la tangente de l'angle de $15^\circ$ : l'écrire sans racine carrée au dénominateur.
3. À l'aide du cercle trigonométrique, déterminer les valeurs exactes de $\cos\dfrac{5\pi}{12}$, $\cos\dfrac{11\pi}{12}$ et $\sin\dfrac{13\pi}{12}$.
4. Le cas général. Soit ~x~ un réel de $\left]0\,;\dfrac{\pi}{2}\right[$. Sur la même figure, on suppose maintenant que $\widehat{BAC}=x$ et ~AC=AD=1~.
   a. Montrer que $\widehat{ADC}=\dfrac{x}{2}$, puis que $DC^2=2+2\cos x$.
   b. En déduire que $\cos^2\dfrac{x}{2}=\dfrac{1+\cos x}{2}$.
   c. Calculer les valeurs exactes de $\cos\dfrac{\pi}{8}$ et de $\sin\dfrac{\pi}{8}$.
5. Un polygone régulier à douze côtés est inscrit dans un cercle de centre ~O~ et de rayon ~1~. On note ~M~ et ~N~ deux sommets consécutifs.
   a. Calculer la valeur exacte du côté ~MN~.
   b. Calculer la hauteur issue de ~M~ dans le triangle ~OMN~, puis l'aire du polygone. En déduire que $\pi>3$.
