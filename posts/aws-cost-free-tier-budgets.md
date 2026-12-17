---
title: "AWS 계정 만들고 청구서 놀라지 않는 법: 프리 티어와 Budgets 알림"
folder: "AWS 공부"
mood: cheer
tags: [AWS, 비용]
date: 2026-12-17
---

실습하려고 AWS 계정을 만들려는데 요금 폭탄 이야기가 무서운가요? 계정을 만든 날 해 둘 일을 정리했어요. 숫자는 2026-12-17 에 아래 공식 문서를 직접 열어 확인한 것만 적었고, 확인하지 못한 값은 링크로 남겼어요.

## 프리 티어: 가입할 때 플랜을 골라요

[프리 티어 문서](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier.html)는 가입할 때 무료 계정 플랜과 유료 계정 플랜 중 하나를 고른다고 적어요. 신규 고객은 어느 플랜이든 가입 크레딧 100달러를 받고, 활동을 완료하면 최대 100달러를 더 받아요.

| 항목 | 무료 플랜 | 유료 플랜 |
|---|---|---|
| 과금 | 업그레이드 전에는 없음 | 크레딧을 넘는 사용량은 종량제 |
| 끝나는 때 | 6개월 또는 크레딧 소진 중 먼저 오는 쪽 | 계정이 닫히지 않음 |
| 쓸 수 있는 서비스 | 일부만 | 전부 |
| 무료 혜택 | 상시 무료 | 상시 무료와 단기 체험 |

무료 플랜이 끝나면 계정이 닫히고, AWS 는 내용을 90일 보관한 뒤 지워요. 그 안에 유료 플랜으로 올리면 이어서 쓸 수 있어요([플랜 고르기](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans.html)).

