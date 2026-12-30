---
id: tests-touching-live-db
project: financial_data
title: 테스트가 운영 DB를 쓰기 모드로 열고 있었다
date: 2026-12-28
updated: 2026-12-29
stage: 수정 완료
verification: 수정 후 쓰기 접속 0건
public: yes
---
원본 폴더를 읽기 전용으로 막고 테스트를 돌렸더니 테스트 하나가 운영 DB를 쓰기 모드로 열려고 했다. 그 테스트는 운영 DB에 있는 종목 ID에 의존하고 있었다.

```python
if event == "sqlite3.connect" and "mode=ro" not in str(args[0]):
    raise PermissionError("write access to the live database")
```

테스트가 임시 DB에 필요한 행을 직접 만들도록 바꿨다. 이후 감사에서 운영 DB 쓰기 접속은 0건이었다. 과거 실행이 데이터를 바꿨는지는 확인할 기록이 없다.
