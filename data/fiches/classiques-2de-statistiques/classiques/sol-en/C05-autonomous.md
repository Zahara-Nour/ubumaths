The idea: a person who has many friends is listed by many people. So this person counts several times in the list of friends of friends.

1. We count the segments that start from each point: A has ~4~ friends, B and C have ~2~, D and E have ~1~. The sum is ~4+2+2+1+1=10~, so ~m=10/5=2~.

   Each person is listed by each of their friends: A is listed ~4~ times with the number ~4~, B and C are listed ~2~ times with the number ~2~, D and E are listed ~1~ time with the number ~1~. The list contains ~10~ numbers, and their sum is:

   $$4^2+2^2+2^2+1^2+1^2=26$$

   So ~M=26/10=2.6~. **We get ~m=2~ and ~M=2.6~.**

   In the mean ~m~, each person counts only once. **In the mean ~M~, a person who has many friends is listed many times: this person carries more weight.**

2.
   a. Each person has ~2~ friends, so ~m=2~. The list of friends of friends contains ~10~ numbers, all equal to ~2~, so ~M=2~. **The two means are equal.**
   b. **No.** We choose a person who has the greatest number of friends. All their friends have at most as many friends as they do. So the mean of their friends' numbers does not exceed their own number. This person does not have fewer friends than their friends have on average.

3.
   a. This is an algebraic identity: ~(k-m)^2=k^2-2mk+m^2~. We take the mean of each term over the ~N~ people, by linearity of the mean. The mean of the ~k^2~ is ~q~. The mean of the ~2mk~ is $2m\times m$, because the mean of the ~k~ is ~m~. The number ~m^2~ does not depend on the person.

      $$\begin{align*} s^2 &= q-2m\times m+m^2 \\ &= q-2m^2+m^2 \\ &= q-m^2 \end{align*}$$

      **We do get ~s^2=q-m^2~.**

   b. A person who has ~k~ friends is listed ~k~ times, each time with the number ~k~. So this person adds ~k~ numbers to the list, and ~k^2~ to its sum. The number of values in the list is the sum of the numbers of friends, ~N*m~. The sum of the list is the sum of the squares, ~N*q~. The number ~m~ is not zero, because everyone has at least one friend. Moreover, ~q=m^2+s^2~ by question 3) a).

      $$\begin{align*} M &= \dfrac{Nq}{Nm} = \dfrac{q}{m} \\ &= \dfrac{m^2+s^2}{m} \\ &= m+\dfrac{s^2}{m} \end{align*}$$

      **This is the required formula.** In the original network, ~q=26/5=5.2~, so ~s^2=5.2-2^2=1.2~ and $2+\dfrac{1.2}{2}=2.6$: we find ~M~ again.

      Since $s^2\geqslant0$ and ~m>0~, we have $\dfrac{s^2}{m}\geqslant0$. **We deduce that $M\geqslant m$ in every network.** Equality holds if and only if ~s=0~, that is if all the people have the same number of friends, as in the circle.

4.
   a. The star has ~100~ friends, and each of the ~100~ other people has ~1~. The sum of the numbers of friends is ~100+100=200~, and the sum of their squares is $100^2+100\times1^2=10\,100$.

      $$\dfrac{200}{101}\approx1.98$$

      $$\dfrac{10\,100}{200}=50.5$$

      **The mean ~m~ is about ~1.98~, and ~M=50.5~.** The ~100~ people all have fewer friends than their only friend, the star.

   b. The mean of the two sizes is ~(10+30)/2=20~. For the answers, ~10~ students answer ~10~, and ~30~ students answer ~30~:

      $$\dfrac{10\times10+30\times30}{40}=\dfrac{1\,000}{40}=25$$

      **The mean of the sizes is ~20~, but the mean of the answers is ~25~.** The large group is listed by ~30~ students, the small one by only ~10~. It is the same idea as for the friends of friends: the large value is listed most often.
