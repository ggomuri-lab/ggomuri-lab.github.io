:::def 8.1
1. set \(X,Y\)에 대해 \(X\times Y=\{(x,y):x\in X,\ y\in Y\}\)이고, \(A\times B\) \((A\subset X,\ B\subset Y)\)를 **rectangle**이라 한다.
2. measurable space \((X,\mathscr S),(Y,\mathscr T)\)에서 \(A\in\mathscr S\), \(B\in\mathscr T\)인 \(A\times B\)를 **measurable rectangle**이라 한다.
3. disjoint한 measurable rectangle의 유한 합집합 \(Q=R_1\cup\dots\cup R_n\)을 **elementary set**이라 하고, 그 전체를 \(\mathscr E\)라 한다.
4. \(\mathscr S\times\mathscr T\)는 모든 measurable rectangle을 포함하는 \(X\times Y\)의 가장 작은 \(\sigma\)-algebra이다.
5. **monotone class** \(\mathfrak M\)은, \(A_i\in\mathfrak M\), \(A_i\subset A_{i+1}\)이면 \(\bigcup A_i\in\mathfrak M\)이고 \(B_i\in\mathfrak M\), \(B_i\supset B_{i+1}\)이면 \(\bigcap B_i\in\mathfrak M\)인 set들의 모임이다.
6. \(E\subset X\times Y\)에 대해 \(E_x=\{y:(x,y)\in E\}\subset Y\)가 **\(x\)-section**, \(E^y=\{x:(x,y)\in E\}\subset X\)가 **\(y\)-section**이다.
:::

:::fix 교정
노트는 \(E_x\)를 \(y\)-section, \(E^y\)를 \(x\)-section이라고 적었다. Rudin의 이름은 \(E_x\)가 \(x\)-section, \(E^y\)가 \(y\)-section이다.
:::

:::thm 8.2
\(E\in\mathscr S\times\mathscr T\)이면 모든 \(x\in X\), \(y\in Y\)에 대해 \(E_x\in\mathscr T\), \(E^y\in\mathscr S\)이다.
:::

:::proof
\(\Omega=\{E\in\mathscr S\times\mathscr T: \ \text{모든 }x\text{에서 }E_x\in\mathscr T\}\)라 하자. \(E=A\times B\)이면 \(x\in A\)에서 \(E_x=B\), \(x\notin A\)에서 \(E_x=\emptyset\)이다. 즉 모든 measurable rectangle이 \(\Omega\)에 속한다. \(\Omega\)는 \(\sigma\)-algebra이다.

1. \(Y\in\mathscr T\)이므로 \(X\times Y\in\Omega\).
2. \((E^c)_x=\{y:(x,y)\notin E\}=(E_x)^c\).
3. \(\big(\bigcup E_i\big)_x=\bigcup(E_i)_x\).

따라서 \(\Omega=\mathscr S\times\mathscr T\)이다. \(E^y\)의 증명도 같다. ∎
:::

:::thm 8.3
\(\mathscr S\times\mathscr T\)는 모든 elementary set을 포함하는 가장 작은 monotone class이다.
:::

:::proof \(\mathscr E\) is closed under \(\cap\), \(\setminus\), \(\cup\)
\(\mathfrak M\)을 \(\mathscr E\)를 포함하는 가장 작은 monotone class라 하자. \(\mathscr S\times\mathscr T\)는 \(\mathscr E\)를 포함하는 monotone class이므로 \(\mathfrak M\subset\mathscr S\times\mathscr T\)이다. 다음에 주목한다.

$$
(A_1\times B_1)\cap(A_2\times B_2)=(A_1\cap A_2)\times(B_1\cap B_2),
$$

$$
(A_1\times B_1)\setminus(A_2\times B_2)=\big[(A_1\setminus A_2)\times B_1\big]\cup\big[(A_1\cap A_2)\times(B_1\setminus B_2)\big],
$$

(disjoint union). 따라서 \(P,Q\in\mathscr E\)이면 \(P\cap Q\in\mathscr E\), \(P\setminus Q\in\mathscr E\)이다. \(P\cup Q=(P\setminus Q)\cup Q\)가 disjoint union이므로 \(P\cup Q\in\mathscr E\)이다.
:::

:::proof The same holds for \(\mathfrak M\)
\(P\subset X\times Y\)에 대해

$$
\Omega(P)=\{Q: \ P\setminus Q,\ Q\setminus P,\ P\cup Q\in\mathfrak M\}.
$$

라 하자. \(Q\in\Omega(P)\)일 필요충분조건은 \(P\in\Omega(Q)\)이고, \(\Omega(P)\)는 monotone class이다. \(P\in\mathscr E\)이면 \(\mathscr E\subset\Omega(P)\), 따라서 \(\mathfrak M\subset\Omega(P)\)이다. 이제 \(Q\in\mathfrak M\)을 고정한다. \(P\in\mathscr E\)에 대해 \(Q\in\Omega(P)\)이므로 \(P\in\Omega(Q)\)이다. 즉 \(\mathscr E\subset\Omega(Q)\), 따라서 \(\mathfrak M\subset\Omega(Q)\)이다. 그러므로 \(P,Q\in\mathfrak M\)이면 \(P\setminus Q\), \(Q\setminus P\), \(P\cup Q\in\mathfrak M\)이다.
:::

:::proof \(\mathfrak M\) is a \(\sigma\)-algebra
\(X\times Y\in\mathscr E\subset\mathfrak M\)이므로 \(Q\in\mathfrak M\)이면 \(Q^c=(X\times Y)\setminus Q\in\mathfrak M\)이다. \(P_i\in\mathfrak M\)이면 \(Q_n=P_1\cup\dots\cup P_n\in\mathfrak M\), \(Q_n\subset Q_{n+1}\), \(\bigcup P_i=\bigcup Q_n\in\mathfrak M\)이다. 즉 \(\mathfrak M\)은 \(\mathscr E\)를 포함하는 \(\sigma\)-algebra이므로 \(\mathscr S\times\mathscr T\subset\mathfrak M\)이다. ∎
:::

:::fix 교정
노트의 차집합 식 좌변은 \((A_1\times B_1)\setminus(A_1\times B_2)\)인데 \(\setminus(A_2\times B_2)\)이다. 또 \(P\cap Q\in\mathscr E\)의 이유를 "\(\mathscr E\subset\mathscr S\times\mathscr T\)"라고 했는데, rectangle에 대한 두 식에서 나온다.
:::
