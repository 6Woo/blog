---
title: "AWS 공부 8편: CloudFront, 콘텐츠를 사용자 가까이에"
folder: "AWS 공부"
date: 2026-12-17
mood: fight
tags: [AWS]
---

연재: AWS 기초부터 SAA 까지 8편 / 이전 편: [7편 Route 53](/posts/aws-07-route53/) / 다음 편: 9편 데이터베이스(예정) / 시험 연결: SAA-C03 도메인3(고성능, 24%), 도메인1(안전한 아키텍처, 30%)

서버는 서울에 있는데 멀리 있는 손님은 매번 서울까지 와야 할까요? S3 버킷 주소를 그대로 알려 줘도 될까요? 8편은 이 두 질문을 CloudFront 로 풀어 봤어요. 2026-12-17 에 CloudFront 개발자 안내서, Route 53 개발자 안내서, SAA-C03 시험 가이드를 하나씩 열어 문장을 대조했고, 연 페이지는 글 끝에 모아 뒀어요. 할당량과 요금은 바뀌는 값이라 숫자를 옮기지 않고 해당 문서 링크만 걸었어요.

## 문제: 원본은 한 곳에 있고 손님은 여기저기에 있다

[5편](/posts/aws-05-storage/)의 S3 버킷도, [6편](/posts/aws-06-elb-autoscaling/)의 로드밸런서도 리전 한 곳에 있어요. [7편](/posts/aws-07-route53/)에서 도메인까지 붙였지만 세 가지가 남아요.

1. 멀리 있는 사용자는 요청할 때마다 그 리전까지 다녀와야 해요.
2. 로고 이미지처럼 누구에게나 똑같은 파일인데도 원본 서버가 매번 다시 내줘요.
3. S3 버킷을 그대로 공개하면 누구나 버킷 주소로 바로 들어와요.

CDN(콘텐츠 전송 네트워크)은 사용자와 가까운 곳에 사본을 두고 거기서 대신 답하는 방식이에요. AWS 의 CDN 이 CloudFront 예요. 1번과 2번은 엣지 로케이션의 캐시로, 3번은 OAC 로 풀어요.

## 부품 세 개: 엣지 로케이션, 배포, 오리진

[CloudFront 소개 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html)에 나오는 이름부터 맞춰 둘게요.

- **엣지 로케이션**: 세계 곳곳의 데이터 센터에 있는 서버 묶음이고, 파일의 사본을 캐시해요. POP(point of presence)라고도 불러요. [2편](/posts/aws-02-region-az/)에서 리전 밖 거점으로 소개했던 곳이에요.
- **오리진**: 파일의 원본이 있는 곳이에요. S3 버킷이나 HTTP 서버가 여기에 해당해요.
- **배포(distribution)**: 어느 오리진에서 가져와 어떻게 전달할지 적은 설정 묶음이에요. 만들면 CloudFront 가 `d111111abcdef8.cloudfront.net` 같은 도메인 이름을 하나 줘요.

배포를 만들면 CloudFront 는 그 설정을 모든 엣지 로케이션에 보내요. 이때 가는 것은 설정이고 콘텐츠가 아니에요. 콘텐츠는 누군가 요청했을 때 비로소 엣지에 쌓여요.

## 요청 한 번이 지나가는 길

[전달 과정 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html)의 순서를 그림으로 옮기면 이래요.

```
사용자
   |  DNS 가 지연이 가장 낮은 엣지 로케이션으로 안내
엣지 로케이션 (POP)
   |-- 캐시에 있음: 바로 응답
   |-- 캐시에 없음
          |
       리전 엣지 캐시 (POP 보다 큰 캐시)
          |-- 여기에도 없음
                 |
              오리진 (S3 버킷, ALB 등)
```

1. 사용자가 이미지나 HTML 파일을 요청해요.
2. DNS 가 그 요청을 가장 잘 처리할 엣지 로케이션으로 보내요. 보통 지연 시간 기준으로 가장 가까운 곳이에요.
3. 엣지 캐시에 파일이 있으면 바로 돌려줘요. 없으면 오리진에서 가져오고, 첫 바이트가 도착하는 대로 사용자에게 넘기면서 다음 요청을 위해 캐시에 넣어요.

