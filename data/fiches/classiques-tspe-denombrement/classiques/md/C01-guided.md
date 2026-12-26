Combien de personnes faut-il réunir pour avoir plus d'une chance sur deux que deux d'entre elles, au moins, fêtent leur anniversaire le même jour ? Avant tout calcul, noter une réponse au hasard : on la comparera au résultat.

On adopte un modèle simple. L'année a ~365~ jours (on écarte le 29 février). Chaque personne a un jour d'anniversaire tiré au hasard, tous les jours étant équiprobables, et les jours des différentes personnes sont indépendants. Pour tout entier $n\geqslant1$, on note $p(n)$ la probabilité qu'au moins deux personnes, dans un groupe de ~n~, aient le même jour d'anniversaire. On a donc $p(1)=0$.

1. Calculer $p(n)$. On numérote les personnes de ~1~ à ~n~, avec $2\leqslant n\leqslant365$.
   a. Une issue est la liste des ~n~ jours d'anniversaire, dans l'ordre des numéros. De quel type d'objet s'agit-il ? Combien y a-t-il d'issues ?
   b. Combien d'issues correspondent à des jours tous différents ?
   c. En déduire que :

      $$p(n)=1-\dfrac{365\times364\times\ldots\times(365-n+1)}{365^n}$$

2. Trouver les seuils.
   a. Que vaut $p(n)$ si $n\geqslant366$ ? Justifier.
   b. Montrer que $1-p(n+1)=(1-p(n))\times\dfrac{365-n}{365}$ pour tout entier ~n~ de ~1~ à ~365~. En déduire que, de $p(1)$ à $p(366)$, les probabilités augmentent strictement.
   c. La fonction Python `seuil(s)` doit renvoyer le plus petit entier ~n~ tel que $p(n)>s$. La variable `q` contient $1-p(n)$. Compléter les pointillés, puis exécuter `seuil(0.5)`, `seuil(0.9)` et `seuil(0.99)`.

      ```python
      def seuil(s):
          n = 1
          q = 1
          while 1 - q <= s:
              q = q * .........
              n = .........
          return n
      ```

   d. Répondre à la question du début et comparer avec la réponse notée.
3. D'où vient la surprise ? Vous êtes dans une salle avec d'autres personnes.
   a. Il y a ~22~ autres personnes. Calculer la probabilité que l'une d'elles, au moins, ait le même jour d'anniversaire que **vous**.
   b. Combien d'autres personnes faut-il, au minimum, pour que cette probabilité dépasse $\dfrac{1}{2}$ ?
   c. Combien de paires peut-on former avec ~23~ personnes ? Expliquer la surprise.
4. Se passer de la machine.
   a. Montrer que $\mathrm{e}^{-x}\geqslant1-x$ pour tout réel ~x~.
   b. En déduire que, pour tout entier ~n~ tel que $2\leqslant n\leqslant365$ :

      $$1-p(n)\leqslant\mathrm{e}^{-\frac{n(n-1)}{2\times365}}$$

   c. On donne $\ln(2)<0.69315$. Démontrer que $p(23)>\dfrac{1}{2}$ avec une seule division.
5. Des codes tirés au hasard. Une entreprise donne à chaque client un code tiré au hasard parmi ~N~ codes équiprobables, sans vérifier s'il a déjà servi. Les tirages sont indépendants. Il y a ~n~ clients, avec $2\leqslant n\leqslant N$.
   a. Adapter la question 4) pour montrer que, si $n(n-1)>2N\ln(2)$, alors la probabilité qu'au moins deux clients aient le même code est supérieure à $\dfrac{1}{2}$.
   b. Les codes ont ~4~ chiffres, donc $N=10^4$. Quel est le plus petit entier ~n~ qui vérifie cette condition ?
   c. Même question avec des codes à ~6~ chiffres. Un code à ~6~ chiffres suffit-il pour distinguer les clients ?
