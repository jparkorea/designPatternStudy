"""설정 관리 모듈"""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """봇 설정"""

    # Slack 설정
    SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")
    SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
    SLACK_CHANNEL_ID = os.getenv("SLACK_CHANNEL_ID", "C0AGG0998C9")

    # Instagram 설정
    INSTAGRAM_USERNAME = os.getenv("INSTAGRAM_USERNAME", "yangwoo_buffet")

    # 스케줄 설정 (기본: 수, 목, 금)
    SCHEDULE_DAYS = [int(d) for d in os.getenv("SCHEDULE_DAYS", "2,3,4").split(",")]
    SCHEDULE_TIME = os.getenv("SCHEDULE_TIME", "11:00")

    @classmethod
    def validate(cls):
        """필수 설정 검증"""
        if not cls.SLACK_WEBHOOK_URL and not cls.SLACK_BOT_TOKEN:
            raise ValueError("SLACK_WEBHOOK_URL 또는 SLACK_BOT_TOKEN이 필요합니다.")
        return True
