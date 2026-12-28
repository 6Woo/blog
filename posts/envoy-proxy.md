---
title: "Envoy 프록시: 서비스 사이의 번거로운 통신을 대신하는 중간 대리인"
folder: "AWS 공부"
mood: smile
tags: [Envoy, 프록시, 서비스메시, AWS]
date: 2026-12-28
---

서비스가 서로를 부르기 시작하면 코드마다 같은 고민이 생겨요. 어느 서버로 보낼지, 실패하면 다시 보낼지, 얼마나 기다릴지, 통신을 암호화할지예요. 이 일을 서비스 코드 밖으로 빼낸 것이 **Envoy** 예요.

한 장 그림은 [Envoy 카드](/cs/envoy/)에 있어요.

## Envoy 는 무엇인가

[Envoy 공식 사이트](https://www.envoyproxy.io/)는 오픈소스 엣지 및 서비스 프록시라고 소개해요. 처음에 Lyft 에서 만들었고 C++ 로 되어 있으며, CNCF 졸업(graduated) 프로젝트예요.

프록시는 요청을 대신 받아 다시 보내는 중간 대리인이에요. 개념이 낯설면 [프록시와 리버스 프록시 카드](/cs/proxy-vs-reverse/)를 먼저 보면 좋아요.

## 맡는 일

| 일 | 뜻 |
|---|---|
| 로드 밸런싱 | 같은 일을 하는 서버 여러 대에 나눠 보내요 |
| 재시도 | 정한 조건에서 실패한 요청을 다시 보내요 |
| 타임아웃 | 정한 시간을 넘기면 끊어요 |
| TLS | 구간의 통신을 암호화해요 |
| 관측 | 지표, 로그, 추적 정보를 남겨요 |
| 상태 확인 | 응답이 이상한 서버를 대상에서 빼요 |

타임아웃은 기본값을 알아 두면 좋아요. [Envoy 타임아웃 문서](https://www.envoyproxy.io/docs/envoy/latest/faq/configuration/timeouts)를 보면 ==라우트 타임아웃의 기본값은 15초==예요. 오래 걸리는 스트리밍 응답은 설정을 바꾸지 않으면 15초에서 끊겨요. 재시도도 전체 타임아웃 안에서만 일어나요.

## 안에서 요청이 지나가는 길

[요청의 일생 문서](https://www.envoyproxy.io/docs/envoy/latest/intro/life_of_a_request)의 용어로 보면 이래요.

1. **리스너**: 정해 둔 IP 와 포트에서 연결을 받아요.
2. **필터 체인**: 받은 바이트를 해석해요. HTTP 라면 여기서 요청 단위가 돼요.
3. **라우트**: 도메인과 경로를 보고 어디로 보낼지 정해요.
4. **클러스터**: 같은 일을 하는 서버(엔드포인트) 묶음이에요.

## virtual_hosts 는 vhost 와 같은 생각이에요

서버 한 대에서 도메인마다 다른 사이트를 보여 주는 것을 가상 호스트(vhost)라고 해요. 웹 서버 nginx 의 `server` 블록이 그 예예요. Envoy 에도 같은 생각이 [`virtual_hosts`](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/http/http_routing) 로 들어 있어요. 요청의 호스트 이름을 보고 맞는 묶음을 고른 뒤, 그 안의 경로 규칙을 적용해요.

```yaml
virtual_hosts:
- name: shop
  domains: ["shop.example.com"]
  routes:
  - match: { prefix: "/" }
    route: { cluster: shop_service }
```

IP 하나에 도메인 여러 개를 얹고 이름으로 갈라 보내는 구조예요.

## AWS 에서는 어디서 만나나

- **ECS Service Connect**: 태스크마다 프록시 컨테이너가 사이드카로 함께 떠요. [AWS 컨테이너 블로그](https://aws.amazon.com/blogs/containers/migrating-from-aws-app-mesh-to-amazon-ecs-service-connect/)는 이 Service Connect 프록시가 AWS 가 관리하는 Envoy 라고 설명해요. 구성은 [ECS 문서](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html)에 있어요.
- **EKS + Istio**: Istio 는 데이터 플레인으로 Envoy 사이드카를 써요. [Istio 구조 문서](https://istio.io/latest/docs/ops/deployment/architecture/)에 있어요.
- **App Mesh**: Envoy 를 쓰던 AWS 서비스 메시예요. [AWS 문서](https://docs.aws.amazon.com/app-mesh/latest/userguide/what-is-app-mesh.html)의 안내대로 2026년 9월 30일에 지원이 끝났어요. 새로 시작한다면 선택지에서 빼야 해요.

## 언제 필요할까

서비스가 둘셋이고 호출이 단순하면 코드의 HTTP 클라이언트 설정으로도 충분해요. 서비스가 늘고, 언어가 섞이고, 재시도와 타임아웃 규칙을 한곳에서 맞춰야 할 때 프록시를 두는 값어치가 생겨요. 대신 지나는 단계가 하나 늘어서 문제를 볼 때 프록시 로그도 함께 봐야 해요.
