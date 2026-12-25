The idea: a person who has many friends is listed by many people. So this person counts several times in the list of friends of friends.

1.
   a. We count the segments that start from each point. **A has ~4~ friends, B and C have ~2~, D and E have ~1~.**
   b. The sum is ~4+2+2+1+1=10~, and ~10/5=2~. **The mean is ~m=2~.**
   c. **There are ~5~ friendships.** Each friendship joins two people: it is counted once for each of them. **So the sum of the numbers of friends is ~2*5=10~.**
   d. For the friends of A:

      $$\dfrac{2+2+1+1}{4}=1.5$$

      The friends of B are A and C: the mean is ~(4+2)/2=3~. The friends of C are A and B: the mean is again ~(4+2)/2=3~. The only friend of D and of E is A: the mean is ~4~. **We get ~1.5~ for A, ~3~ for B and for C, ~4~ for D and for E.**

   e. We compare: ~2<3~ for B and C, ~1<4~ for D and E. **Four people out of five have fewer friends than their friends have on average.** Only A has more, because ~4>1.5~.

2.
   a. Each person is listed by each of their friends.

      | Person | A | B | C | D | E |
      | --- | --- | --- | --- | --- | --- |
      | Number of friends | $4$ | $2$ | $2$ | $1$ | $1$ |
      | Number of times listed | $4$ | $2$ | $2$ | $1$ | $1$ |

   b. **The list contains ~4+2+2+1+1=10~ numbers.** The number ~4~ is written ~4~ times in it, which makes $4\times4=4^2$. Similarly, B and C each account for ~2^2~, D and E each account for ~1^2~.

      $$4^2+2^2+2^2+1^2+1^2=26$$

   c. We work out ~26/10=2.6~. **The mean is ~M=2.6~. It is greater than ~m=2~.**
   d. In the mean ~m~, each person counts only once. **In the mean ~M~, a person who has many friends is listed many times: this person carries more weight.** Here, A is listed ~4~ times, while D and E are listed only once.

3.
   a. Each person has ~2~ friends, so ~m=2~. The combined list contains ~10~ numbers, all equal to ~2~, so ~M=2~. **The two means are equal.**
   b. We choose a person who has the greatest number of friends. All their friends have at most as many friends as they do. So the mean of their friends' numbers does not exceed their own number. **This person does not have fewer friends than their friends have on average.** **So it is never possible for everyone at once.**

4.
   a. This is an algebraic identity: **~(k-m)^2=k^2-2mk+m^2~**.
   b. We take the mean of each term over the ~N~ people, by linearity of the mean. The mean of the ~k^2~ is ~q~. The mean of the ~2mk~ is $2m\times m$, because the mean of the ~k~ is ~m~. The number ~m^2~ does not depend on the person.

      $$\begin{align*} s^2 &= q-2m\times m+m^2 \\ &= q-2m^2+m^2 \\ &= q-m^2 \end{align*}$$

      **We do get ~s^2=q-m^2~.** In the original network, ~q=26/5=5.2~, so ~s^2=5.2-2^2=1.2~. Direct calculation: the deviations from ~m~ are ~2~, ~0~, ~0~, ~-1~ and ~-1~, and ~(4+0+0+1+1)/5=1.2~.

   c. The number of values in the combined list is the sum of the numbers of friends, that is **~N*m~**. A person who has ~k~ friends is listed ~k~ times in it, with the number ~k~: this person accounts for ~k^2~. So the sum of the list is the sum of the squares, that is **~N*q~**. The number ~m~ is not zero, because everyone has at least one friend.

      $$M=\dfrac{Nq}{Nm}=\dfrac{q}{m}$$

   d. By question 4) b), ~q=m^2+s^2~.

      $$M=\dfrac{m^2+s^2}{m}=m+\dfrac{s^2}{m}$$

      **This is the required formula.** In the original network, $2+\dfrac{1.2}{2}=2.6$: we find ~M~ again.

   e. A square is positive or zero, so $s^2\geqslant0$. Moreover, ~m>0~, so $\dfrac{s^2}{m}\geqslant0$. **We deduce that $M\geqslant m$.** Equality holds if and only if ~s=0~, **that is if all the people have the same number of friends**, as in the circle.

5.
   a. The star has ~100~ friends, and each of the ~100~ other people has ~1~. The sum is ~100+100=200~.

      $$\dfrac{200}{101}\approx1.98$$

      **The mean ~m~ is about ~1.98~.**

   b. The sum of the squares is $100^2+100\times1^2=10\,100$, and the combined list contains ~200~ numbers.

      $$M=\dfrac{10\,100}{200}=50.5$$

      **The mean ~M~ is ~50.5~.** Each of the ~100~ other people has ~1~ friend, and this friend has ~100~. The star has ~100~ friends, who have only one each. **So ~100~ people out of ~101~ have fewer friends than their friends have on average.**

6.
   a. We work out ~(10+30)/2=20~. **The mean of the two sizes is ~20~ students.**
   b. ~10~ students answer ~10~, and ~30~ students answer ~30~.

      $$\dfrac{10\times10+30\times30}{40}=\dfrac{1\,000}{40}=25$$

      **The mean of the answers is ~25~ students.**

   c. A group of ~k~ students is listed ~k~ times, like a person who has ~k~ friends: the same formula applies. Here ~m=20~. The two deviations from the mean are ~-10~ and ~10~, so ~s^2=(100+100)/2=100~.

      $$20+\dfrac{100}{20}=25$$

      **We find ~25~ again.**

   d. **A full bus carries many people, so many people say that their bus was full.** Almost nobody is there to see the empty buses.
