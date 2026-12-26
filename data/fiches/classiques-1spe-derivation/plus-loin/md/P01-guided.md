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

**Un outil nouveau.** Le temps de parcours contient des racines carrées comme $\sqrt{x^2+100}$. Pour les dériver, on utilise la propriété suivante, que l'on démontre à la question 1).

Si ~u~ est une fonction dérivable et **strictement positive** sur un intervalle, alors la fonction $\sqrt{u}$, qui à ~x~ associe $\sqrt{u(x)}$, est dérivable sur cet intervalle et :

$$\left(\sqrt{u}\right)'=\dfrac{u'}{2\sqrt{u}}$$

On calcule ~u(x)~, puis on prend la racine carrée du résultat : on dit que $\sqrt{u}$ est une **fonction composée**. En Terminale, on apprend à dériver toutes les fonctions composées ; cette propriété en est un cas particulier.

1. L'outil.
   a. Soit ~x~ et ~x+h~ deux nombres de l'intervalle, avec $h\neq0$. En multipliant le numérateur et le dénominateur par $\sqrt{u(x+h)}+\sqrt{u(x)}$, démontrer que :

      $$\begin{align*} &\dfrac{\sqrt{u(x+h)}-\sqrt{u(x)}}{h} \\ &=\dfrac{u(x+h)-u(x)}{h}\times\dfrac{1}{\sqrt{u(x+h)}+\sqrt{u(x)}} \end{align*}$$

   b. On admet que, quand ~h~ se rapproche de ~0~, $\sqrt{u(x+h)}$ se rapproche de $\sqrt{u(x)}$. De quels nombres se rapprochent les deux facteurs du produit précédent ? En déduire la propriété.
   c. Pour s'entraîner : soit ~f~ la fonction définie sur $\mathbb{R}$ par $f(x)=\sqrt{x^2+1}$. Quelle est ici la fonction ~u~ ? Vérifier qu'elle est strictement positive, puis calculer ~f'(x)~.
2. Le temps de parcours.
   a. Exprimer les distances $ME$ et $EN$ en fonction de ~x~.
   b. Justifier que la durée du trajet, en secondes, est :

      $$t(x)=\dfrac{\sqrt{x^2+100}}{4.8}+\dfrac{\sqrt{(39-x)^2+1296}}{2}$$

   c. Calculer la durée, au centième près, si le maître-nageur nage le moins possible (~x=39~).
   d. Quand $E$ est sur le segment $[MN]$, les triangles $MHE$ et $NKE$ sont semblables. En déduire que $x=\dfrac{390}{46}$, puis calculer la durée du trajet en ligne droite, au centième près.
3. Le trajet le plus rapide.
   a. Développer ~(39-x)^2+1296~, puis dériver cette expression et factoriser le résultat par ~-2~. Démontrer alors que, pour tout ~x~ de $[0\,;39]$ :

      $$t'(x)=\dfrac{x}{4.8\sqrt{x^2+100}}-\dfrac{39-x}{2\sqrt{(39-x)^2+1296}}$$

   b. Vérifier que, pour ~x>0~, $\dfrac{x}{\sqrt{x^2+100}}=\dfrac{1}{\sqrt{1+\dfrac{100}{x^2}}}$. Quand ~x~ augmente, comment varie $\dfrac{100}{x^2}$ ? En déduire que ce quotient augmente avec ~x~ sur $[0\,;39]$.
   c. Expliquer de même pourquoi $\dfrac{39-x}{\sqrt{(39-x)^2+1296}}$ diminue quand ~x~ augmente. En déduire que la fonction $t'$ est strictement croissante sur $[0\,;39]$.
   d. Calculer $t'(24)$. En déduire le signe de $t'(x)$, le tableau de variations de ~t~, le meilleur point d'entrée et la durée minimale.
4. Une loi de la physique. On note ~i~ l'angle entre $[EM]$ et la perpendiculaire au rivage, et ~r~ l'angle entre $[EN]$ et cette perpendiculaire.
   a. Dans les triangles rectangles $MHE$ et $NKE$, exprimer $\sin i$ et $\sin r$ en fonction de ~x~.
   b. On note $v_1=4.8$ et $v_2=2$ les deux vitesses. Démontrer que $t'(x)=0$ équivaut à $\dfrac{\sin i}{\sin r}=\dfrac{v_1}{v_2}$. Vérifier cette égalité pour ~x=24~.
   c. La lumière se comporte comme le maître-nageur : pour aller d'un point à un autre, elle suit le trajet le plus rapide (**principe de Fermat**, admis). Elle vérifie donc la même égalité, appelée **loi de Snell-Descartes**. Quand elle passe de l'air dans l'eau, $\dfrac{v_1}{v_2}\approx1.33$. Calculer ~r~, au degré près, pour $i=30^\circ$.
