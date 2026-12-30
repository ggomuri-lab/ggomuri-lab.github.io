---
chapter: Chapter 8. Integration on Product Spaces
title: 8.1 Measurability on Cartesian Products
---
:::def 8.1
1. For sets \(X,Y\), \(X\times Y=\{(x,y):x\in X,\ y\in Y\}\), and \(A\times B\) \((A\subset X,\ B\subset Y)\) is a **rectangle**.
2. For measurable spaces \((X,\mathscr S),(Y,\mathscr T)\), a set \(A\times B\) with \(A\in\mathscr S\), \(B\in\mathscr T\) is a **measurable rectangle**.
3. A finite union \(Q=R_1\cup\dots\cup R_n\) of disjoint measurable rectangles is an **elementary set**; \(\mathscr E\) is the class of all elementary sets.
4. \(\mathscr S\times\mathscr T\) is the smallest \(\sigma\)-algebra in \(X\times Y\) containing every measurable rectangle.
5. A **monotone class** \(\mathfrak M\) is a collection of sets such that \(A_i\in\mathfrak M\), \(A_i\subset A_{i+1}\) imply \(\bigcup A_i\in\mathfrak M\), and \(B_i\in\mathfrak M\), \(B_i\supset B_{i+1}\) imply \(\bigcap B_i\in\mathfrak M\).
6. For \(E\subset X\times Y\), the **\(x\)-section** is \(E_x=\{y:(x,y)\in E\}\subset Y\) and the **\(y\)-section** is \(E^y=\{x:(x,y)\in E\}\subset X\).
:::

:::fix 교정
노트는 \(E_x\)를 \(y\)-section, \(E^y\)를 \(x\)-section이라고 적었다. Rudin의 이름은 \(E_x\)가 \(x\)-section, \(E^y\)가 \(y\)-section이다.
:::

:::thm 8.2
If \(E\in\mathscr S\times\mathscr T\), then \(E_x\in\mathscr T\) and \(E^y\in\mathscr S\) for every \(x\in X\), \(y\in Y\).
:::

:::proof
Let \(\Omega=\{E\in\mathscr S\times\mathscr T: \ E_x\in\mathscr T\text{ for all }x\}\). If \(E=A\times B\), then \(E_x=B\) for \(x\in A\) and \(E_x=\emptyset\) for \(x\notin A\). So every measurable rectangle is in \(\Omega\). \(\Omega\) is a \(\sigma\)-algebra:

1. \(X\times Y\in\Omega\), since \(Y\in\mathscr T\).
2. \((E^c)_x=\{y:(x,y)\notin E\}=(E_x)^c\).
3. \(\big(\bigcup E_i\big)_x=\bigcup(E_i)_x\).

Hence \(\Omega=\mathscr S\times\mathscr T\). The proof for \(E^y\) is the same. ∎
:::

:::thm 8.3
\(\mathscr S\times\mathscr T\) is the smallest monotone class which contains all elementary sets.
:::

:::proof \(\mathscr E\) is closed under \(\cap\), \(\setminus\), \(\cup\)
Let \(\mathfrak M\) be the smallest monotone class containing \(\mathscr E\). Since \(\mathscr S\times\mathscr T\) is a monotone class containing \(\mathscr E\), \(\mathfrak M\subset\mathscr S\times\mathscr T\). Note that

$$
(A_1\times B_1)\cap(A_2\times B_2)=(A_1\cap A_2)\times(B_1\cap B_2),
$$

$$
(A_1\times B_1)\setminus(A_2\times B_2)=\big[(A_1\setminus A_2)\times B_1\big]\cup\big[(A_1\cap A_2)\times(B_1\setminus B_2)\big],
$$

a disjoint union. Hence \(P,Q\in\mathscr E\) implies \(P\cap Q\in\mathscr E\) and \(P\setminus Q\in\mathscr E\). Since \(P\cup Q=(P\setminus Q)\cup Q\) is a disjoint union, \(P\cup Q\in\mathscr E\).
:::

:::proof The same holds for \(\mathfrak M\)
For \(P\subset X\times Y\) let

$$
\Omega(P)=\{Q: \ P\setminus Q,\ Q\setminus P,\ P\cup Q\in\mathfrak M\}.
$$

Then \(Q\in\Omega(P)\) iff \(P\in\Omega(Q)\), and \(\Omega(P)\) is a monotone class. For \(P\in\mathscr E\), \(\mathscr E\subset\Omega(P)\), hence \(\mathfrak M\subset\Omega(P)\). Now fix \(Q\in\mathfrak M\). For \(P\in\mathscr E\), \(Q\in\Omega(P)\), so \(P\in\Omega(Q)\). Thus \(\mathscr E\subset\Omega(Q)\), hence \(\mathfrak M\subset\Omega(Q)\). So \(P,Q\in\mathfrak M\) implies \(P\setminus Q\), \(Q\setminus P\), \(P\cup Q\in\mathfrak M\).
:::

:::proof \(\mathfrak M\) is a \(\sigma\)-algebra
\(X\times Y\in\mathscr E\subset\mathfrak M\), so \(Q\in\mathfrak M\) implies \(Q^c=(X\times Y)\setminus Q\in\mathfrak M\). If \(P_i\in\mathfrak M\), then \(Q_n=P_1\cup\dots\cup P_n\in\mathfrak M\), \(Q_n\subset Q_{n+1}\), and \(\bigcup P_i=\bigcup Q_n\in\mathfrak M\). So \(\mathfrak M\) is a \(\sigma\)-algebra containing \(\mathscr E\), hence \(\mathscr S\times\mathscr T\subset\mathfrak M\). ∎
:::

:::fix 교정
노트의 차집합 식 좌변은 \((A_1\times B_1)\setminus(A_1\times B_2)\)인데 \(\setminus(A_2\times B_2)\)이다. 또 \(P\cap Q\in\mathscr E\)의 이유를 "\(\mathscr E\subset\mathscr S\times\mathscr T\)"라고 했는데, rectangle에 대한 두 식에서 나온다.
:::
