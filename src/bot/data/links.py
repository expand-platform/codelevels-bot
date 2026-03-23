from dataclasses import dataclass


CODELEVELS_BASE_URL = "https://codelevels.net"

@dataclass
class CodeLevelsLinks:
    """ index """
    home: str = CODELEVELS_BASE_URL
    projects: str = f"{CODELEVELS_BASE_URL}/dashboard/projects"
    topics: str = f"{CODELEVELS_BASE_URL}/dashboard/projects?type=topic"
    account: str = f"{CODELEVELS_BASE_URL}/dashboard/settings/"

CODELEVELS_LINKS = CodeLevelsLinks()

# TG_USERNAME = "@"
# TG_DOMAIN = "https://t.me/"
# LANDING_URL = "https://start.expandplatform.com/"
# YOUTUBE_CHANNEL = "https://www.youtube.com/@expand_platform"
# INSTAGRAM_DOMAIN = "https://www.instagram.com"


# @dataclass
# class TelegramLinks:
#     """ usernames (direct links) """
#     best_prepod_direct: str = f"{TG_USERNAME}best\\_prepod"
#     damir_teacher: str = f"{TG_USERNAME}damir\\_teacher"
#     platform_bot_direct: str = f"{TG_USERNAME}expand\\_platform\\_bot"
#     faq: str = f"{TG_USERNAME}expand\\_partners\\_faq"
    
#     """ full (external) links """
#     damir_teacher_external: str = f"{TG_DOMAIN}damir\\_teacher"
#     platform_bot_external: str = f"{TG_DOMAIN}expand_platform_bot"

# @dataclass
# class InstagramLinks:
#     """ full (external) links """
#     expand_code: str = f"{INSTAGRAM_DOMAIN}/expand.code"
    

# NOTION_PAGE = NotionPages()
# TELEGRAM_LINKS = TelegramLinks()
# INSTAGRAM_LINKS = InstagramLinks()


