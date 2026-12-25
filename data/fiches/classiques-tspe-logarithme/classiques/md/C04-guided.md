Un nombre premier est un entier supérieur ou égal à ~2~ qui n'est divisible que par ~1~ et par lui-même. En décembre 2026, le plus grand nombre premier connu est $N=2^{136\,279\,841}-1$, découvert en octobre 2024. Aucune calculatrice ne peut l'afficher. Combien a-t-il de chiffres ?

Pour ~x>0~, on pose $\log(x)=\dfrac{\ln(x)}{\ln(10)}$ : c'est le **logarithme décimal** de ~x~. Pour tout réel ~y~, on pose $10^y=\mathrm{e}^{y\ln(10)}$. La **partie entière** d'un réel positif est le plus grand entier inférieur ou égal à ce réel : celle de ~3.7~ est ~3~.

1. Compter les chiffres.
   a. Soit $A\geqslant1$ un entier qui s'écrit avec ~n~ chiffres. Justifier que $10^{n-1}\leqslant A<10^n$. En déduire que $n-1\leqslant\log(A)<n$, puis que ~n~ est la partie entière de $\log(A)$, plus ~1~.
   b. Soit ~m~ un entier naturel. Montrer que $\log(2^m)=m\log(2)$. Combien $2^{100}$ a-t-il de chiffres ?
   c. La fonction Python ci-dessous compte les chiffres de ~A~ en divisant par ~10~ autant de fois qu'il le faut. La compléter (`A // 10` est le quotient entier de ~A~ par ~10~), puis vérifier le résultat de la question précédente.

      ```python
      def nb_chiffres(A):
          n = 1
          while .........:
              A = A // 10
              n = .........
          return n
      ```

2. Le nombre de chiffres de ~N~.
   a. Soit ~m~ un entier, $m\geqslant1$. Pourquoi ~2^m~ n'est-il pas une puissance de ~10~ ? En déduire que ~2^m~ et ~2^m-1~ ont le même nombre de chiffres.
   b. On donne $\log(2)\approx0.30102999566$. Combien ~N~ a-t-il de chiffres ? Combien de pages faut-il pour l'imprimer, à $3\,000$ chiffres par page ?
   c. Un élève a pris $\log(2)\approx0.301$. Combien de chiffres trouve-t-il ? D'où vient l'écart ?
3. Le premier et le dernier chiffre de ~N~.
   a. Montrer que $2^{136\,279\,841}=10^{41\,024\,319}\times10^s$, où $s\approx0.945$. En déduire le premier chiffre de ~N~.
   b. Observer le dernier chiffre de ~2~, ~2^2~, ~2^3~, ~2^4~, ~2^5~… En déduire celui de ~N~.
4. Un prix est promis à qui trouvera un nombre premier d'au moins cent millions de chiffres. On cherche un nombre de la forme ~2^m-1~. À partir de quel entier ~m~ a-t-il assez de chiffres ?
5. Avec trois chiffres ~9~, on peut écrire $9^{(9^9)}$. Combien ce nombre a-t-il de chiffres ? On donne $\log(9)\approx0.95424250944$.
