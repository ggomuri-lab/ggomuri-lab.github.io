---
id: point-in-time-revenue
project: financial_data
title: SEC 매출의 과거 시점 조회
date: 2026-12-28
updated: 2026-12-29
stage: 구현·문서화
verification: 확보한 범위의 SEC 매출만
public: yes
---
과거 시점의 판단을 다시 계산하려면 그때 공개돼 있던 값만 써야 한다.

저장 시각을 발표 시각으로 쓰지 않았다. 과거 자료를 한꺼번에 채우면 저장 시각은 채운 날이 되기 때문이다. SEC 매출은 접수 시각으로 `usable_from`을 정하고, 접수 시각이 없거나 장 마감 후 접수면 다음 날로 본다.

```sql
select value
from revenue
where company = ? and period = ? and usable_from <= ?
order by usable_from desc
limit 1;
```

| 데이터 | 과거 시점 조회 | 이유 |
|---|---|---|
| SEC 매출 | 가능(확보 범위) | 접수 시각이 있다 |
| 거시 지표 | 불가 | 발표일과 빈티지가 없다 |
| 가격 | 확인 안 함 | 조정 가격에 이후의 분할·배당이 반영된다 |
| 종목 구성 | 불가 | 현재 상태만 있다 |

상장폐지 종목이 빠져 있어 생존 편향이 있다. 이 자료로 시장 전체 백테스트를 하지는 않는다.
