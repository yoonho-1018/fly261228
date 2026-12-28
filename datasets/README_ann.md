# 심화 Ch.1 (ANN) 데이터셋 출처

| 파일 | 출처 | 비고 |
|---|---|---|
| `ann_auto_mpg.csv` | https://github.com/mwaskom/seaborn-data (`mpg.csv`, UCI Auto MPG 원본) | 교재 `auto-mpg.csv` 대체. 컬럼명을 교재와 맞춤(`model year`, `car name`), `origin` 을 1/2/3(usa/europe/japan)으로 변환. horsepower 결측 6건은 NaN(교재의 `na_values="?"` 결과와 동일). 398행 |
| `ann_diabetes.csv` | https://github.com/jbrownlee/Datasets (`pima-indians-diabetes.data.csv`, Pima Indians Diabetes, NIDDK/UCI) | 원본에 헤더가 없어 교재 컬럼명(Pregnancies … Outcome)을 붙여 저장. 768행 |
| `ann_penguins.csv` | https://github.com/mwaskom/seaborn-data (`penguins.csv`, Palmer Penguins; Horst, Hill, Gorman 2020, CC0) | 344행, sex 결측 11건 |

모두 공개 교육용 데이터이며 학습/실습 목적으로만 사용한다.
