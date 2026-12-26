A prime number is a natural number that has exactly two divisors: ~1~ and itself. The list begins with ~2~, ~3~, ~5~, ~7~, ~11~, ~13~… Does it ever stop? The Greek mathematician Euclid gave the answer about ~2300~ years ago.

1. A false trail. We multiply the first prime numbers, then add ~1~.
   a. Work out ~2*3+1~, ~2*3*5+1~ and ~2*3*5*7+1~. Check that the results are prime.
   b. We assume that ~2*3*5*7*11+1~ is prime too. A student claims: "We always get a prime number." Work out ~2*3*5*7*11*13+1~, then divide the result by ~59~. What can be concluded?
2. A useful result. Let ~n~ be an integer with ~n>=2~. Let ~d~ be the smallest divisor of ~n~ that is strictly greater than ~1~.
   a. Give ~d~ for ~n=15~, ~n=49~ and ~n=13~.
   b. Suppose that ~d~ is not prime. Then it has a divisor ~q~ such that ~1<q<d~. Show that ~q~ is also a divisor of ~n~.
   c. Explain why this is impossible. What has just been proved about integers greater than or equal to ~2~?
3. Euclid's proof. We use proof by contradiction: suppose that there are only finitely many prime numbers. Then we can write the complete list of them. Let ~P~ be the product of all the numbers in this list, and let ~N=P+1~.
   a. Explain why ~N~ has a prime divisor ~p~, and why ~p~ also divides ~P~.
   b. Deduce that ~p~ divides ~N-P~. Why is this impossible?
   c. Conclude.
4. A prime number machine. We start from the number ~2~. At each step, we multiply all the numbers already found, add ~1~, and keep the smallest prime divisor of the result.
   a. Check that the next three numbers are ~3~, ~7~ and ~43~.
   b. Find the two numbers after that. For the second one, we assume that the result to be studied has no prime divisor less than ~50~.
   c. Explain why the machine gives a new prime number at each step. Does it give them in order?
5. Prime deserts.
   a. We have ~2*3*4*5=120~. Without doing any division, explain why ~122~, ~123~, ~124~ and ~125~ are not prime.
   b. Let $A=2\times3\times4\times\ldots\times101$ be the product of all the integers from ~2~ to ~101~. Let ~k~ be an integer between ~2~ and ~101~. Show that ~A+k~ is a multiple of ~k~, and that it is not prime.
   c. How many consecutive integers, with no prime number among them, have we found? Does this contradict question 3)?
6. Going further. A prime number other than ~2~ is odd. So it can be written ~4m+1~ or ~4m+3~, where ~m~ is a natural number. We are going to show that there are infinitely many prime numbers of the form ~4m+3~.
   a. Give the first five prime numbers of the form ~4m+3~.
   b. Show that the product ~(4m+1)(4r+1)~ is a multiple of ~4~, plus ~1~, where ~m~ and ~r~ are natural numbers.
   c. Suppose that there are only finitely many prime numbers of the form ~4m+3~. Let ~B~ be the product of all these numbers, and let ~C=4B-1~. Show that ~C=4(B-1)+3~.
   d. We assume that ~C~ is a product of prime numbers. Show that at least one of them is of the form ~4m+3~.
   e. Deduce a contradiction, then conclude.
