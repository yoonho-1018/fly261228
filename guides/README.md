# 실습 가이드 목차

| ID | 실습 | 시간 | 노트북 | 교재 출처 |
|---|---|---|---|---|
| [A00-L01](A00-L01.md) | 딥러닝 실습 환경 점검 | 10분 | `labs/ch00_orientation/A00-L01_env_check.ipynb` | 신규 실습 (교재에는 없음, 환경 준비용) |
| [A01-L01](A01-L01.md) | 단순 선형회귀 - 경사하강법에서 Keras Dense 까지 | 15분 | `labs/ch01_ann/A01-L01_simple_linear_regression.ipynb` | 심화 교재 Practice 1-1 (p.3-6) |
| [A01-L02](A01-L02.md) | 다중 선형회귀 - Auto MPG 연비 예측 | 25분 | `labs/ch01_ann/A01-L02_multiple_regression_mpg.ipynb` | 심화 교재 Practice 1-2 (p.7-14) |
| [A01-L03](A01-L03.md) | 이진 분류 - 피마 인디언 당뇨병 예측 | 25분 | `labs/ch01_ann/A01-L03_binary_classification_diabetes.ipynb` | 심화 교재 Practice 1-3 (p.15-21) |
| [A01-L04](A01-L04.md) | 이진 분류 평가 - EarlyStopping 과 혼동 행렬 | 20분 | `labs/ch01_ann/A01-L04_early_stopping_metrics.ipynb` | 심화 교재 Practice 1-4 (p.22-24) |
| [A01-L05](A01-L05.md) | 다중 분류 - 펭귄 종 분류 | 25분 | `labs/ch01_ann/A01-L05_multiclass_penguins.ipynb` | 심화 교재 Practice 1-5 (p.25-34) |
| [A01-L06](A01-L06.md) | 이미지 다중 분류 - Fashion-MNIST 를 Dense 로 | 25분 | `labs/ch01_ann/A01-L06_fashion_mnist_dense.ipynb` | 심화 교재 Practice 1-6 (p.35-41) |
| [A02-L01](A02-L01.md) | 합성곱·풀링 연산과 출력 크기/파라미터 수 계산 | 25분 | `labs/ch02_cnn_basic/A02-L01_conv_basics.ipynb` | 심화 교재 Ch.2 1. 합성곱 신경망 개요 (p.44); 심화 교재 Practice 1-1 모델 구조 (p.47-48, 파라미터 수 검증) |
| [A02-L02](A02-L02.md) | 흑백 이미지 분류 — Fashion-MNIST CNN 과 과대적합 관찰 | 30분 | `labs/ch02_cnn_basic/A02-L02_fashion_cnn.ipynb` | 심화 교재 Practice 1-1 흑백 이미지의 분류 (p.45-49) |
| [A02-L03](A02-L03.md) | 드롭아웃으로 과대적합 줄이기 + 정수 레이블(sparse) 학습 | 30분 | `labs/ch02_cnn_basic/A02-L03_dropout_sparse.ipynb` | 심화 교재 Practice 1-2 드롭아웃 (p.50-53); 심화 교재 Practice 1-3 다중분류 (p.54-55) |
| [A02-L04](A02-L04.md) | 컬러 이미지 분류 — CIFAR-10 CNN | 35분 | `labs/ch02_cnn_basic/A02-L04_cifar10_cnn.ipynb` | 심화 교재 Practice 1-4 컬러 이미지의 분류 (p.56-61) |
| [A02-L05](A02-L05.md) | ModelCheckpoint 콜백으로 최적 가중치 저장·복원 | 20분 | `labs/ch02_cnn_basic/A02-L05_checkpoint.ipynb` | 심화 교재 Practice 1-5 콜백함수 적용 (p.62-63) |
| [A03-L01](A03-L01.md) | 배치 정규화 CNN 만들기와 학습/추론 동작 차이 | 15분 | `labs/ch03_cnn_advanced/A03-L01_batch_norm.ipynb` | 심화 교재 Practice 1-6 배치 정규화 (p.64-66) |
| [A03-L02](A03-L02.md) | 데이터 증강 레이어와 모델 저장/복원 | 15분 | `labs/ch03_cnn_advanced/A03-L02_augmentation.ipynb` | 심화 교재 Practice 1-7 데이터 증강 (p.67-70) |
| [A03-L03](A03-L03.md) | 전이학습 - 특성 추출과 미세 조정 | 15분 | `labs/ch03_cnn_advanced/A03-L03_transfer_learning.ipynb` | 심화 교재 Practice 1-8 전이학습 (p.71-73) |
| [A03-L04](A03-L04.md) | 바운딩 박스 근사 - 전이학습 회귀 모델 | 15분 | `labs/ch03_cnn_advanced/A03-L04_bounding_box.ipynb` | 심화 교재 Practice 1-9 바운딩 박스 근사 (p.74-80) |
| [A03-L05](A03-L05.md) | 이미지 전처리 - 패딩, 자르기, 리사이즈 | 10분 | `labs/ch03_cnn_advanced/A03-L05_image_preprocessing.ipynb` | 심화 교재 Practice 1-10 이미지 전처리 (p.81-84) |
| [A04-L01](A04-L01.md) | 주가 시계열 준비 — 이상치 · 시간순 분할 · 정규화 · 윈도우 | 20분 | `labs/ch04_rnn/A04-L01_stock_windows.ipynb` | 심화 교재 Practice 1-1 주가 예측 모델 — 데이터 준비·시각화·특성 추가·이상치 처리·정규화·시퀀스 변환·분할 (p.89-92) |
| [A04-L02](A04-L02.md) | LSTM 주가 예측 — 단층/다층 LSTM · 기준선 · MAPE | 25분 | `labs/ch04_rnn/A04-L02_lstm_stock.ipynb` | 심화 교재 Practice 1-1 주가 예측 모델 — 모델 만들기·학습·학습 곡선·평가·MAPE (p.93-96); 심화 교재 Practice 1-2 멀티레이어 LSTM — 모델 만들기·Huber 학습·예측·MAPE 비교 (p.97-99) |
| [A04-L03](A04-L03.md) | RNN 으로 MNIST 이미지 분류 | 15분 | `labs/ch04_rnn/A04-L03_mnist_rnn.ipynb` | 심화 교재 Practice 1-3 RNN으로 이미지 분류 (p.100-103) |
| [A04-L04](A04-L04.md) | 텍스트 전처리 — 토큰화 · 패딩 · 원-핫 · 임베딩 | 12분 | `labs/ch04_rnn/A04-L04_text_preprocessing.ipynb` | 심화 교재 Practice 1-4 텍스트 전처리 — 토큰화·시퀀스 변환·패딩·인코딩·임베딩 레이어 (p.104-105) |
| [A04-L05](A04-L05.md) | IMDB 영화 리뷰 감성 분류 (Embedding + LSTM) | 18분 | `labs/ch04_rnn/A04-L05_imdb_lstm.ipynb` | 심화 교재 Practice 1-5 IMDB의 긍정/부정 분류 — 데이터 확인·문장 복원·시퀀스·모델·콜백·예측·평가·새 리뷰 (p.106-113) |
| [A05-L01](A05-L01.md) | Keras 모델 구성 3가지 방법 | 15분 | `labs/ch05_tensorflow/A05-L01_three_ways.ipynb` | 심화 교재 Practice 1-1 (p.117-119); 심화 교재 Practice 1-3 (p.126) |
| [A05-L02](A05-L02.md) | 함수형 API: 다중 입력·다중 출력 | 10분 | `labs/ch05_tensorflow/A05-L02_multi_io.ipynb` | 심화 교재 Practice 1-2 (p.120-125) |
| [A05-L03](A05-L03.md) | 유용한 레이어와 모델 저장(.keras) | 10분 | `labs/ch05_tensorflow/A05-L03_layers_and_saving.ipynb` | 심화 교재 Practice 1-4 (p.127-128) |
| [A05-L04](A05-L04.md) | 오토인코더(서브클래싱): 재구성 | 10분 | `labs/ch05_tensorflow/A05-L04_autoencoder.ipynb` | 심화 교재 Practice 2-1 (p.130-132) |
| [A05-L05](A05-L05.md) | 합성곱 오토인코더로 노이즈 제거 | 15분 | `labs/ch05_tensorflow/A05-L05_denoising.ipynb` | 심화 교재 Practice 2-2 (p.133-135) |
| [A05-L06](A05-L06.md) | GradientTape 자동 미분과 단순 선형회귀 | 10분 | `labs/ch05_tensorflow/A05-L06_gradienttape_linear.ipynb` | 심화 교재 Practice 3-1 (p.137-140) |
| [A05-L07](A05-L07.md) | GradientTape 다중 클래스 분류 | 10분 | `labs/ch05_tensorflow/A05-L07_gradienttape_softmax.ipynb` | 심화 교재 Practice 3-2 (p.141-143) |
| [A05-L08](A05-L08.md) | MNIST 사용자 정의 학습 루프 | 15분 | `labs/ch05_tensorflow/A05-L08_mnist_custom_loop.ipynb` | 심화 교재 Practice 3-3 (p.144-146) |
| [A06-L01](A06-L01.md) | 미니 캡스톤 - 모델 개선·검증·저장 | 30분 | `labs/ch06_wrapup/A06-L01_capstone.ipynb` | 심화 교재 전체 종합 (Ch.1–4: 이미지 분류, 드롭아웃, 모델 저장) |

총 31개 실습 / 570분