엣지 로케이션과 오리진 사이에는 리전 엣지 캐시가 있어요. 개별 POP 보다 캐시가 커서, 인기가 식어 POP 에서 밀려난 파일도 더 오래 남아요. POP 에 없으면 보통 가까운 리전 엣지 캐시를 먼저 보고, 거기에도 없을 때 오리진까지 가요.

## 오리진: S3 와 ALB

오리진으로 쓸 수 있는 종류는 [오리진 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistS3AndCustomOrigins.html)에 정리돼 있어요. 이 글은 연재에서 이미 만든 두 가지만 봐요.

| 오리진 | 주로 담는 것 | 알아 둘 점 |
|---|---|---|
| S3 버킷 | 이미지, CSS, JS 같은 정적 파일 | OAC 로 버킷을 CloudFront 전용으로 만들 수 있음 |
| 정적 웹 사이트 엔드포인트로 설정한 S3 버킷 | S3 의 리디렉션, 오류 문서 기능을 쓰는 사이트 | 사용자 지정 오리진으로 취급돼서 OAC 를 쓸 수 없음 |
| ALB | 서버가 만들어 주는 응답 | 인터넷 경계 ALB 는 직접 접근을 따로 막아야 함. 내부 ALB 는 VPC 오리진으로 연결 |

배포 하나에 오리진을 여러 개 둘 수 있고, 어떤 경로의 요청을 어느 오리진으로 보낼지는 캐시 동작(cache behavior)에서 경로 패턴으로 정해요. 뷰어 프로토콜 정책과 TTL 도 캐시 동작마다 따로 정해요.

## 캐시와 TTL: 엣지에 얼마나 둘까

캐시가 처음이라면 [CS 면접 입문: 주소창에 URL 을 치면 일어나는 일](/posts/cs-interview-http-request-journey/)의 캐시 단계를 먼저 보면 편해요. 거기서 말한 공유 캐시가 CloudFront 의 엣지예요.

엣지가 파일을 들고 있는 시간은 두 곳에서 정해요([만료 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html)).

- **CloudFront 쪽**: 캐시 동작의 최소 TTL, 기본 TTL, 최대 TTL 이에요. 문서는 캐시 정책으로 관리하기를 권하고, 캐시 정책을 쓰지 않을 때의 기본 TTL 은 24시간이에요.
- **오리진 쪽**: 응답에 붙이는 `Cache-Control: max-age`, `s-maxage` 지시어나 `Expires` 헤더예요.

최소 TTL 이 0일 때 둘이 만나는 방식이에요.

| 오리진이 보낸 헤더 | CloudFront 가 캐시하는 시간 | 브라우저가 캐시하는 시간 |
|---|---|---|
| `max-age` 만 | `max-age` 와 최대 TTL 중 작은 값 | `max-age` |
| `max-age` 와 `s-maxage` | `s-maxage` 와 최대 TTL 중 작은 값 | `max-age` |
| 둘 다 없음 | 기본 TTL | 브라우저마다 다름 |
| `no-cache`, `no-store`, `private` | 헤더를 따름 | 헤더를 따름 |

브라우저와 엣지의 시간을 다르게 주고 싶으면 `max-age` 와 `s-maxage` 를 같이 쓰면 돼요. 최소 TTL 을 0보다 크게 잡으면 계산이 달라지니 그때는 만료 문서의 표 전체를 확인해 주세요.

함정 네 가지예요.

- 만료됐다고 파일을 무조건 다시 받지는 않아요. CloudFront 가 오리진에 최신인지 물어보고, 그대로면 오리진이 `304 Not Modified` 로, 바뀌었으면 `200 OK` 와 새 파일로 답해요.
- 자주 요청되지 않는 파일은 만료 전에도 엣지에서 밀려날 수 있어요.
- TTL 설정이나 헤더를 바꿔도 이미 캐시된 파일은 저장될 때 계산한 시간을 그대로 가져요.
- 사용자가 요청에 `Cache-Control` 헤더를 넣어도 CloudFront 는 무시해요. 브라우저에서 강력 새로 고침을 해도 그 헤더 때문에 엣지가 캐시를 건너뛰지는 않아요. 캐시에 없으면 평소처럼 오리진에 가요.

