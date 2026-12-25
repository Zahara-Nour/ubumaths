Dire que ~f(x)~ « se rapproche » d'un nombre quand ~x~ « se rapproche » d'un autre reste vague : rapproché à quel point ? Une définition précise s'est fixée au XIXe siècle. On peut la comprendre comme un défi entre deux joueurs.

**Le défi.** On prend la fonction ~p~ définie par ~p(x)=2x+1~. On affirme que ~p(x)~ a pour limite ~3~ quand ~x~ tend vers ~1~.

- Le premier joueur n'y croit pas. Il choisit une **marge**, un nombre strictement positif, par exemple ~0.1~. Il exige que ~p(x)~ soit à moins de ~0.1~ de ~3~.
- Le second joueur répond **ensuite** par une **distance**, elle aussi strictement positive. Il gagne si, pour tous les ~x~ situés à moins de cette distance de ~1~, l'exigence est respectée.

L'écart entre ~p(x)~ et ~3~ vaut :

$$|p(x)-3|=|2x-2|=2|x-1|$$

C'est le double de la distance de ~x~ à ~1~. Le second joueur répond donc ~0.05~, la moitié de la marge. Si le premier joueur choisit la marge ~0.001~, le second répond ~0.0005~. Quelle que soit la marge, il a une réponse gagnante : la moitié de cette marge. C'est cela, « avoir pour limite ~3~ ».

**Les symboles.** On note $\epsilon$ (« epsilon ») la marge et $\delta$ (« delta ») la distance. L'inégalité $|x-a|<\delta$ se lit « la distance de ~x~ à ~a~ est inférieure à $\delta$ », c'est-à-dire $a-\delta<x<a+\delta$.

**Définition.** Soit ~f~ une fonction dont le domaine contient des nombres différents de ~a~ aussi proches de ~a~ que l'on veut. La fonction ~f~ **a pour limite** $\ell$ **en** ~a~ si, pour tout $\epsilon>0$, il existe $\delta>0$ tel que, pour tout ~x~ du domaine différent de ~a~ :

$$\text{si }|x-a|<\delta\text{, alors }|f(x)-\ell|<\epsilon$$

L'ordre compte : $\delta$ se choisit **après** $\epsilon$, et dépend de $\epsilon$. En revanche, le même $\delta$ doit convenir pour tous les ~x~.

Sur la figure, la bande horizontale contient les points dont l'ordonnée est à moins de $\epsilon$ de $\ell$. La bande verticale contient ceux dont l'abscisse est à moins de $\delta$ de ~a~. Le second joueur a gagné : dans la bande verticale, toute la courbe est dans la bande horizontale.

```figure
fenetre: -1.3 ; 4.6 ; -0.75 ; 4.3
taille: grande
description: Une courbe croissante, une bande horizontale centrée sur ℓ, de ℓ − ε à ℓ + ε, et une bande verticale centrée sur a, de a − δ à a + δ. Dans la bande verticale, la courbe reste dans la bande horizontale.
---
B1 = point(0, 1.2, visible=faux)
B2 = point(4.2, 1.2, visible=faux)
B3 = point(4.2, 2.8, visible=faux)
B4 = point(0, 2.8, visible=faux)
polygone(B1, B2, B3, B4, couleur="orange", remplissage="orange", opacite_fond=0.25)
V1 = point(1.4, 0, visible=faux)
V2 = point(2.6, 0, visible=faux)
V3 = point(2.6, 4, visible=faux)
V4 = point(1.4, 4, visible=faux)
polygone(V1, V2, V3, V4, couleur="cyan", remplissage="cyan", opacite_fond=0.25)
O1 = point(-0.2, 0, visible=faux)
O2 = point(4.5, 0, visible=faux)
O3 = point(0, -0.2, visible=faux)
O4 = point(0, 4.2, visible=faux)
segment(O1, O2, couleur="noir")
segment(O3, O4, couleur="noir")
L1 = point(0, 2, visible=faux)
L2 = point(2, 2, visible=faux)
L3 = point(2, 0, visible=faux)
segment(L1, L2, couleur="noir", trait="tirets")
segment(L2, L3, couleur="noir", trait="tirets")
C1 = point(-1, 6, visible=faux)
C2 = point(0, 1.1010, visible=faux)
C3 = point(3.3, 3.4490, visible=faux)
arc(C2, C1, C3, couleur="bleu")
texte(-0.65, 2, "ℓ", couleur="noir")
texte(-0.65, 2.8, "ℓ + ε", couleur="noir")
texte(-0.65, 1.2, "ℓ − ε", couleur="noir")
texte(2, -0.37, "a", couleur="noir")
texte(1.2, -0.4, "a − δ", couleur="noir")
texte(2.8, -0.4, "a + δ", couleur="noir")
```

**Une rédaction modèle.** Démontrons que ~p~ a pour limite ~3~ en ~1~. Soit $\epsilon>0$. On pose $\delta=\dfrac{\epsilon}{2}$, qui est strictement positif. Si $|x-1|<\delta$, alors $|p(x)-3|=2|x-1|<2\delta=\epsilon$. La définition est vérifiée.

**Rappels.** Pour tous réels ~r~ et ~t~, on a $|rt|=|r|\times|t|$ et $|r+t|\leqslant|r|+|t|$. Cette dernière inégalité s'appelle l'**inégalité triangulaire**.

