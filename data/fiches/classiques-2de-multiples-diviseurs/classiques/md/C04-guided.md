Un nombre premier est un entier naturel qui a exactement deux diviseurs : ~1~ et lui-même. Pour les trouver tous, jusqu'à un nombre choisi, on barre les autres. Cette méthode porte le nom d'Ératosthène, un savant grec du IIIe siècle avant notre ère.

Voici les entiers de ~1~ à ~120~, rangés en ~6~ colonnes.

| Col. 1 | Col. 2 | Col. 3 | Col. 4 | Col. 5 | Col. 6 |
| --- | --- | --- | --- | --- | --- |
| $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
| $13$ | $14$ | $15$ | $16$ | $17$ | $18$ |
| $19$ | $20$ | $21$ | $22$ | $23$ | $24$ |
| $25$ | $26$ | $27$ | $28$ | $29$ | $30$ |
| $31$ | $32$ | $33$ | $34$ | $35$ | $36$ |
| $37$ | $38$ | $39$ | $40$ | $41$ | $42$ |
| $43$ | $44$ | $45$ | $46$ | $47$ | $48$ |
| $49$ | $50$ | $51$ | $52$ | $53$ | $54$ |
| $55$ | $56$ | $57$ | $58$ | $59$ | $60$ |
| $61$ | $62$ | $63$ | $64$ | $65$ | $66$ |
| $67$ | $68$ | $69$ | $70$ | $71$ | $72$ |
| $73$ | $74$ | $75$ | $76$ | $77$ | $78$ |
| $79$ | $80$ | $81$ | $82$ | $83$ | $84$ |
| $85$ | $86$ | $87$ | $88$ | $89$ | $90$ |
| $91$ | $92$ | $93$ | $94$ | $95$ | $96$ |
| $97$ | $98$ | $99$ | $100$ | $101$ | $102$ |
| $103$ | $104$ | $105$ | $106$ | $107$ | $108$ |
| $109$ | $110$ | $111$ | $112$ | $113$ | $114$ |
| $115$ | $116$ | $117$ | $118$ | $119$ | $120$ |

1. Le crible.
   a. Barrer ~1~. Garder ~2~ et barrer tous ses autres multiples. Faire de même avec ~3~, puis avec ~5~, puis avec ~7~.
   b. Écrire la liste des nombres qui restent. Combien y en a-t-il ?
2. Pourquoi peut-on s'arrêter à ~7~ ? Soit ~n~ un entier compris entre ~2~ et ~120~, qui n'est pas premier. On peut écrire ~n=d*q~, où ~d~ et ~q~ sont des entiers tels que ~1<d<=q~.
   a. Donner ~d~ et ~q~ pour ~n=91~.
   b. Montrer que ~d^2<=n~. En déduire que ~d<=10~.
   c. On rappelle que tout entier supérieur ou égal à ~2~ a un diviseur premier. Montrer que ~n~ est un multiple de ~2~, de ~3~, de ~5~ ou de ~7~. Conclure.
3. Les colonnes.
   a. À partir de la deuxième ligne, dans quelles colonnes trouve-t-on des nombres premiers ?
   b. Les nombres d'une même ligne s'écrivent ~6k+1~, ~6k+2~, ~6k+3~, ~6k+4~, ~6k+5~ et ~6k+6~, où ~k~ est un entier naturel. Démontrer que tout nombre premier ~p>=5~ s'écrit ~6k+1~ ou ~6k+5~.
   c. La réciproque est-elle vraie : un nombre qui s'écrit ~6k+1~ ou ~6k+5~ est-il toujours premier ?
   d. Deux nombres premiers ~p~ et ~p+2~ sont dits **jumeaux**, comme ~11~ et ~13~. Montrer que, si ~p>=5~, le nombre ~p+1~ placé entre eux est un multiple de ~6~.
4. Une propriété étonnante. Soit ~p~ un nombre premier, avec ~p>=5~.
   a. Calculer ~p^2-1~ pour ~p=5~, ~p=7~ et ~p=11~. Vérifier que les trois résultats sont des multiples de ~24~.
   b. Expliquer pourquoi il existe un entier ~m~ tel que ~p=6m+1~ ou ~p=6m-1~.
   c. Montrer que ~p^2-1=12m(3m+1)~ dans le premier cas, et que ~p^2-1=12m(3m-1)~ dans le second.
   d. En étudiant le cas ~m~ pair et le cas ~m~ impair, montrer que ~m(3m+1)~ et ~m(3m-1)~ sont toujours pairs. Conclure.
5. Tester un seul nombre.
   a. Le nombre ~2021~ est-il premier ? On essaiera les nombres premiers dans l'ordre, à la calculatrice.
   b. On donne ~47^2=2209~. Quels nombres premiers suffit-il d'essayer pour savoir si ~2027~ est premier ? Conclure.
6. En Python, `n % d` donne le reste de la division euclidienne de `n` par `d`. La fonction `est_premier(n)` doit renvoyer `True` si `n` est premier et `False` sinon. La fonction `compte(N)` doit renvoyer le nombre de nombres premiers de `2` à `N`.

   ```python
   def est_premier(n):
       if n < 2:
           return False
       d = 2
       while d * d <= n:
           if n % d == 0:
               return ......
           d = d + 1
       return ......


   def compte(N):
       c = 0
       for n in range(2, N + 1):
           if est_premier(n):
               c = ......
       return c
   ```

   a. Compléter les pointillés.
   b. Pourquoi la boucle `while` peut-elle s'arrêter dès que `d * d` dépasse `n` ?
   c. Quelle valeur `compte(120)` doit-elle renvoyer ? Exécuter `compte(1000)` et `compte(10000)` sur un ordinateur. Les nombres premiers deviennent-ils plus rares ?