## 무효화: 만료 전에 지우기

TTL 이 남았는데 파일을 바꿔야 할 때 쓰는 방법은 두 가지예요([무효화 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html)).

- **무효화(invalidation)**: 엣지 캐시에서 그 파일을 지워요. 다음 요청이 오면 CloudFront 가 오리진에서 새로 가져와요.
- **버전이 들어간 파일 이름**: `logo.png` 를 덮어쓰지 않고 `logo_v2.png` 처럼 다른 이름으로 올린 뒤 링크를 바꿔요.

파일을 자주 바꾼다면 문서는 버전 이름을 권해요. 무효화는 엣지만 비우기 때문에 사용자의 브라우저나 회사 프록시에 남은 옛 파일은 만료될 때까지 계속 보일 수 있어요. 이름이 바뀌면 그런 캐시와 상관없이 새 파일을 받아요. 되돌리기도 쉽고 무효화 요금도 들지 않아요.

무효화 경로를 적는 규칙은 [경로 지정 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/invalidation-specifying-objects.html)에 있어요.

- 경로는 배포 기준이에요. `/images/image2.jpg` 처럼 적어요.
- 대소문자를 구분해요.
- 와일드카드 `*` 는 경로 맨 끝에만 쓸 수 있어요. `/images/*` 는 그 디렉터리 아래 전부, `/*` 는 배포 전체예요.

무효화 한도와 요금은 [할당량 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html)와 [무효화 요금 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PayingForInvalidation.html)에서 확인해 주세요.

## HTTPS: 인증서는 us-east-1 에서

사용자와 CloudFront 사이의 프로토콜은 캐시 동작의 뷰어 프로토콜 정책으로 정해요([뷰어 HTTPS 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-https-viewers-to-cloudfront.html)).

| 정책 | HTTP 로 온 요청 |
|---|---|
| HTTP 와 HTTPS 모두 허용 | 그대로 처리 |
| HTTP 를 HTTPS 로 리디렉션 | GET, HEAD 는 301, 그 밖의 메서드는 307 과 함께 HTTPS 주소로 다시 보냄 |
| HTTPS 만 | 403 을 돌려주고 파일은 주지 않음 |

`cloudfront.net` 으로 끝나는 기본 도메인만 쓴다면 인증서는 CloudFront 가 제공해요. 내 도메인을 쓰려면 배포에 대체 도메인 이름(alternate domain name)을 추가하고 인증서를 붙여야 해요. [인증서 요구 사항 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cnames-and-https-requirements.html)와 [대체 도메인 이름 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/CNAMEs.html)에서 확인한 조건이에요.

- 사용자와 CloudFront 사이에 ACM 인증서를 쓰려면 인증서를 **미국 동부(버지니아 북부) 리전, us-east-1** 에서 요청하거나 가져와야 해요. 오리진이 서울 리전에 있어도 마찬가지예요.
- 인증서가 대체 도메인 이름을 포함해야 해요. `*.example.com` 인증서는 `www.example.com` 을 덮지만 `example.com` 자체는 덮지 못해요. 루트 도메인을 쓰려면 인증서에 `example.com` 도 넣어요.
- 배포 하나에는 인증서를 한 번에 하나만 붙일 수 있어요.
- CloudFront 와 ALB 오리진 사이에 쓰는 인증서는 리전 제한이 없어요. ALB 에 붙이는 인증서이니 ALB 와 같은 리전의 ACM 에서 받아요(이 부분은 ACM 과 ELB 쪽 문서 몫이라 이 글에서는 확인하지 않았어요).

서울에 ALB 를 두고 CloudFront 를 앞에 세운 뒤 ALB 와 CloudFront 사이도 HTTPS 로 잇는다면 인증서가 서울과 us-east-1 에 하나씩 필요해요. 시험과 실습에서 자주 걸리는 지점이에요.

## OAC: S3 버킷은 CloudFront 만 읽게

CloudFront 를 앞에 둬도 버킷이 공개돼 있으면 버킷 주소로 직접 들어오는 길이 그대로 남아요. OAC(origin access control)는 CloudFront 가 S3 에 보내는 요청에 서명을 붙이고, 버킷은 그 배포에서 온 요청만 받게 하는 방법이에요([S3 오리진 접근 제한 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html)).

