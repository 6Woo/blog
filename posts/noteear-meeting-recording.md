---
title: "회의 녹음은 파일이 얼마나 클까: 소리가 숫자가 되는 과정"
folder: "만든 것들/AI 도구"
mood: smile
tags: [노트이어, 회의녹음, 오디오, CS기초]
date: 2026-12-26
---

한 시간짜리 회의를 녹음하면 파일이 몇 MB 일까요? 마이크에 들어온 소리가 숫자가 되는 과정을 알면 직접 계산할 수 있어요.

<figure class="flow"><svg viewBox="0 0 360 100" width="100%" role="img" aria-label="소리가 샘플과 숫자를 거쳐 파일이 되는 흐름"><style>.fd{animation:fd 4.5s linear infinite}@keyframes fd{from{transform:translateX(0)}to{transform:translateX(316px)}}@media(prefers-reduced-motion:reduce){.fd{animation:none}}</style><rect x="2" y="8" width="80" height="50" rx="12" fill="#2f9e8f" fill-opacity=".16" stroke="#2f9e8f" stroke-width="2"/><text x="42" y="38" text-anchor="middle" font-size="13" fill="currentColor">소리</text><rect x="94" y="8" width="80" height="50" rx="12" fill="#2f9e8f" fill-opacity=".16" stroke="#2f9e8f" stroke-width="2"/><text x="134" y="38" text-anchor="middle" font-size="13" fill="currentColor">샘플</text><rect x="186" y="8" width="80" height="50" rx="12" fill="#2f9e8f" fill-opacity=".16" stroke="#2f9e8f" stroke-width="2"/><text x="226" y="38" text-anchor="middle" font-size="13" fill="currentColor">숫자</text><rect x="278" y="8" width="80" height="50" rx="12" fill="#2f9e8f" fill-opacity=".16" stroke="#2f9e8f" stroke-width="2"/><text x="318" y="38" text-anchor="middle" font-size="13" fill="currentColor">파일</text><line x1="22" y1="80" x2="338" y2="80" stroke="#2f9e8f" stroke-width="3" stroke-dasharray="4 6" stroke-linecap="round"/><circle class="fd" cx="22" cy="80" r="9" fill="#2f9e8f"/></svg></figure>

## 샘플링: 1초를 잘게 나눠 재기

소리는 끊김 없는 떨림이에요. 컴퓨터는 이 떨림의 높이를 일정한 간격으로 재서 숫자로 적어요. 1초에 몇 번 재는지가 **샘플링 주파수**, 한 번 잰 값을 몇 비트로 적는지가 **비트 깊이**예요.

담을 수 있는 가장 높은 음은 샘플링 주파수의 절반까지예요. 1초에 16,000번 재면 8,000Hz 까지 담겨요.

## 크기 계산

압축하지 않은 크기는 `초당 샘플 수 x 샘플당 바이트 x 채널 수 x 초` 예요.

| 조건 | 1시간 크기 |
|---|---|
| 16kHz, 16비트, 1채널 | 115.2MB |
| 48kHz, 16비트, 2채널 | 691.2MB |

==같은 한 시간이어도 설정에 따라 6배 차이가 나요.== 실제 앱은 압축해서 저장하기도 해서 이보다 작을 수 있어요.

## 녹음 전에 챙길 것

녹음한다는 것을 상대에게 알리고 필요한 허락을 받아 주세요. 비밀유지 약속이 있다면 녹음 내용을 어디로 보내는지도 미리 확인해요.

## 노트이어에서는

노트이어(Noteear)는 이 블로그 주인 그누가 직접 만든 맥 앱이에요. 만든 쪽의 소개라는 점을 감안해서 읽어 주세요.

노트이어는 녹음, 받아쓰기, 화자 분리, 요약 순서로 회의를 정리하는 앱이에요. 녹음 파일은 내 컴퓨터의 폴더에 저장해요. macOS 26 이상, Apple Silicon 맥에서 써요. 받아쓴 글과 요약은 틀릴 수 있으니 중요한 내용은 녹음으로 다시 확인해야 해요.

[노트이어 홈페이지](https://noteear.com/?utm_source=blog)