1. **Une fonction affine.** On pose ~u(x)=3x-1~. On veut démontrer que ~u~ a pour limite ~5~ en ~2~.
   a. Exprimer ~|u(x)-5|~ en fonction de ~|x-2|~.
   b. Le premier joueur choisit $\epsilon=0.01$. Démontrer que la réponse $\delta=0.003$ est gagnante. La réponse $\delta=0.005$ l'est-elle ? On pourra essayer ~x=2.004~.
   c. Soit $\epsilon>0$ quelconque. Trouver un $\delta$ qui convient et rédiger la démonstration.
2. **La fonction carré.** On veut démontrer que ~x^2~ a pour limite ~9~ quand ~x~ tend vers ~3~.
   a. Démontrer que, pour tout réel ~x~ :

      $$|x^2-9|=|x-3|\times|x+3|$$

   b. Le facteur ~|x+3|~ change avec ~x~. Démontrer que, si ~|x-3|<1~, alors ~|x+3|<7~.
   c. Soit $\epsilon>0$. On choisit pour $\delta$ le plus petit des deux nombres ~1~ et $\dfrac{\epsilon}{7}$, de sorte que $\delta\leqslant1$ et $\delta\leqslant\dfrac{\epsilon}{7}$. Démontrer que, si $|x-3|<\delta$, alors $|x^2-9|<\epsilon$. Conclure.
   d. On découpe une plaque carrée dont l'aire doit être ~9~ dm² à moins de ~0.07~ dm² près. Quel côté faut-il viser, et quelle précision sur ce côté garantit le résultat ? La donner en millimètres.
3. **La fonction racine carrée en ~0~.** Ici, le domaine ne contient que des nombres $x\geqslant0$.
   a. Le premier joueur choisit $\epsilon=0.1$. Pour quels ~x~ a-t-on $\sqrt{x}<0.1$ ? En déduire une réponse gagnante.
   b. Démontrer, avec la définition, que $\sqrt{x}$ a pour limite ~0~ quand ~x~ tend vers ~0~.
4. **Une fonction sans limite.** On pose ~s(x)=0~ si ~x<0~, et ~s(x)=1~ si $x\geqslant0$. On suppose que ~s~ a une limite $\ell$ en ~0~ et on cherche une contradiction. Le premier joueur choisit $\epsilon=\dfrac{1}{2}$ ; soit $\delta>0$ la réponse donnée par la définition.
   a. En utilisant les nombres $-\dfrac{\delta}{2}$ et $\dfrac{\delta}{2}$, démontrer que $|\ell|<\dfrac{1}{2}$ et $|1-\ell|<\dfrac{1}{2}$.
   b. En écrivant $1=\ell+(1-\ell)$, trouver une contradiction. Conclure.
5. **Une seule limite possible.** On suppose qu'une fonction ~f~ a deux limites différentes $\ell$ et $\ell'$ en ~a~, avec $\ell<\ell'$. On choisit $\epsilon=\dfrac{\ell'-\ell}{2}$.
   a. La définition donne un nombre $\delta_1$ pour la limite $\ell$ et un nombre $\delta_2$ pour la limite $\ell'$. Expliquer pourquoi il existe un ~x~ du domaine, différent de ~a~, tel que $|f(x)-\ell|<\epsilon$ et $|f(x)-\ell'|<\epsilon$.
   b. Démontrer que $\ell'-\ell<2\epsilon$. Conclure.
6. **La limite d'une somme.** Soit ~f~ et ~g~ deux fonctions de même domaine, de limites respectives $\ell$ et $m$ en ~a~.
   a. Démontrer que, pour tout ~x~ du domaine :

      $$|(f(x)+g(x))-(\ell+m)|\leqslant|f(x)-\ell|+|g(x)-m|$$

   b. Soit $\epsilon>0$. En appliquant la définition à chaque fonction avec la marge $\dfrac{\epsilon}{2}$, démontrer que ~f+g~ a pour limite $\ell+m$ en ~a~.
7. **En $+\infty$.** On ne peut pas être « à moins de $\delta$ » de $+\infty$ : le second joueur répond par un nombre $A$ à dépasser. Une fonction ~f~ a pour limite $\ell$ en $+\infty$ si, pour tout $\epsilon>0$, il existe un nombre $A$ tel que, pour tout ~x~ du domaine :

   $$\text{si }x>A\text{, alors }|f(x)-\ell|<\epsilon$$

   Par exemple, $\dfrac{1}{x}$ a pour limite ~0~ : à la marge $\epsilon=0.01$, on répond $A=100$ ; à une marge $\epsilon$ quelconque, on répond $A=\dfrac{1}{\epsilon}$. On pose maintenant $v(x)=\dfrac{2x+1}{x+3}$ pour ~x>-3~.
   a. Démontrer que, pour tout ~x>-3~ :

      $$v(x)-2=-\dfrac{5}{x+3}$$

   b. En déduire que $|v(x)-2|<\dfrac{5}{x}$ pour tout ~x>0~.
   c. Démontrer, avec la définition, que ~v~ a pour limite ~2~ en $+\infty$. Quelle réponse $A$ obtient-on pour $\epsilon=0.001$ ?
