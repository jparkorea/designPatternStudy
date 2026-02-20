"""Instagram 게시물 가져오기 모듈"""
import instaloader
from datetime import datetime, timedelta
from typing import Optional, Dict, Any


class InstagramFetcher:
    """Instagram에서 최신 게시물을 가져오는 클래스"""

    def __init__(self, username: str):
        self.username = username
        self.loader = instaloader.Instaloader(
            download_pictures=False,
            download_videos=False,
            download_video_thumbnails=False,
            download_geotags=False,
            download_comments=False,
            save_metadata=False,
            compress_json=False
        )

    def get_today_menu(self) -> Optional[Dict[str, Any]]:
        """오늘 올라온 메뉴 게시물을 가져옵니다."""
        try:
            profile = instaloader.Profile.from_username(
                self.loader.context,
                self.username
            )

            today = datetime.now().date()

            # 최근 게시물 중 오늘 게시물 찾기
            for post in profile.get_posts():
                post_date = post.date_local.date()

                # 오늘 게시물인 경우
                if post_date == today:
                    return {
                        "caption": post.caption or "메뉴 정보 없음",
                        "date": post_date.strftime("%Y-%m-%d"),
                        "url": f"https://www.instagram.com/p/{post.shortcode}/",
                        "image_url": post.url,
                        "likes": post.likes,
                    }

                # 오늘보다 이전 게시물이면 중단
                if post_date < today:
                    break

            return None

        except Exception as e:
            print(f"Instagram 게시물 가져오기 실패: {e}")
            return None

    def get_latest_menu(self) -> Optional[Dict[str, Any]]:
        """가장 최근 메뉴 게시물을 가져옵니다 (오늘 게시물이 없을 경우 대비)"""
        try:
            profile = instaloader.Profile.from_username(
                self.loader.context,
                self.username
            )

            # 최신 게시물 1개 가져오기
            for post in profile.get_posts():
                return {
                    "caption": post.caption or "메뉴 정보 없음",
                    "date": post.date_local.strftime("%Y-%m-%d"),
                    "url": f"https://www.instagram.com/p/{post.shortcode}/",
                    "image_url": post.url,
                    "likes": post.likes,
                }

            return None

        except Exception as e:
            print(f"Instagram 게시물 가져오기 실패: {e}")
            return None
