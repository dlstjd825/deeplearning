# Original LeNet-5와 Modern LeNet-5 비교

## 1. 연구 개요

본 연구에서는 Yann LeCun 등이 1998년에 제안한 LeNet-5의 원본 아키텍처를 재구현하고, 현대적인 딥러닝 기법을 적용한 Modern LeNet-5와 비교하였다.

두 모델의 전체적인 네트워크 구조를 동일하게 유지하면서 활성화 함수, 풀링 방식, 합성곱 계층의 연결 방식, 출력층을 변경하였다. 이후 MNIST 데이터셋을 이용하여 분류 정확도, 손실, 학습 속도 및 파라미터 수를 비교하였다.

## 2. 연구 배경 및 목적

LeNet-5는 손글씨 숫자 인식을 목적으로 개발된 초기 합성곱 신경망(Convolutional Neural Network, CNN) 중 하나이다. 합성곱 계층과 다운샘플링 계층을 반복적으로 배치하여 이미지의 공간적 특징을 추출하고, 이를 바탕으로 분류를 수행한다.

그러나 Original LeNet-5에는 현대적인 CNN에서 일반적으로 사용하지 않는 여러 연산 방식이 존재한다. 대표적으로 Scaled Tanh, 학습 가능한 Subsampling, Partial Connection, Euclidean RBF 등이 있다.

본 연구의 목적은 다음과 같다.

- 원본 논문을 기반으로 LeNet-5의 아키텍처를 재구현한다.
- 기존 연산 방식을 현대적인 딥러닝 연산 방식으로 대체한다.
- 동일한 학습 조건에서 두 모델의 분류 성능을 비교한다.
- 모델의 구조적 변화가 연산 효율에 미치는 영향을 분석한다.

## 3. 모델 아키텍쳐
### 3.1. Original LeNet-5
Model: "modern_lenet"
┏━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━┓<br>
┃ Layer (type)     ┃ Output Shape     ┃   Param # ┃<br>
┡━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━┩<br>
│ input_layer      │ (None, 32, 32, 1)│         0 │<br>
│ conv2d           │ (None, 28, 28, 6)│       156 │<br>
│ max_pooling2d    │ (None, 14, 14, 6)│         0 │<br>
│ conv2d_1         │ (None, 10, 10,16)│     2,416 │<br>
│ max_pooling2d_1  │ (None, 5, 5, 16) │         0 │<br>
│ conv2d_2         │ (None, 1, 1, 120)│    48,120 │<br>
│ flatten          │ (None, 120)      │         0 │<br>
│ dense            │ (None, 84)       │    10,164 │<br>
│ dense_1          │ (None, 10)       │       850 │<br>
└──────────────────┴──────────────────┴───────────┘<br>
 Total params: 61,706<br>
 Trainable params: 61,706<br>
 Non-trainable params: 0<br>