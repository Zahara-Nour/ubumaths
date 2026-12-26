L'idée : la moyenne partage la somme de toutes les valeurs, donc une seule valeur énorme la déplace beaucoup. La médiane ne dépend que du milieu de la série rangée.

1.
   a. La somme des neuf revenus est $18\,000$ €.

      $$\dfrac{18\,000}{9}=2\,000$$

      La série est rangée et a ~9~ valeurs : la médiane est la cinquième, $2\,000$. **La moyenne et la médiane sont toutes les deux égales à $2\,000$ €.**

   b. La nouvelle somme est $18\,000+10\,000\,000=10\,018\,000$.

      $$\dfrac{10\,018\,000}{10}=1\,001\,800$$

      Il y a ~10~ valeurs : la médiane est la demi-somme de la cinquième et de la sixième.

      $$\dfrac{2\,000+2\,100}{2}=2\,050$$

      **La moyenne est $1\,001\,800$ € et la médiane $2\,050$ €.**

   c. Avant, les revenus supérieurs à $2\,000$ € sont $2\,100$, $2\,300$, $2\,500$ et $3\,000$. **Il y a ~4~ personnes sur ~9~.** Après, seule la dixième personne gagne plus de $1\,001\,800$ € : **~1~ personne sur ~10~**.
   d. **C'est vrai** : la moyenne dépasse un million d'euros. **Mais cette phrase ne décrit personne.** Neuf clients gagnent au plus $3\,000$ €, et le dernier gagne $10\,000\,000$ €.

2.
   a. Un quart de ~9~ est ~2.25~ : il faut au moins ~3~ valeurs, donc $Q_1$ est la troisième. Les trois quarts de ~9~ sont ~6.75~ : $Q_3$ est la septième. **On obtient $Q_1=1\,600$ et $Q_3=2\,300$.** L'écart interquartile est $2\,300-1\,600=700$, soit **~700~ €**.
   b. Un quart de ~10~ est ~2.5~ : $Q_1$ est encore la troisième valeur. Les trois quarts de ~10~ sont ~7.5~ : $Q_3$ est la huitième. **On obtient $Q_1=1\,600$ et $Q_3=2\,500$.** L'écart interquartile est $2\,500-1\,600=900$, soit **~900~ €**.
   c. La calculatrice donne **environ ~521~ € avant et environ $2\,999\,400$ € après**.
   d. **Le couple moyenne et écart type est bouleversé.** La moyenne passe de $2\,000$ € à plus d'un million d'euros, et l'écart type à presque trois millions. Le couple médiane et écart interquartile bouge peu : ~50~ € de plus pour la médiane, ~200~ € de plus pour l'écart interquartile.

3.
   a. La somme est $18\,000+4\,000=22\,000$. On divise par ~10~ : **la nouvelle moyenne est $2\,200$ €**.
   b. La somme des dix revenus est $18\,000+x$.

      $$m(x)=\dfrac{18\,000+x}{10}=0.1x+1\,800$$

      C'est une fonction affine de coefficient directeur ~0.1~, qui est positif. **La fonction ~m~ est croissante.**

   c. La moyenne augmente de ~0.1*10=1~. **Chaque fois que la dixième personne gagne ~10~ € de plus, la moyenne augmente de ~1~ €.**
   d. On résout la première équation :

      $$\begin{align*} 0.1x+1\,800 &= 3\,000 \\ 0.1x &= 1\,200 \\ x &= 12\,000 \end{align*}$$

      **La moyenne est $3\,000$ € si la dixième personne gagne $12\,000$ €.** Pour $2\,000$ €, on obtient $0.1x=200$, donc $x=2\,000$. **Si le revenu ajouté est égal à la moyenne de départ, la moyenne ne change pas.**

   e. **Oui.** Soit ~K~ un nombre. La moyenne dépasse ~K~ dès que :

      $$\begin{align*} 0.1x+1\,800 &> K \\ 0.1x &> K-1\,800 \\ x &> 10K-18\,000 \end{align*}$$

      Il suffit donc que la dixième personne gagne assez.

