:::def Financial derivatives
**financial derivative**(금융 파생상품)는 두 당사자가 미래의 **exercise time**(행사 시점)에 재화나 자산을 교환하는 계약이다. 행사 가치는 **underlying asset**(기초자산)의 가격에 따라 결정된다. 그래서 파생상품을 **contingent claims**라고도 한다.
:::

기초자산은 주식, 채권, 금리, 환율, 상품, 날씨 등 무엇이든 가능하다. 전형적으로는 금융시장에서 거래되는 기본적인 자산, 즉 주식, 외환 통화, 상품, 채권처럼 오픈 마켓에서 거래되며 실질적인 부의 소유권을 수반하는 자산을 뜻한다.

미래의 행사 시점에서 기초자산의 가치는 random하다. 그러므로 모든 파생상품은 **risk**와 **uncertainty**를 가진다. 미래가격을 알 수 없고 정확히 예측할 수도 없으므로 금융 자산의 투자수익률은 불확실하다.

:::def No arbitrage
파생상품의 이론적인 가격 결정은 **arbitrage(차익거래)는 존재하지 않는다**는 원칙을 기초로 한다. arbitrage란 둘 이상의 시장의 가격 차이를 이용해, 위험을 추가로 부담하지 않고 이익을 얻는 거래이다. 예를 들어 A은행이 5%로 대출해 주고 B은행이 저축에 6%를 준다면, A에서 빌려 B에 저축해 투자금 없이 이익을 얻을 수 있다.
:::

no-arbitrage를 가격 결정에 적용하려면 기초자산에 대한 **model**이 필요하다. model은 가능한 시장의 미래 행동을 생성하는 간단한 방법이며, 이를 통해 risk를 양적으로(quantitatively) 추측할 수 있다.

:::def Positions and forward contracts
파생상품 계약에는 **long position**(매입 포지션)을 가진 구매자와 **short position**(매도 포지션)을 가진 판매자가 있다. **forward contract**(선도 계약)는 미래의 정해진 시점에 기초자산을 정해진 가격으로 사거나 파는 계약이다. 장외시장에서 거래되고, 계약 당시에는 현금 교환이 없으며, 두 당사자는 계약을 이행할 의무를 가진다.

position의 **payoff function**(손익함수)은 만기에서의 교환의 화폐가치이다. 만기 \(T\)의 기초자산 가격이 \(S(T)\), 교환 가격이 \(K\)이면 long position의 payoff는 \(S(T)-K\)이다. 구매자가 \(S(T)\)의 가치를 \(K\)에 구입하기 때문이다.
:::

:::def Options
**option**은 소유자에게 의무가 아닌 행사할 권리를 주는 계약이다. 행사가 손해라면 소유자는 행사하지 않는다. 행사되는 시점을 **expiration date** 또는 **expiry**(만기)라 한다. 만기에만 행사할 수 있으면 **European option**, 어느 시점에도 행사할 수 있으면 **American option**이다. **call option**은 약정일에 **strike price**(행사가격)로 기초자산을 살 수 있는 권리를 준다. 만기가 \(T\)이고 기초자산 가격이 \(S(T)\)이면 European call의 payoff는

$$
(S(T)-K)^+=\max\{0,\,S(T)-K\}.
$$
:::
