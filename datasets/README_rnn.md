# RNN 챕터(A04) 데이터

| 파일 | 설명 | 출처/라이선스 |
|---|---|---|
| `rnn_synthetic_stock.csv` | 2012-01-02 부터 영업일 2,500행의 합성 일봉(Open/High/Low/Close/Volume/Change). 변동성 국면이 바뀌는 기하 브라운 운동 + 거래량 0 이상치 4행 | `rnn_make_stock.py`(시드 3)로 직접 생성한 합성 데이터. 실제 종목과 무관하며 제약 없이 사용 가능 |
| `rnn_make_stock.py` | 위 CSV 생성 스크립트 | 본 과정 자체 제작 |

교재의 `FinanceDataReader`(삼성전자 005930)는 외부 API 의존(네트워크 불안정, 데이터 제공처 약관 이슈) 때문에 사용하지 않는다.
IMDB(`labenv.load_imdb()`), MNIST(`labenv.load_mnist()`)는 Keras 내장 데이터로 Codespaces 에서 자동 다운로드된다.