혜택 종류로 문서가 지금 적는 것은 상시 무료(Always free, 30개 넘는 서비스의 월 한도)와 단기 체험(Short-term trials) 두 가지예요. 서비스별 한도는 [프리 티어 페이지](https://aws.amazon.com/free/)에서 찾으세요.

가입 시점에 따른 차이로 [FAQ](https://aws.amazon.com/free/free-tier-faqs/)에서 확인한 것은 하나예요. 2026년 10월 새 가입 화면 이전에 만든 계정은 크레딧 만료일을 Billing 콘솔의 Credits 페이지에서 보라고 해요. 예전의 "12개월 무료" 유형은 이날 연 문서의 혜택 목록에 없었어요. 크레딧 만료 기간도 FAQ 항목마다 6개월과 12개월로 다르게 적혀 있으니, 오래된 계정이든 새 계정이든 내 콘솔에 보이는 혜택과 날짜를 기준으로 삼으세요.

## Billing 콘솔에서 볼 곳

[Billing and Cost Management 문서](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-what-is.html)가 소개하는 화면 가운데 입문자가 볼 곳은 네 군데예요. Bills(이번 달 요금 계산 내역), Credits(크레딧 잔액), Free Tier(무료 한도 대비 현재와 예상 사용량), Cost Explorer(비용 그래프)예요.

IAM 사용자와 역할은 기본적으로 이 콘솔에 못 들어가요. Activate IAM Access 설정을 켜야 해요. 그렇다고 루트로 매일 로그인하지는 마세요. 루트에 MFA 를 거는 방법은 [AWS 공부 1편: 계정과 IAM, 누가 무엇을 할 수 있는가](/posts/aws-01-account-iam/)에 있어요.

무료 한도의 85% 를 넘으면 메일을 보내 주는 프리 티어 사용량 알림은 개별 계정에 자동으로 켜져 있고, 메일은 가입 이메일로 와요([사용량 추적 문서](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/tracking-free-tier-usage.html)).

## Budgets 로 예산과 알림 만들기

[템플릿 문서](https://docs.aws.amazon.com/cost-management/latest/userguide/budget-templates.html)의 순서예요.

1. Billing and Cost Management 콘솔의 탐색 창에서 Budgets 를 골라요.
2. Create budget 을 누르고 Use a template (simplified) 를 골라요.
3. 템플릿을 고르고 금액과 받을 이메일을 적은 뒤 Create budget 을 눌러요.

템플릿 중 Zero spend budget 은 프리 티어 한도를 넘어 지출이 생기면 알려 주고, Monthly cost budget 은 월 예산을 넘었거나 넘을 것으로 예측되면 알려 줘요.

[Budgets 문서](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)와 [모범 사례](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-best-practices.html)에서 확인한 성질은 이래요.

- 알림 하나는 이메일 주소 10개와 SNS 주제 1개까지 보낼 수 있어요.
- 예산 정보는 하루 최대 세 번 갱신돼요. 요금이 생긴 때와 알림 사이에 지연이 있어서, 알림이 오기 전에 기준을 넘을 수 있어요.
- 예측 기준 알림은 사용 기록이 약 5주 쌓여야 동작해요. 새 계정은 실제 지출 기준 알림을 꼭 같이 두세요.
- 예산을 보고 알림을 받는 것은 무료예요. 조치를 자동 실행하는 예산은 처음 2개까지 무료이고 그 뒤로는 개당 하루 0.10달러예요([요금 페이지](https://aws.amazon.com/aws-cost-management/aws-budgets/pricing/)).

알림은 알려 줄 뿐이라, 받으면 직접 리소스를 정리해야 해요. 계정당 예산 개수 한도는 확인하지 않아서 적지 않았어요.

## 실습 뒤 정리 체크리스트

[예상치 못한 요금 문서](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/checklistforunwantedcharges.html)를 기준으로 추렸어요. 리소스를 만든 리전마다 확인해야 해요.

- **EC2**: 중지(stop)한 인스턴스는 스토리지 요금이 남을 수 있어요. 다시 쓰지 않을 거면 종료(terminate)해요. 자세한 차이는 [AWS 공부 4편: EC2, 가상 서버를 고르는 기준](/posts/aws-04-ec2/)에 있어요.
- **EBS 볼륨과 스냅샷**: 인스턴스를 종료해도 볼륨이 남게 설정됐을 수 있어요. EC2 콘솔의 Volumes 를 확인해요. 볼륨을 지워도 스냅샷은 같이 지워지지 않아요.
- **탄력적 IP**: 인스턴스를 종료하면 연결만 풀리고 계정에는 남아요. [탄력적 IP 문서](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html)는 사용 중이든 아니든 요금이 붙는다고 적으니 릴리스해요.
- **NAT 게이트웨이**: 켜져 있는 시간과 처리한 데이터 양으로 과금돼요([NAT 요금 문서](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-pricing.html)). 실습이 끝나면 삭제해요.
- **Auto Scaling 그룹과 Elastic Beanstalk 환경**: 종료한 인스턴스를 다시 띄우니 인스턴스보다 먼저 지워요. 로드밸런서도 켜져 있는 동안 과금되니 함께 지워요.
- **RDS, S3**: RDS 는 실행 중이면 시간당, 멈춰도 저장 요금이 남고, S3 는 저장 요금이 남아요.

## 함께 읽기

- [AWS 공부 1편: 계정과 IAM, 누가 무엇을 할 수 있는가](/posts/aws-01-account-iam/): 루트 사용자 보호와 MFA
- [AWS 공부 3편: VPC, 내 전용 네트워크 설계하기](/posts/aws-03-vpc/): NAT 게이트웨이가 어디에 놓이는지
- [AWS 공부 4편: EC2, 가상 서버를 고르는 기준](/posts/aws-04-ec2/): stop 과 terminate, EBS 과금

## 근거로 삼은 자료

모두 2026-12-17 에 열어 본문과 대조했어요.

- AWS Billing 사용 설명서 [Explore AWS services with AWS Free Tier](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier.html), [Choosing a plan](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans.html): 플랜, 크레딧, 6개월과 90일
- 같은 설명서 [Tracking your AWS Free Tier usage](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/tracking-free-tier-usage.html), [What is AWS Billing and Cost Management?](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-what-is.html), [Understanding unexpected charges](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/checklistforunwantedcharges.html): 85% 알림, 콘솔 화면, 정리 항목
- AWS Cost Management 사용 설명서 [Managing your costs with AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html), [Using a budget template](https://docs.aws.amazon.com/cost-management/latest/userguide/budget-templates.html), [Best practices for AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-best-practices.html): 갱신 주기, 템플릿, 수신자 수, 5주
- [AWS Free Tier](https://aws.amazon.com/free/), [Free Tier FAQs](https://aws.amazon.com/free/free-tier-faqs/), [AWS Budgets 요금](https://aws.amazon.com/aws-cost-management/aws-budgets/pricing/): 크레딧, 가입 시점 안내, 조치 예산 요금
- [Elastic IP addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html), [Pricing for NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-pricing.html): 과금 기준