설정은 두 군데예요. 배포의 S3 오리진에 OAC 를 연결하고, 버킷 정책에 이런 문장을 넣어요. 문서의 읽기 전용 예시를 줄인 것이에요.

```json
{
  "Effect": "Allow",
  "Principal": { "Service": "cloudfront.amazonaws.com" },
  "Action": "s3:GetObject",
  "Resource": "arn:aws:s3:::버킷이름/*",
  "Condition": {
    "StringEquals": {
      "AWS:SourceArn": "arn:aws:cloudfront::계정ID:distribution/배포ID"
    }
  }
}
```

허용 대상은 CloudFront 서비스이고, 조건으로 내 배포 하나만 골라요. Principal 이 붙는 리소스 기반 정책이고, 읽는 법은 [1편](/posts/aws-01-account-iam/)에 있어요.

- 예전 방식인 OAI(origin access identity)는 문서에 레거시로 적혀 있고, AWS 는 OAC 를 권해요. OAC 는 모든 리전의 버킷, SSE-KMS 로 암호화한 객체, PUT 과 DELETE 요청을 지원해요.
- OAC 는 일반 S3 버킷 오리진에만 붙어요. 정적 웹 사이트 엔드포인트로 설정한 버킷에는 쓸 수 없어요.
- 버킷의 Object Ownership 은 Bucket owner enforced 로 두는 게 기본이에요. 5편에서 본 새 버킷의 기본값이에요. ACL 이 꼭 필요하면 문서는 Bucket owner preferred 를 쓰라고 해요.

ALB 오리진은 방식이 달라요. 인터넷 경계 ALB 라면 CloudFront 가 오리진 요청에 사용자 지정 헤더를 붙이고, ALB 리스너 규칙이 그 헤더가 있는 요청만 넘기게 해요. 헤더 이름과 값은 비밀번호처럼 다뤄야 해요. 프라이빗 서브넷의 내부 ALB 는 VPC 오리진으로 연결해요([ALB 접근 제한 문서](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/restrict-access-to-load-balancer.html)).

## Route 53 별칭 레코드로 내 도메인 붙이기

7편의 별칭 레코드가 가리킬 수 있는 대상에 CloudFront 배포가 있었어요. 연결 조건은 [Route 53 의 CloudFront 라우팅 문서](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-to-cloudfront-distribution.html)에 있어요.

```
example.com      A     별칭  d111111abcdef8.cloudfront.net
example.com      AAAA  별칭  d111111abcdef8.cloudfront.net
```

- 배포의 대체 도메인 이름에 레코드 이름과 같은 도메인이 들어 있어야 해요.
- 레코드 타입은 A 예요. 배포에 IPv6 가 켜져 있으면 AAAA 별칭도 하나 더 만들어요.
- 퍼블릭 호스팅 영역에서만 CloudFront 배포로 보낼 수 있어요.
- 대상 상태 평가는 기본값 "아니요"로 둬요. ALB 를 가리킬 때 "예"로 켰던 7편과 다른 점이에요.
- CloudFront 배포를 가리키는 별칭 질의에는 Route 53 요금이 붙지 않아요.

루트 도메인에 CNAME 을 달 수 없는 이유는 [네트워크 공부 5.5편](/posts/net-05-2-dns-record-types/)에 있어요.

## 전체 그림: 정적 파일은 S3, 나머지는 ALB

지금까지 나온 부품을 example.com 하나에 모으면 이런 모양이에요.

```
example.com (Route 53 별칭 A, AAAA)
   |
CloudFront 배포 (대체 도메인 이름 example.com, us-east-1 의 ACM 인증서)
   |-- /static/*  ->  S3 버킷 (OAC, 버킷 정책은 이 배포만 허용)
   |-- 그 밖      ->  ALB (사용자 지정 헤더가 있는 요청만 통과)
```

