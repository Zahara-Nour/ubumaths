Avant les calculatrices, les ingénieurs multipliaient en faisant glisser deux règles l'une contre l'autre. Pour ~x>0~, on pose $\log(x)=\dfrac{\ln(x)}{\ln(10)}$ : c'est le **logarithme décimal** de ~x~. Pour tout réel ~y~, on pose $10^y=\mathrm{e}^{y\ln(10)}$.

Sur une règle de ~25~ cm, chaque nombre ~x~ de $[1\,;10]$ est gravé à la distance $p(x)=25\log(x)$ du trait ~1~, en centimètres. Une **règle à calcul** est formée de deux règles ainsi graduées : l'une est fixe, l'autre, mobile, glisse contre elle. Sur la figure, le ~1~ de la règle mobile est en face du ~2~ de la règle fixe.

```figure
fenetre: -0.7 ; 13.71 ; -1.9 ; 2.1
taille: grande
description: Deux règles accolées, graduées chacune de 1 à 10 par des traits de plus en plus serrés. Le 1 de la règle mobile, en haut, est en face du 2 de la règle fixe, en bas.
---
segment(point(-0.55, 0, visible=faux), point(10.55, 0, visible=faux), couleur="bleu")
segment(point(-0.55, -1.1, visible=faux), point(10.55, -1.1, visible=faux), couleur="bleu")
segment(point(-0.55, 0, visible=faux), point(-0.55, -1.1, visible=faux), couleur="bleu")
segment(point(10.55, 0, visible=faux), point(10.55, -1.1, visible=faux), couleur="bleu")
segment(point(0, 0, visible=faux), point(0, -0.45, visible=faux), couleur="bleu")
texte(0, -0.75, "1", couleur="bleu")
segment(point(3.01, 0, visible=faux), point(3.01, -0.45, visible=faux), couleur="bleu")
texte(3.01, -0.75, "2", couleur="bleu")
segment(point(4.771, 0, visible=faux), point(4.771, -0.45, visible=faux), couleur="bleu")
texte(4.771, -0.75, "3", couleur="bleu")
segment(point(6.021, 0, visible=faux), point(6.021, -0.45, visible=faux), couleur="bleu")
texte(6.021, -0.75, "4", couleur="bleu")
segment(point(6.99, 0, visible=faux), point(6.99, -0.45, visible=faux), couleur="bleu")
texte(6.99, -0.75, "5", couleur="bleu")
segment(point(7.782, 0, visible=faux), point(7.782, -0.45, visible=faux), couleur="bleu")
texte(7.782, -0.75, "6", couleur="bleu")
segment(point(8.451, 0, visible=faux), point(8.451, -0.45, visible=faux), couleur="bleu")
texte(8.451, -0.75, "7", couleur="bleu")
segment(point(9.031, 0, visible=faux), point(9.031, -0.45, visible=faux), couleur="bleu")
texte(9.031, -0.75, "8", couleur="bleu")
segment(point(9.542, 0, visible=faux), point(9.542, -0.45, visible=faux), couleur="bleu")
texte(9.542, -0.75, "9", couleur="bleu")
segment(point(10, 0, visible=faux), point(10, -0.45, visible=faux), couleur="bleu")
texte(10.18, -0.75, "10", couleur="bleu")
segment(point(2.46, 0.08, visible=faux), point(13.56, 0.08, visible=faux), couleur="rouge")
segment(point(2.46, 1.18, visible=faux), point(13.56, 1.18, visible=faux), couleur="rouge")
segment(point(2.46, 0.08, visible=faux), point(2.46, 1.18, visible=faux), couleur="rouge")
segment(point(13.56, 0.08, visible=faux), point(13.56, 1.18, visible=faux), couleur="rouge")
segment(point(3.01, 0.08, visible=faux), point(3.01, 0.53, visible=faux), couleur="rouge")
texte(3.01, 0.83, "1", couleur="rouge")
segment(point(6.021, 0.08, visible=faux), point(6.021, 0.53, visible=faux), couleur="rouge")
texte(6.021, 0.83, "2", couleur="rouge")
segment(point(7.782, 0.08, visible=faux), point(7.782, 0.53, visible=faux), couleur="rouge")
texte(7.782, 0.83, "3", couleur="rouge")
segment(point(9.031, 0.08, visible=faux), point(9.031, 0.53, visible=faux), couleur="rouge")
texte(9.031, 0.83, "4", couleur="rouge")
segment(point(10, 0.08, visible=faux), point(10, 0.53, visible=faux), couleur="rouge")
texte(10, 0.83, "5", couleur="rouge")
segment(point(10.792, 0.08, visible=faux), point(10.792, 0.53, visible=faux), couleur="rouge")
texte(10.792, 0.83, "6", couleur="rouge")
segment(point(11.461, 0.08, visible=faux), point(11.461, 0.53, visible=faux), couleur="rouge")
texte(11.461, 0.83, "7", couleur="rouge")
segment(point(12.041, 0.08, visible=faux), point(12.041, 0.53, visible=faux), couleur="rouge")
texte(12.041, 0.83, "8", couleur="rouge")
segment(point(12.553, 0.08, visible=faux), point(12.553, 0.53, visible=faux), couleur="rouge")
texte(12.553, 0.83, "9", couleur="rouge")
segment(point(13.01, 0.08, visible=faux), point(13.01, 0.53, visible=faux), couleur="rouge")
texte(13.19, 0.83, "10", couleur="rouge")
texte(5, -1.6, "règle fixe", couleur="bleu")
texte(8.01, 1.7, "règle mobile", couleur="rouge")
```

1. Montrer que $\log(ab)=\log(a)+\log(b)$ pour ~a>0~ et ~b>0~. Expliquer comment ces deux règles permettent de multiplier deux nombres ~a~ et ~b~ de $[1\,;10]$ quand $ab\leqslant10$.
2. Pour calculer $4\times5$, on place le ~10~ de la règle mobile en face du ~4~ de la règle fixe. Pourquoi ne pas y placer le ~1~ ? Quel nombre lit-on en face du ~5~ de la règle mobile ? Comment en déduire le produit ?
3. On veut graver, sous la règle fixe, une seconde échelle qui permette de lire les carrés : en face de chaque nombre ~x~ de $[1\,;10]$, on doit lire ~x^2~. À quelle distance du trait ~1~ faut-il graver un nombre ~y~ de cette échelle ? Comment lire alors $\sqrt{50}$ ?
4. En lisant un nombre ~x~, on se trompe de ~0.1~ mm vers la droite. Montrer que l'erreur relative est la même partout sur la règle, et la donner en pourcentage. Quelle est l'erreur près de ~2~ ? près de ~9~ ?
