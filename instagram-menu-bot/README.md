# 양우뷔페 Instagram 메뉴 봇

매주 수~금요일에 [@yangwoo_buffet](https://www.instagram.com/yangwoo_buffet/) Instagram 계정에서 오늘의 한식뷔페 메뉴를 가져와 Slack 채널로 전송하는 봇입니다.

## 기능

- Instagram에서 오늘 게시된 메뉴 자동 수집
- Slack 채널로 메뉴 알림 전송
- 수, 목, 금요일 자동 스케줄링 지원
- Webhook 또는 Bot Token 방식 지원

## 설치

```bash
cd instagram-menu-bot
pip install -r requirements.txt
```

## 설정

`.env.example`을 `.env`로 복사하고 값을 설정합니다:

```bash
cp .env.example .env
```

### 필수 설정

**방법 1: Slack Webhook (권장)**
```env
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/YOUR/WEBHOOK/URL
```

**방법 2: Slack Bot Token**
```env
SLACK_BOT_TOKEN=xoxb-your-bot-token
SLACK_CHANNEL_ID=C0AGG0998C9
```

### Slack Webhook 생성 방법

1. [Slack API](https://api.slack.com/apps)에서 새 앱 생성
2. "Incoming Webhooks" 활성화
3. "Add New Webhook to Workspace" 클릭
4. 메시지를 받을 채널 선택
5. 생성된 Webhook URL 복사

## 사용법

### 즉시 실행 (테스트용)
```bash
python main.py --once
```

### 최신 메뉴 전송 (오늘 메뉴가 없으면 최근 메뉴)
```bash
python main.py --once --latest
```

### 스케줄러 실행
```bash
python main.py
```

기본 설정: 매주 수, 목, 금요일 11:00에 실행

### Cron으로 실행 (서버 환경)

```cron
# 매주 수, 목, 금요일 11시에 실행
0 11 * * 3,4,5 cd /path/to/instagram-menu-bot && /usr/bin/python3 main.py --once --latest
```

## 프로젝트 구조

```
instagram-menu-bot/
├── config.py            # 환경 설정 관리
├── instagram_fetcher.py # Instagram 게시물 수집
├── slack_notifier.py    # Slack 메시지 전송
├── main.py              # 메인 봇 스크립트
├── requirements.txt     # Python 의존성
├── .env.example         # 환경 변수 예시
└── README.md
```

## 주의사항

- Instagram API 제한으로 인해 로그인 없이 공개 프로필만 접근 가능합니다
- 너무 자주 요청하면 Instagram에서 일시적으로 차단될 수 있습니다
- 프로덕션 환경에서는 적절한 요청 간격을 유지하세요
