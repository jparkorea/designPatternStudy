#!/usr/bin/env python3
"""
Instagram 메뉴 봇 - 양우뷔페 메뉴 알림

매주 수~금요일에 @yangwoo_buffet 계정의 오늘 메뉴를
Slack 채널로 전송합니다.
"""
import argparse
import schedule
import time
from datetime import datetime

from config import Config
from instagram_fetcher import InstagramFetcher
from slack_notifier import SlackNotifier


def check_and_send_menu():
    """메뉴를 확인하고 Slack으로 전송합니다."""
    print(f"[{datetime.now()}] 메뉴 확인 시작...")

    # Instagram에서 메뉴 가져오기
    fetcher = InstagramFetcher(Config.INSTAGRAM_USERNAME)
    menu = fetcher.get_today_menu()

    # Slack 알림 설정
    notifier = SlackNotifier(
        webhook_url=Config.SLACK_WEBHOOK_URL,
        bot_token=Config.SLACK_BOT_TOKEN,
        channel_id=Config.SLACK_CHANNEL_ID
    )

    if menu:
        print(f"오늘의 메뉴를 찾았습니다: {menu['date']}")
        success = notifier.send_menu(menu)
        if success:
            print("Slack 전송 성공!")
        else:
            print("Slack 전송 실패")
    else:
        print("오늘 메뉴가 아직 없습니다.")
        notifier.send_no_menu_message()


def run_once():
    """한 번만 실행합니다."""
    Config.validate()
    check_and_send_menu()


def run_scheduled():
    """스케줄에 따라 실행합니다."""
    Config.validate()

    # 요일별 스케줄 설정 (0=월, 1=화, 2=수, 3=목, 4=금, 5=토, 6=일)
    day_names = {
        0: schedule.every().monday,
        1: schedule.every().tuesday,
        2: schedule.every().wednesday,
        3: schedule.every().thursday,
        4: schedule.every().friday,
        5: schedule.every().saturday,
        6: schedule.every().sunday
    }

    for day in Config.SCHEDULE_DAYS:
        if day in day_names:
            day_names[day].at(Config.SCHEDULE_TIME).do(check_and_send_menu)
            print(f"스케줄 등록: 매주 {['월','화','수','목','금','토','일'][day]}요일 {Config.SCHEDULE_TIME}")

    print("봇 시작! (Ctrl+C로 종료)")

    while True:
        schedule.run_pending()
        time.sleep(60)


def main():
    parser = argparse.ArgumentParser(
        description="양우뷔페 Instagram 메뉴 봇"
    )
    parser.add_argument(
        "--once",
        action="store_true",
        help="즉시 한 번만 실행"
    )
    parser.add_argument(
        "--latest",
        action="store_true",
        help="오늘 메뉴가 없으면 최신 메뉴 전송"
    )

    args = parser.parse_args()

    if args.once:
        if args.latest:
            Config.validate()
            fetcher = InstagramFetcher(Config.INSTAGRAM_USERNAME)
            menu = fetcher.get_today_menu()
            if not menu:
                menu = fetcher.get_latest_menu()

            if menu:
                notifier = SlackNotifier(
                    webhook_url=Config.SLACK_WEBHOOK_URL,
                    bot_token=Config.SLACK_BOT_TOKEN,
                    channel_id=Config.SLACK_CHANNEL_ID
                )
                notifier.send_menu(menu)
        else:
            run_once()
    else:
        run_scheduled()


if __name__ == "__main__":
    main()
