---
title: "화자 분리는 어떻게 할까: 누가 말했는지 컴퓨터가 나누는 법"
folder: "만든 것들/AI 도구"
mood: cheer
tags: [노트이어, 화자분리, 음성인식, CS기초]
date: 2026-12-26
---

받아쓴 글이 한 덩어리면 누가 무엇을 하기로 했는지 알기 어려워요. "누가 언제 말했나" 를 나누는 일을 **화자 분리**(speaker diarization)라고 해요.

<figure class="flow"><svg viewBox="0 0 360 100" width="100%" role="img" aria-label="구간 나누기, 특징 뽑기, 묶기, 이름 붙이기 흐름"><style>.fd{animation:fd 4.5s linear infinite}@keyframes fd{from{transform:translateX(0)}to{transform:translateX(316px)}}@media(prefers-reduced-motion:reduce){.fd{animation:none}}</style><rect x="2" y="8" width="80" height="50" rx="12" fill="#8a63d2" fill-opacity=".16" stroke="#8a63d2" stroke-width="2"/><text x="42" y="38" text-anchor="middle" font-size="13" fill="currentColor">구간</text><rect x="94" y="8" width="80" height="50" rx="12" fill="#8a63d2" fill-opacity=".16" stroke="#8a63d2" stroke-width="2"/><text x="134" y="38" text-anchor="middle" font-size="13" fill="currentColor">특징</text><rect x="186" y="8" width="80" height="50" rx="12" fill="#8a63d2" fill-opacity=".16" stroke="#8a63d2" stroke-width="2"/><text x="226" y="38" text-anchor="middle" font-size="13" fill="currentColor">묶기</text><rect x="278" y="8" width="80" height="50" rx="12" fill="#8a63d2" fill-opacity=".16" stroke="#8a63d2" stroke-width="2"/><text x="318" y="38" text-anchor="middle" font-size="13" fill="currentColor">이름</text><line x1="22" y1="80" x2="338" y2="80" stroke="#8a63d2" stroke-width="3" stroke-dasharray="4 6" stroke-linecap="round"/><circle class="fd" cx="22" cy="80" r="9" fill="#8a63d2"/></svg></figure>

## 흔히 쓰는 네 단계

1. **구간 나누기**: 말소리가 있는 곳과 조용한 곳을 가르고 짧게 잘라요.
2. **특징 뽑기**: 구간마다 목소리의 특징을 숫자 목록(임베딩)으로 바꿔요.
3. **묶기**: 숫자 목록이 가까운 구간끼리 한 사람으로 묶어요(클러스터링).
4. **이름 붙이기**: 묶음에는 화자 1, 화자 2 같은 번호가 붙어요. 실제 이름은 사람이 알려 줘야 해요.

화자 분리는 ==목소리가 누구인지 아는 것이 아니라, 같은 목소리끼리 모으는 일==이에요.

## 왜 틀릴까

두 사람이 겹쳐 말하거나, 한 구간이 너무 짧거나, 마이크에서 먼 사람이 있으면 특징이 흐려져요. 그러면 한 사람이 둘로 갈리거나 두 사람이 하나로 묶일 수 있어요.

## 노트이어에서는

노트이어(Noteear)는 이 블로그 주인 그누가 직접 만든 맥 앱이에요. 만든 쪽의 소개라는 점을 감안해서 읽어 주세요.

노트이어는 말한 사람을 나눠 줄마다 화자와 시간을 표시해요. 화자 이름은 직접 바꿔 넣을 수 있고, 화자 분리는 내 맥 안에서 해요. 틀릴 수 있다는 점은 노트이어도 같아요. 위의 네 단계는 일반적인 방법 설명이고, 노트이어 내부 구현을 적은 것은 아니에요.

[노트이어 홈페이지](https://noteear.com/?utm_source=blog)
