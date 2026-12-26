---
title: "로컬 처리란: 회의 내용이 어디를 지나가는지 그려 보기"
folder: "만든 것들/AI 도구"
mood: peace
tags: [노트이어, 로컬처리, 개인정보, CS기초]
date: 2026-12-26
---

"AI 가 받아써 준다" 는 말만으로는 내 회의 소리가 어느 컴퓨터로 가는지 알 수 없어요. 확인할 것은 데이터가 지나가는 길이에요.

<figure class="flow"><svg viewBox="0 0 360 100" width="100%" role="img" aria-label="녹음, 받아쓰기, 화자 분리, 요약 흐름. 앞의 세 단계는 내 컴퓨터, 요약은 고른 곳"><style>.fd{animation:fd 4.5s linear infinite}@keyframes fd{from{transform:translateX(0)}to{transform:translateX(316px)}}@media(prefers-reduced-motion:reduce){.fd{animation:none}}</style><rect x="2" y="8" width="80" height="50" rx="12" fill="#d9822b" fill-opacity=".16" stroke="#d9822b" stroke-width="2"/><text x="42" y="38" text-anchor="middle" font-size="13" fill="currentColor">녹음</text><rect x="94" y="8" width="80" height="50" rx="12" fill="#d9822b" fill-opacity=".16" stroke="#d9822b" stroke-width="2"/><text x="134" y="38" text-anchor="middle" font-size="13" fill="currentColor">받아쓰기</text><rect x="186" y="8" width="80" height="50" rx="12" fill="#d9822b" fill-opacity=".16" stroke="#d9822b" stroke-width="2"/><text x="226" y="38" text-anchor="middle" font-size="13" fill="currentColor">화자분리</text><rect x="278" y="8" width="80" height="50" rx="12" fill="#d9822b" fill-opacity=".16" stroke="#d9822b" stroke-width="2"/><text x="318" y="38" text-anchor="middle" font-size="13" fill="currentColor">요약</text><line x1="22" y1="80" x2="338" y2="80" stroke="#d9822b" stroke-width="3" stroke-dasharray="4 6" stroke-linecap="round"/><circle class="fd" cx="22" cy="80" r="9" fill="#d9822b"/></svg></figure>

## 서버 처리와 로컬 처리

**서버 처리**는 파일을 인터넷 너머의 컴퓨터로 보내 결과를 받아요. **로컬 처리**(on-device)는 모델 파일을 내 컴퓨터에 내려받아 여기서 계산해요.

| 구분 | 로컬 처리 | 서버 처리 |
|---|---|---|
| 데이터 | 기기 안에 남음 | 서버로 전송됨 |
| 처음 준비 | 모델 내려받기 | 대개 필요 없음 |
| 속도 | 내 기기 성능에 달림 | 네트워크와 서버에 달림 |

==로컬 앱이라도 모든 단계가 로컬인지는 따로 봐야 해요.== 받아쓰기는 기기에서 하고 요약만 밖으로 보내는 구조도 있어요.

## 노트이어에서는

노트이어(Noteear)는 이 블로그 주인 그누가 직접 만든 맥 앱이에요. 만든 쪽의 소개라는 점을 감안해서 읽어 주세요.

| 데이터 | 어디서 |
|---|---|
| 녹음 소리 | 내 컴퓨터 안 |
| 받아쓰기와 화자 분리 | 내 컴퓨터 안 |
| 받아쓴 글 | 요약 서비스를 고른 경우에만 그 서비스로 |

받아쓰기 모델은 처음에 한 번 내려받아요. 녹음, 받아쓴 글, 요약은 노트이어 서버로 보내지 않아요. 다만 앱 전용 식별값과 사용 횟수처럼 서버로 가는 정보는 있어요. 어떤 AI 에게 요약을 맡기느냐에 따라 받아쓴 글이 가는 곳이 달라지니, 홈페이지의 처리 위치 표를 읽고 고르세요.

[노트이어 홈페이지](https://noteear.com/?utm_source=blog)