4.
   a. On range les dix revenus. La médiane est la demi-somme de la cinquième et de la sixième valeur.

      Si $x=1\,000$, ces valeurs sont $1\,800$ et $2\,000$ : **la médiane est $1\,900$ €**.

      Si $x=1\,900$, ce sont $1\,900$ et $2\,000$ : **la médiane est $1\,950$ €**.

      Si $x=3\,000$, ce sont $2\,000$ et $2\,100$ : **la médiane est $2\,050$ €**.

   b. Si $x\leqslant1\,800$, les valeurs du milieu sont $1\,800$ et $2\,000$ : **la médiane est $1\,900$**.

      Si $1\,800\leqslant x\leqslant2\,100$, les valeurs du milieu sont ~x~ et $2\,000$ : **la médiane est $\dfrac{2\,000+x}{2}$**.

      Si $x\geqslant2\,100$, les valeurs du milieu sont $2\,000$ et $2\,100$ : **la médiane est $2\,050$**.

   c. Dans le deuxième cas, la médiane augmente avec ~x~ : elle va de $\dfrac{2\,000+1\,800}{2}=1\,900$ à $\dfrac{2\,000+2\,100}{2}=2\,050$. **La nouvelle médiane reste donc toujours entre $1\,900$ € et $2\,050$ €**, alors que la moyenne peut dépasser n'importe quel nombre.

      Sur le graphique, la moyenne est en bleu, en trait plein. La médiane est en rouge, en pointillés.

      ```courbe
      x: 0 ; 4000
      y: 1700 ; 2300
      grille: 500 ; 100
      m(x) = 0.1*x+1800 sur [0 ; 4000]   bleu
      p(x) = 1900 sur [0 ; 1800]   rouge pointillé
      q(x) = 1000+0.5*x sur [1800 ; 2100]   rouge pointillé
      r(x) = 2050 sur [2100 ; 4000]   rouge pointillé
      taille: moyenne
      description: En bleu, la moyenne : un segment qui monte de 1800 à 2200 quand x va de 0 à 4000. En rouge pointillé, la médiane : elle vaut 1900 jusqu'à x = 1800, monte jusqu'à 2050 pour x = 2100, puis reste constante.
      ```

5.
   a. Chaque revenu est strictement inférieur à la moyenne. En additionnant les ~10~ revenus, on obtient une somme strictement inférieure à ~10~ fois la moyenne. Or, par définition, la somme est **égale** à ~10~ fois la moyenne. **C'est impossible.**
   b. **Oui.** La somme des ~N~ revenus serait strictement inférieure à ~N~ fois la moyenne, alors qu'elle lui est égale. **Dans n'importe quel groupe, une personne au moins a un revenu supérieur ou égal à la moyenne.**
   c. **Oui, c'est possible** : à la question 1) c), neuf clients sur dix gagnent strictement moins que la moyenne.

6.
   a. La somme des salaires, en euros, est :

      $$8\times1\,800+3\,600+12\,000=30\,000$$

      La moyenne est $\dfrac{30\,000}{10}=3\,000$ : **l'annonce est vraie**. Les huit plus petites valeurs sont égales à $1\,800$, donc la cinquième et la sixième aussi : **la médiane est $1\,800$ €**. Huit salariés sur dix gagnent $1\,800$ € : ils pensent sans doute que l'annonce ne parle pas d'eux.

   b. Le plus haut salaire devient $24\,000$ €. La somme est $30\,000+12\,000=42\,000$. **La moyenne est $4\,200$ €. La médiane est toujours $1\,800$ €.** Le taux d'évolution de la moyenne est :

      $$\dfrac{4\,200-3\,000}{3\,000}=0.4$$

      **La moyenne augmente de ~40~ %**, alors que neuf salaires n'ont pas changé.

   c. On ajoute ~100~ à toutes les valeurs. **La moyenne devient $3\,100$ € et la médiane $1\,900$ €.** Chaque salaire et la moyenne augmentent du même nombre : les écarts à la moyenne ne changent pas. **L'écart type ne change pas.**
   d. On multiplie toutes les valeurs par ~1.05~.

      $$\begin{align*} 3\,000\times1.05 &= 3\,150 \\ 1\,800\times1.05 &= 1\,890 \end{align*}$$

      **La moyenne devient $3\,150$ € et la médiane $1\,890$ €.**

   e. **Pour décrire un salarié « du milieu », on choisit la médiane.** **Pour retrouver la somme totale, on choisit la moyenne** : $10\times3\,000=30\,000$. Aucun des deux n'est faux, mais ils ne répondent pas à la même question.
