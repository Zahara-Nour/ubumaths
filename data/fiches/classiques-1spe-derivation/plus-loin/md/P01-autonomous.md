Un maître-nageur $M$ est sur le sable, à ~10~ m du rivage. Une personne $N$ est en difficulté dans l'eau, à ~36~ m du rivage et ~39~ m plus loin le long de ce rivage, supposé rectiligne. Le maître-nageur court à ~4.8~ m/s sur le sable et nage, avec des palmes, à ~2~ m/s. Par quel point $E$ du rivage doit-il entrer dans l'eau pour arriver le plus vite possible ?

On note $H$ et $K$ les points du rivage les plus proches de $M$ et de $N$, et ~x~ la distance $HE$, en mètres, avec ~0<=x<=39~. La droite en tirets est la perpendiculaire au rivage passant par $E$.

```figure
fenetre: -8 ; 45 ; -41 ; 16
taille: grande
description: Vue de dessus. En haut le sable, en bas l'eau, séparés par le rivage (HK). Le trajet va de M, sur le sable, à E, sur le rivage, puis à N, dans l'eau. En E, la perpendiculaire au rivage est en tirets ; elle fait l'angle i avec [EM] et l'angle r avec [EN].
---
W1 = point(-7, 0, visible=faux)
W2 = point(44, 0, visible=faux)
W3 = point(44, -40, visible=faux)
W4 = point(-7, -40, visible=faux)
polygone(W1, W2, W3, W4, couleur="cyan", remplissage="cyan")
H = point(0, 0, visible=faux)
M = point(0, 10, visible=faux)
K = point(39, 0, visible=faux)
N = point(39, -36, visible=faux)
E = point(15, 0, visible=faux)
P = point(15, 13, visible=faux)
Q = point(15, -17, visible=faux)
segment(W1, W2, couleur="noir")
segment(M, H, couleur="noir", trait="tirets")
segment(K, N, couleur="noir", trait="tirets")
segment(P, Q, couleur="noir", trait="tirets")
segment(M, E, couleur="orange")
segment(E, N, couleur="orange")
angle(M, E, P)
angle(Q, E, N)
texte(-2, 11.5, "M", couleur="noir")
texte(-2, -2.5, "H", couleur="noir")
texte(12.6, -2.5, "E", couleur="noir")
texte(41.3, 2.5, "K", couleur="noir")
texte(41.3, -37, "N", couleur="noir")
texte(-4, 5, "10 m", couleur="noir")
texte(35, -15, "36 m", couleur="noir")
texte(6, 2, "x", couleur="noir")
texte(27, 2.5, "39 − x", couleur="noir")
texte(11.8, 7, "i", couleur="noir")
texte(17.8, -9.5, "r", couleur="noir")
texte(27, 12, "Sable", couleur="orange")
texte(3, -30, "Eau", couleur="bleu")
```

**Un outil nouveau.** Pour dériver une racine carrée comme $\sqrt{x^2+100}$, on utilise la propriété suivante, que l'on démontre à la question 1). Si ~u~ est une fonction dérivable et **strictement positive** sur un intervalle, alors la fonction $\sqrt{u}$, qui à ~x~ associe $\sqrt{u(x)}$, est dérivable sur cet intervalle et :

$$\left(\sqrt{u}\right)'=\dfrac{u'}{2\sqrt{u}}$$

On calcule ~u(x)~, puis on prend la racine carrée du résultat : on dit que $\sqrt{u}$ est une **fonction composée**. En Terminale, on apprend à dériver toutes les fonctions composées.

**Exemple.** Soit $f(x)=\sqrt{x^2+1}$, pour tout réel ~x~. Ici ~u(x)=x^2+1~, qui est strictement positif, et ~u'(x)=2x~. Donc :

$$f'(x)=\dfrac{2x}{2\sqrt{x^2+1}}=\dfrac{x}{\sqrt{x^2+1}}$$

1. Démontrer la propriété. On écrira le taux de variation de $\sqrt{u}$ entre ~x~ et ~x+h~, on multipliera son numérateur et son dénominateur par $\sqrt{u(x+h)}+\sqrt{u(x)}$, et on admettra que $\sqrt{u(x+h)}$ se rapproche de $\sqrt{u(x)}$ quand ~h~ se rapproche de ~0~.
2. Exprimer la durée ~t(x)~ du trajet, en secondes, en fonction de ~x~. Calculer cette durée, au centième près, quand le trajet est en ligne droite, puis quand la distance à la nage est la plus courte possible.
3. Calculer $t'(x)$, puis $t'(24)$. Démontrer que $t'$ est strictement croissante sur $[0\,;39]$ ; on pourra vérifier que $\dfrac{x}{\sqrt{x^2+100}}=\dfrac{1}{\sqrt{1+\dfrac{100}{x^2}}}$ pour ~x>0~. En déduire le meilleur point d'entrée et la durée minimale.
4. On note ~i~ l'angle entre $[EM]$ et la perpendiculaire au rivage, ~r~ l'angle entre $[EN]$ et cette perpendiculaire, $v_1$ la vitesse sur le sable et $v_2$ la vitesse dans l'eau. Démontrer que $t'(x)=0$ équivaut à $\dfrac{\sin i}{\sin r}=\dfrac{v_1}{v_2}$. La lumière suit, elle aussi, le trajet le plus rapide (**principe de Fermat**, admis) : elle vérifie donc cette égalité, appelée **loi de Snell-Descartes**. Quand elle passe de l'air dans l'eau, $\dfrac{v_1}{v_2}\approx1.33$. Calculer ~r~, au degré près, pour $i=30^\circ$.
