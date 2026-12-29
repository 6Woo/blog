---
title: "AWS 공동 책임 모델: 어디까지가 내 몫일까"
folder: "AWS 공부"
mood: smile
tags: [AWS, 보안, IAM]
date: 2026-12-29
---

"AWS 가 알아서 안전하게 해 주겠지" 는 절반만 맞아요. AWS 는 [공동 책임 모델](https://aws.amazon.com/compliance/shared-responsibility-model/)로 선을 그어 둬요. 한 장 그림은 [공동 책임 카드](/cs/aws-shared-responsibility/)에 있어요.

## 두 쪽의 몫

| AWS: 클라우드의 보안 | 사용자: 클라우드 안의 보안 |
|---|---|
| 시설, 하드웨어 | 데이터 |
| 네트워크 기반 | 권한(IAM) 설정 |
| 서비스를 돌리는 소프트웨어 | EC2 운영체제 패치, 보안 그룹 |

## 서비스에 따라 선이 움직여요

EC2 는 게스트 운영체제의 업데이트와 보안 패치까지 내가 해요. S3 나 DynamoDB 처럼 추상화된 서비스는 AWS 가 운영체제와 플랫폼까지 운영해요. ==그래도 데이터와 접근 권한은 끝까지 내 몫이에요.==

## 처음 확인할 것

1. S3 버킷이 의도 없이 공개돼 있지 않은지.
2. IAM 권한이 필요한 것보다 넓지 않은지. [IAM 공부 편](/posts/aws-01-account-iam/)을 참고해요.
3. 보안 그룹에 열어 둔 포트가 꼭 필요한지. [포트 번호](/posts/common-port-numbers/)를 함께 보면 읽기 쉬워요.