1. 사용자가 example.com 을 물으면 Route 53 이 별칭 레코드로 CloudFront 를 알려 줘요.
2. 요청은 지연이 낮은 엣지 로케이션에 닿고, HTTP 로 왔다면 HTTPS 로 리디렉션돼요.
3. `/static/` 아래 파일은 엣지 캐시에 있으면 바로 나가요. 없을 때만 CloudFront 가 서명한 요청으로 S3 에서 가져와요.
4. 그 밖의 요청은 ALB 로 넘어가요. ALB 가 대상을 고르는 과정은 6편에서 다뤘어요.

CloudFront 요금은 [CloudFront 가격 페이지](https://aws.amazon.com/cloudfront/pricing/)에서 확인해 주세요.

## 시험에서는 이렇게 나와요

도메인 비율과 과제 문구는 [SAA-C03 시험 가이드](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.html)에서 확인했어요. CloudFront 는 도메인3의 과제 3.4 에 엣지 네트워킹 서비스의 예로 이름이 올라 있어요.

- 도메인3(고성능): "전 세계 사용자에게 정적 파일을 빠르게"(S3 오리진과 CloudFront), "오리진 부하를 줄이고 싶다"(TTL 을 늘려 엣지에서 응답), "배포 직후 옛 파일이 보인다"(무효화 또는 버전 파일 이름)
- 도메인1(안전): "S3 버킷에는 CloudFront 로만 접근"(OAC 와 버킷 정책), "사용자 구간을 HTTPS 로 강제"(뷰어 프로토콜 정책), "내 도메인에 HTTPS"(us-east-1 의 ACM 인증서)

## 정리

- CloudFront 는 엣지 로케이션에 사본을 두고 사용자와 가까운 곳에서 답해요. 배포는 설정이고 오리진은 원본이에요.
- 엣지에 머무는 시간은 CloudFront 의 TTL 설정과 오리진의 `Cache-Control` 헤더가 함께 정해요.
- 만료 전에 바꾸려면 무효화하거나 파일 이름에 버전을 넣어요. 자주 바꾸면 버전 이름이 유리해요.
- 내 도메인으로 HTTPS 를 쓰려면 ACM 인증서를 us-east-1 에서 받아요.
- S3 오리진은 OAC 와 버킷 정책으로 CloudFront 만 읽게 해요. 정적 웹 사이트 엔드포인트에는 OAC 를 쓸 수 없어요.
- 도메인은 Route 53 의 별칭 A 레코드로 연결해요.

다음 9편은 서버 뒤에 놓이는 데이터베이스예요.

## 함께 읽기

- [AWS 공부 7편: Route 53, 도메인을 AWS 리소스에 잇는 법](/posts/aws-07-route53/): 별칭 레코드와 CNAME 의 차이, 대상 상태 평가
- [AWS 공부 5편: S3, EBS, EFS, 저장소를 고르는 세 가지 질문](/posts/aws-05-storage/): 오리진이 되는 S3 버킷과 새 버킷의 보안 기본값
- [네트워크 공부 5.5편: 도메인 레코드 타입, A 부터 CAA 까지 열 가지](/posts/net-05-2-dns-record-types/): A, AAAA, CNAME 레코드
- [CS 면접 입문: 주소창에 URL 을 치면 일어나는 일](/posts/cs-interview-http-request-journey/): 사설 캐시와 공유 캐시, 재검증

## 확인 문제

**1.** 서울 리전의 S3 버킷을 오리진으로 하는 배포에 www.example.com 을 붙이고 HTTPS 로 제공하려고 해요. ACM 인증서는 어느 리전에서 요청해야 하나요?
① 버킷이 있는 서울 리전 ② us-east-1 ③ 사용자가 가장 많은 리전 ④ 어느 리전이든 상관없다

**2.** S3 버킷의 파일을 CloudFront 를 거쳐서만 읽게 하려고 해요. 알맞은 구성은?
① 버킷을 공개로 열고 TTL 을 0으로 둔다 ② 버킷을 정적 웹 사이트 엔드포인트로 설정하고 OAC 를 연결한다 ③ S3 오리진에 OAC 를 연결하고 버킷 정책에서 그 배포만 허용한다 ④ Route 53 별칭 레코드를 버킷으로 향하게 한다

**3.** 오리진이 `Cache-Control: max-age=600, s-maxage=3600` 을 보냈어요. 최소 TTL 은 0, 최대 TTL 은 이보다 충분히 커요. 맞는 설명은?
① 엣지와 브라우저 모두 600초 ② 엣지는 3600초, 브라우저는 600초 ③ 엣지는 600초, 브라우저는 3600초 ④ 엣지는 기본 TTL 을 쓴다

**4.** 하루에도 여러 번 바뀌는 JS 파일이 있어요. 문서가 권하는 방법과 그 이유로 맞는 것은?
① 바꿀 때마다 `/*` 를 무효화한다. 가장 확실해서 ② 파일 이름에 버전을 넣는다. 브라우저나 프록시에 남은 옛 캐시와 상관없이 새 파일을 받게 돼서 ③ 최대 TTL 을 늘린다. 오리진 부하가 줄어서 ④ 뷰어 프로토콜 정책을 HTTPS 만으로 바꾼다. 캐시를 건너뛰어서

**5.** example.com(zone apex)을 CloudFront 배포에 연결할 때 틀린 설명은?
① 배포의 대체 도메인 이름에 example.com 이 있어야 한다 ② 별칭 A 레코드를 만든다 ③ IPv6 가 켜져 있으면 AAAA 별칭도 만든다 ④ 프라이빗 호스팅 영역에서도 CloudFront 배포로 보낼 수 있다

## 정답과 해설

1. **②** 사용자와 CloudFront 사이에 쓰는 ACM 인증서는 us-east-1 에서 요청하거나 가져와야 해요. 오리진의 리전과는 상관없어요.
2. **③** OAC 는 CloudFront 가 보내는 요청에 서명을 붙이고, 버킷 정책이 그 배포에서 온 요청만 허용해요. 정적 웹 사이트 엔드포인트는 사용자 지정 오리진이라 OAC 를 쓸 수 없어요.
3. **②** `s-maxage` 가 있으면 CloudFront 는 그 값과 최대 TTL 중 작은 값만큼 캐시하고, 브라우저는 `max-age` 를 따라요.
4. **②** 무효화는 엣지 캐시만 지워서 사용자 쪽 캐시에는 옛 파일이 만료될 때까지 남을 수 있어요. 버전 이름은 그 문제가 없고 무효화 요금도 들지 않아요.
5. **④** Route 53 문서는 CloudFront 배포로 보내는 것이 퍼블릭 호스팅 영역에서만 된다고 적어요.

## 근거로 삼은 자료

모두 2026-12-17 에 직접 열어 본문과 대조했어요. 할당량 문서, 무효화 요금 문서, 가격 페이지는 숫자를 옮기지 않고 링크만 걸었어요.

- CloudFront 개발자 안내서 [What is Amazon CloudFront?](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html): 엣지 로케이션, 오리진, 배포의 정의
- 같은 안내서 [How CloudFront delivers content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html): 요청 처리 순서, 리전 엣지 캐시
- 같은 안내서 [Use various origins with CloudFront distributions](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistS3AndCustomOrigins.html): S3 버킷, 웹 사이트 엔드포인트, ALB 오리진
- 같은 안내서 [Manage how long content stays in the cache](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html): TTL 과 헤더의 조합, 304 재검증, 기본 TTL
- 같은 안내서 [Invalidate files to remove content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html), [What you need to know when invalidating paths](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/invalidation-specifying-objects.html): 무효화와 버전 이름 비교, 경로 규칙
- 같은 안내서 [Require HTTPS for communication between viewers and CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-https-viewers-to-cloudfront.html): 뷰어 프로토콜 정책
- 같은 안내서 [Requirements for using SSL/TLS certificates with CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cnames-and-https-requirements.html), [Use custom URLs by adding alternate domain names](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/CNAMEs.html): us-east-1 조건, 인증서와 대체 도메인 이름
- 같은 안내서 [Restrict access to an Amazon S3 origin](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html), [Restrict access to Application Load Balancers](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/restrict-access-to-load-balancer.html): OAC, 버킷 정책 예시, 사용자 지정 헤더
- Route 53 개발자 안내서 [Routing traffic to an Amazon CloudFront distribution](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-to-cloudfront-distribution.html): 별칭 레코드 연결 조건
- AWS 자격증 [SAA-C03 시험 가이드](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.html): 도메인 비율, 도메인1과 도메인3의 과제 문구
