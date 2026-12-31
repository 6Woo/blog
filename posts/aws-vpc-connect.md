---
title: "AWS 에서 서로 통신하기: VPC 피어링, Transit Gateway, PrivateLink, Istio"
folder: "AWS 공부"
mood: smile
tags: [AWS, VPC, TransitGateway, PrivateLink, Istio]
date: 2026-12-31
---

VPC 를 여러 개 만들면 곧 "저쪽 서버를 어떻게 부르지" 라는 문제가 생겨요. 이름이 자주 같이 나오는 VPC 피어링, Transit Gateway, PrivateLink, Istio 를 같은 기준으로 비교해요.

한 장 그림은 [AWS 통신 4가지 카드](/cs/aws-vpc-connect/)에 있어요.

## 문제: 네 가지는 같은 층의 선택지가 아니에요

VPC 는 AWS 안의 분리된 내 네트워크예요. 처음이라면 [VPC 글](/posts/aws-03-vpc/)을 먼저 보면 좋아요.

| 이름 | 잇는 것 | 층 |
|---|---|---|
| VPC 피어링 | VPC 와 VPC | 네트워크 |
| Transit Gateway | 여러 VPC 와 사내망 | 네트워크 |
| PrivateLink | 사용하는 쪽과 서비스 하나 | 네트워크 |
| Istio | 서비스와 서비스의 호출 | 애플리케이션 |

앞의 셋은 길을 만들어요. ==Istio 는 이미 있는 길 위에서 호출을 다뤄요.== 그리고 Istio 는 AWS 서비스가 아니에요.

## 수치: 연결이 늘어나는 속도

VPC 를 전부 서로 통신하게 하려면 피어링은 두 개마다 하나씩 필요해요. 개수는 n(n-1)/2 예요. 표의 TGW 는 Transit Gateway 에 붙이는 연결 수예요.

| VPC 수 | 피어링 | TGW |
|---|---|---|
| 3 | 3 | 3 |
| 10 | 45 | 10 |
| 50 | 1225 | 50 |

