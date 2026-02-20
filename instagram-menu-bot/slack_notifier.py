"""Slack 알림 모듈"""
import json
from typing import Dict, Any, Optional
from slack_sdk import WebClient
from slack_sdk.webhook import WebhookClient
from slack_sdk.errors import SlackApiError


class SlackNotifier:
    """Slack으로 메시지를 보내는 클래스"""

    def __init__(self, webhook_url: Optional[str] = None,
                 bot_token: Optional[str] = None,
                 channel_id: Optional[str] = None):
        self.webhook_url = webhook_url
        self.bot_token = bot_token
        self.channel_id = channel_id

        if bot_token:
            self.client = WebClient(token=bot_token)
        else:
            self.client = None

    def send_menu(self, menu_data: Dict[str, Any]) -> bool:
        """메뉴 정보를 Slack으로 전송합니다."""
        blocks = self._create_menu_blocks(menu_data)

        if self.webhook_url:
            return self._send_via_webhook(blocks)
        elif self.client and self.channel_id:
            return self._send_via_bot(blocks)
        else:
            print("Slack 전송 방법이 설정되지 않았습니다.")
            return False

    def send_no_menu_message(self) -> bool:
        """오늘 메뉴가 없음을 알립니다."""
        blocks = [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": "🍽️ *오늘의 양우뷔페 메뉴*\n\n아직 오늘 메뉴가 올라오지 않았습니다. 나중에 다시 확인해 주세요!"
                }
            }
        ]

        if self.webhook_url:
            return self._send_via_webhook(blocks)
        elif self.client and self.channel_id:
            return self._send_via_bot(blocks)
        return False

    def _create_menu_blocks(self, menu_data: Dict[str, Any]) -> list:
        """Slack Block Kit 형식의 메시지를 생성합니다."""
        caption = menu_data.get("caption", "")
        date = menu_data.get("date", "")
        url = menu_data.get("url", "")
        image_url = menu_data.get("image_url", "")

        blocks = [
            {
                "type": "header",
                "text": {
                    "type": "plain_text",
                    "text": f"🍽️ 양우뷔페 오늘의 메뉴 ({date})",
                    "emoji": True
                }
            },
            {
                "type": "divider"
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": caption[:2900] if len(caption) > 2900 else caption  # Slack 제한
                }
            }
        ]

        # 이미지가 있으면 추가
        if image_url:
            blocks.append({
                "type": "image",
                "image_url": image_url,
                "alt_text": "오늘의 메뉴"
            })

        # Instagram 링크 버튼
        blocks.append({
            "type": "actions",
            "elements": [
                {
                    "type": "button",
                    "text": {
                        "type": "plain_text",
                        "text": "📸 Instagram에서 보기",
                        "emoji": True
                    },
                    "url": url,
                    "action_id": "view_instagram"
                }
            ]
        })

        return blocks

    def _send_via_webhook(self, blocks: list) -> bool:
        """Webhook을 통해 메시지를 전송합니다."""
        try:
            webhook = WebhookClient(self.webhook_url)
            response = webhook.send(blocks=blocks)
            return response.status_code == 200
        except Exception as e:
            print(f"Webhook 전송 실패: {e}")
            return False

    def _send_via_bot(self, blocks: list) -> bool:
        """Bot Token을 통해 메시지를 전송합니다."""
        try:
            response = self.client.chat_postMessage(
                channel=self.channel_id,
                blocks=blocks,
                text="양우뷔페 오늘의 메뉴"  # fallback text
            )
            return response["ok"]
        except SlackApiError as e:
            print(f"Bot 전송 실패: {e.response['error']}")
            return False
