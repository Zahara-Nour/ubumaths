Une propriété qui dépend d'un entier ~n~ ne peut pas se vérifier rang par rang : il y a une infinité de rangs. Le **raisonnement par récurrence** la démontre pour tous les rangs à la fois, en deux étapes.

- **Initialisation** : on vérifie que la propriété est vraie au premier rang.
- **Hérédité** : on suppose qu'elle est vraie à un rang ~n~ (c'est l'**hypothèse de récurrence**) et on démontre qu'elle est alors vraie au rang ~n+1~.

On conclut que la propriété est vraie à tous les rangs à partir du premier. C'est l'image d'une file de dominos : si le premier tombe, et si chaque domino qui tombe fait tomber le suivant, alors tous tombent.

```figure
fenetre: -0.6 ; 6.6 ; -0.2 ; 2
description: File de sept dominos ; les trois premiers penchent, chacun appuyé sur le suivant, les autres sont encore debout.
---
P1 = point(-0.115, 0.222, visible=faux)
P2 = point(0.000, 0.000, visible=faux)
P3 = point(1.509, 0.783, visible=faux)
P4 = point(1.394, 1.005, visible=faux)
polygone(P1, P2, P3, P4, couleur="orange", remplissage="orange")
P5 = point(0.835, 0.187, visible=faux)
P6 = point(1.000, 0.000, visible=faux)
P7 = point(2.274, 1.125, visible=faux)
P8 = point(2.109, 1.312, visible=faux)
polygone(P5, P6, P7, P8, couleur="orange", remplissage="orange")
P9 = point(1.776, 0.110, visible=faux)
P10 = point(2.000, 0.000, visible=faux)
P11 = point(2.750, 1.526, visible=faux)
P12 = point(2.526, 1.636, visible=faux)
polygone(P9, P10, P11, P12, couleur="orange", remplissage="orange")
P13 = point(2.750, 0.000, visible=faux)
P14 = point(3.000, 0.000, visible=faux)
P15 = point(3.000, 1.700, visible=faux)
P16 = point(2.750, 1.700, visible=faux)
polygone(P13, P14, P15, P16, couleur="bleu", remplissage="bleu")
P17 = point(3.750, 0.000, visible=faux)
P18 = point(4.000, 0.000, visible=faux)
P19 = point(4.000, 1.700, visible=faux)
P20 = point(3.750, 1.700, visible=faux)
polygone(P17, P18, P19, P20, couleur="bleu", remplissage="bleu")
P21 = point(4.750, 0.000, visible=faux)
P22 = point(5.000, 0.000, visible=faux)
P23 = point(5.000, 1.700, visible=faux)
P24 = point(4.750, 1.700, visible=faux)
polygone(P21, P22, P23, P24, couleur="bleu", remplissage="bleu")
P25 = point(5.750, 0.000, visible=faux)
P26 = point(6.000, 0.000, visible=faux)
P27 = point(6.000, 1.700, visible=faux)
P28 = point(5.750, 1.700, visible=faux)
polygone(P25, P26, P27, P28, couleur="bleu", remplissage="bleu")
S1 = point(-0.5, 0, visible=faux)
S2 = point(6.5, 0, visible=faux)
segment(S1, S2, couleur="noir")
```

1. Pour tout entier ~n>=1~, on note $S_n=1+3+5+\ldots+(2n-1)$ la somme des ~n~ premiers nombres impairs.
   a. Calculer ~S_1~, ~S_2~, ~S_3~ et ~S_4~. Quelle formule peut-on conjecturer pour ~S_n~ ?
   b. Exprimer ~S_{n+1}~ en fonction de ~S_n~ et de ~n~, puis démontrer la conjecture par récurrence.
2. On considère la suite ~(u_n)~ définie par ~u_0=1~ et, pour tout entier naturel ~n~, ~u_{n+1}=2u_n-n+1~.
   a. Calculer ~u_1~, ~u_2~, ~u_3~ et ~u_4~, puis comparer chaque terme à ~2^n~. Quelle formule peut-on conjecturer ?
   b. Démontrer cette formule par récurrence.
3. Soit ~x~ un réel strictement positif. Démontrer par récurrence que, pour tout entier naturel ~n~, ~(1+x)^n>=1+nx~ (**inégalité de Bernoulli**). Pour l'hérédité, on multipliera les deux membres de l'hypothèse de récurrence par ~1+x~.
4. Un piège. Pour tout entier naturel ~n~, on note $Q(n)$ la propriété « ~10^n+1~ est divisible par ~9~ ».
   a. Vérifier que ~10^{n+1}+1=10(10^n+1)-9~. En déduire que si $Q(n)$ est vraie, alors $Q(n+1)$ est vraie.
   b. Démontrer que $Q(n)$ n'est pourtant vraie pour aucun entier naturel ~n~. Quelle étape du raisonnement par récurrence est impossible ici ?
