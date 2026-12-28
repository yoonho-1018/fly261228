# cnn2_ 데이터 (심화 챕터 3: 합성곱 신경망 II)

이 챕터는 별도의 데이터 파일을 저장소에 추가하지 않는다.

| 실습 | 데이터 | 출처/비고 |
|---|---|---|
| A03-L01, A03-L03 | CIFAR-10 | `keras.datasets` 로 자동 다운로드 (Krizhevsky, 2009) |
| A03-L02 | CIFAR-10 의 고양이(3)/개(5) 이진 분류 | 교재의 dogs-vs-cats 대체 |
| A03-L04 | 시드 고정 합성 이미지 + Pascal VOC XML 문자열 | 코드에서 생성 (교재 roboflow cats_bb 대체) |
| A03-L05 | `sklearn.datasets.load_sample_image("china.jpg")` | scikit-learn 패키지에 포함. 원 출처 Flickr, 저자 Mykl Roventine, CC-BY 2.0 (교재 dog.jpg 대체) |
| A03-L03, L04 | ImageNet 사전학습 가중치 (VGG16, MobileNetV2) | `keras.applications` 가 Codespaces 에서 다운로드. 점검 모드(`LAB_SMOKE=1`)에서는 `weights=None` |