[피어링 한도 문서](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-connection-quotas.html)를 보면 VPC 하나의 활성 피어링은 ==기본 50개, 늘려도 125개==예요. Transit Gateway 는 [한도 문서](https://docs.aws.amazon.com/vpc/latest/tgw/transit-gateway-quotas.html) 기준으로 하나에 기본 5,000개까지 연결하고, 더 늘려 달라고 요청할 수 있어요.

## 원인: 피어링은 건너서 가지 못해요

A 와 B, A 와 C 를 피어링해도 B 는 A 를 거쳐 C 에 갈 수 없어요. [피어링 기본 문서](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-basics.html)는 전이적 피어링을 지원하지 않는다고 적어요. 주소 범위(CIDR)가 겹치는 VPC 끼리는 만들 수도 없어요. 계정이 달라도, 리전이 달라도 연결은 돼요.

## 해결: 목적에 따라 고르기

### VPC 피어링: 몇 개를 바로 잇기

[만드는 요금은 없어요](https://docs.aws.amazon.com/vpc/latest/peering/what-is-vpc-peering.html). 같은 가용 영역 안의 전송은 무료이고, 같은 리전의 다른 영역으로 넘어가면 [보내는 쪽과 받는 쪽에 각각 GB 당 0.01달러](https://aws.amazon.com/vpc/pricing/)가 붙어요.

### Transit Gateway: 허브 하나에 모으기

[Transit Gateway](https://docs.aws.amazon.com/vpc/latest/tgw/what-is-transit-gateway.html)는 가운데 라우터예요. VPC, VPN 같은 연결(attachment)을 붙이고, 라우트 테이블로 누가 누구에게 갈 수 있는지 나눠요. 요금은 연결마다 시간 요금과 처리한 데이터 양이에요.

여기서도 주소가 겹치면 [경로가 전달되지 않아요](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html). IPv4 는 [1:1 NAT 로 주소를 바꿔 주는 기능](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-nat.html)으로 풀 수 있어요. 다만 [NAT 요금이 따로 붙어요](https://aws.amazon.com/transit-gateway/pricing/).

### PrivateLink: 서비스 하나만 열기

네트워크 전체가 아니라 서비스 하나를 보여 줘요. 제공하는 쪽은 [Network Load Balancer 를 앞에 두고](https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-share-your-services.html) 엔드포인트 서비스를 만들고, 쓰는 쪽은 자기 VPC 에 인터페이스 엔드포인트를 만들어요. [연결은 쓰는 쪽에서만 시작할 수 있고, 두 VPC 의 주소가 겹쳐도 돼요](https://docs.aws.amazon.com/whitepapers/latest/building-scalable-secure-multi-vpc-network-infrastructure/aws-privatelink.html). 로드 밸런서 없이 자원 하나를 여는 [리소스 엔드포인트](https://docs.aws.amazon.com/vpc/latest/privatelink/concepts.html)도 있어요.

### Istio: 호출을 관리하는 서비스 메시

[Istio](https://istio.io/latest/docs/overview/what-is-istio/)는 오픈소스 서비스 메시예요. 서비스 사이를 mTLS 로 암호화하고, 어디로 얼마나 보낼지 정하고, 지표를 남겨요. 컨트롤 플레인은 쿠버네티스에서 돌고 VM 도 사이드카 방식으로 메시에 넣을 수 있어요. [여러 클라우드와 온프레미스](https://istio.io/latest/about/service-mesh/)에서 쓸 수 있어요.

데이터를 실제로 나르는 [주된 방식](https://istio.io/latest/docs/overview/dataplane-modes/)은 두 가지예요.

- **사이드카**: 앱 옆에 [Envoy 프록시](/cs/envoy/)를 하나씩 붙여요.
- **앰비언트**: 노드마다 ztunnel 을 두고, HTTP 수준 기능이 필요할 때 waypoint 프록시를 더해요.

Istio 를 깔아도 네트워크가 끊긴 곳은 이어지지 않아요. 클러스터가 서로 다른 네트워크에 있으면 [east-west 게이트웨이](https://istio.io/latest/docs/setup/install/multicluster/multi-primary_multi-network/)를 두고, 그 게이트웨이에는 상대가 닿을 수 있어야 해요.

AWS 의 서비스 메시였던 App Mesh 는 [지원 종료일이 2026년 9월 30일](https://docs.aws.amazon.com/app-mesh/latest/userguide/what-is-app-mesh.html)이었어요.

## 결과: 구성별 시간 요금 예시

한 달을 730시간으로 잡고 AWS 요금 페이지의 예시 단가로 계산했어요. 단가는 리전마다 다르니 실제 리전의 표를 확인해야 해요.

| 구성 | 계산 | 월 시간 요금 | 데이터 1GB 당 |
|---|---|---|---|
| 피어링 45개 | 만드는 요금 없음 | 생성 요금 0달러 | 같은 영역 0, 영역 간 양쪽 0.01달러씩 |
| [Transit Gateway](https://aws.amazon.com/transit-gateway/pricing/), VPC 10개 | 10 x 0.05달러 x 730 | 365달러 | 0.02달러 |
| [PrivateLink](https://aws.amazon.com/privatelink/pricing/) 엔드포인트 1개, 영역 2곳 | 2 x 0.01달러 x 730 | 14.60달러 | 0.01달러 |

PrivateLink 를 제공하는 쪽의 Network Load Balancer 요금은 따로예요. 세 줄은 잇는 범위가 달라서 싼 순서가 곧 정답은 아니에요. Istio 는 따로 내는 사용료가 없는 대신 프록시가 쓰는 CPU 와 메모리를 내가 감당해요.

## 정리

| 상황 | 고를 것 |
|---|---|
| VPC 두세 개를 그냥 잇기 | VPC 피어링 |
| VPC 가 많거나 사내망까지 연결 | Transit Gateway |
| 다른 팀이나 회사에 서비스 하나만 열기 | PrivateLink |
| 서비스 호출의 암호화, 재시도, 트래픽 조절 | Istio |

먼저 길(네트워크)이 필요한지, 길 위의 규칙(메시)이 필요한지부터 나누면 헷갈리지 않아요.
