# -*- coding: utf-8 -*-
"""
================================================================================
TIKBOT PRO v4.6 — TELEGRAM TIKTOK FOLLOWER AUTOMATION & VIP MONETIZATION BOT
================================================================================
Bản v4.6 = v4.5 + các thay đổi sau:

 O. SỬA LỖI 403 (Cloudflare chặn lấy token): kết nối giả lập trình duyệt thật nếu có
    thư viện curl_cffi (pip install curl_cffi), cookie dùng cookie-jar, tự thử lại
    3 lần, không giữ khoá chung khi chờ mạng, báo Admin khi bị chặn kéo dài, hỗ trợ
    proxy (TIK_PROXY) và cookie trình duyệt (TIK_COOKIE). Auto bị chặn sẽ tự thử lại
    sau 3 phút.
 P. Số follow API báo có thể cao hơn thực tế: tin nhắn ghi rõ "theo API", và bot
    kiểm tra lại số follow thật sau FOLLOW_VERIFY_DELAY giây (mặc định 180, 0 = tắt).
 Q. Mã quà tặng: /newcode MÃ 7 (VIP 7 ngày) • /newcode MÃ diem 20 (20 điểm) • thêm x5
    để cho 5 người dùng. Người dùng nhập bằng /code. Admin: /delcode, /listcode.
 R. Vượt link có CỔNG XÁC MINH: link bot gửi mở trang hỏi 3 câu (× hoặc +) trước khi
    sang Link4M; trang key chỉ hiện key khi đã qua cổng và đủ thời gian. Giao diện
    trang mới (key_page.html, 1 file cho cả cổng và key). VL_MIN_SECONDS mặc định 40.

Bản v4.5 = v4.4 + các thay đổi sau:

 J. /TB nội_dung (Admin): gửi thông báo tới TẤT CẢ người dùng.
 K. BẢO TRÌ: tính năng đang bảo trì chỉ Admin dùng được (để test). /setupbaotri
    (Admin): bảng nút bật/tắt bảo trì từng tính năng, lưu maintenance.json.
 L. Menu 3 gạch đổi theo ngôn ngữ người dùng (Tiếng Việt / English).
 M. /vuotlink (+3 điểm/link, tối đa 5 link/ngày) qua Link4M + trang key đẹp
    (key_page.html) + /getkey để gửi mã nhận điểm. Cấu hình: KEY_PAGE_URL,
    LINK4M_API_TOKEN (và tùy chọn KEY_SERVER_PORT để bot tự phục vụ trang key).
 N. Kiểm tra TÀI NGUYÊN: API trả số lượng 0 => báo "hết tài nguyên", KHÔNG trừ
    điểm, thử lại sau 15 phút (áp dụng cả buff thủ công lẫn auto).

Bản v4.4 = v4.3 + các thay đổi sau:

 H. Buff theo VIDEO: /like link (tim), /yeuthich link (yêu thích = video_saves),
    /luotxem link (lượt xem = video_views). Mỗi loại có AUTO riêng (VIP/Admin):
    /autolike, /autoyeuthich, /autoluotxem — có đồng hồ đếm ngược + nút Dừng.
    Dịch vụ đang bảo trì khai báo ở 1 dòng MAINTENANCE_SERVICES (mặc định: views).
    Gỡ bảo trì: đặt biến môi trường MAINTENANCE_SERVICES= (rỗng) hoặc sửa dòng đó.
 I. Menu cập nhật đầy đủ lệnh mới + nút bấm.

Bản v4.3 = v4.2 + các thay đổi sau:

 E. /allowchat, /denychat (Admin): gõ TRONG NHÓM để cấp / gỡ quyền dùng /fl cho
    nhóm đó (lưu allowed_chats.json). Member thường chỉ dùng /fl ở nhóm được cấp
    phép; VIP dùng được cả khi nhắn riêng với bot; Admin dùng mọi nơi.
 F. /nhom1, /nhom2 (Admin): gõ TRONG NHÓM -> nhóm đó thành Nhóm 1 / Nhóm 2 bắt
    buộc, thay hẳn nhóm cũ (kèm link mời mới do bot tạo).
 G. Chào mừng thành viên mới vào các nhóm đã đăng ký (allowchat / nhom1 / nhom2).

Bản v4.2 = v4.1 + các thay đổi sau:

 A. FIX /auto: VIP dùng được bình thường (trước đây bị chặn bởi bước kiểm tra
    nhóm AUTO_AUTH_GROUP nên chỉ Admin dùng được). Muốn bật lại bước đó:
    đặt biến môi trường AUTO_REQUIRE_AUTH_GROUP=1.
 B. ĐỒNG HỒ ĐẾM NGƯỢC cho /auto: tin nhắn trạng thái tự cập nhật (mặc định
    20 giây/lần, đổi bằng COUNTDOWN_EDIT_INTERVAL) hiện thời gian tới đợt kế
    tiếp, thanh tiến trình, tổng follow đã cộng, trạng thái lượt vừa chạy.
 C. /folocd username số_folo (VIP/Admin): buff đủ số folo rồi tự dừng.
 D. MENU ĐỘNG: loading trăng quay + thanh tiến trình, tiêu đề icon chuyển động,
    hiệu ứng tin nhắn (private chat), nút mới 🤖 Auto / 🎯 Folo cố định.

Bản v4.1 = v4.0 + các thay đổi sau:

1. FIX XÁC MINH NHÓM (người dùng vào đủ nhóm, bấm "Xác minh" vẫn bị chặn):
   - Phân biệt "người dùng chưa vào nhóm" với "lỗi cấu hình" (thiếu chat ID,
     bot không phải admin nhóm, lỗi API).
   - Lỗi cấu hình: mặc định KHÔNG khóa người dùng, bot nhắn Admin chính kèm
     lý do (tối đa 1 lần/giờ/nhóm). Đặt biến môi trường VERIFY_FAIL_OPEN=0
     để chặn cứng như v4.0.
   - Alert của nút "Xác minh" ghi rõ nhóm còn thiếu.
   - Xác minh xong, bot nhắc gõ lại lệnh /fl hoặc /auto đang dở.

2. NÚT / LỆNH DỪNG AUTO BUFF:
   - /stop            : hiện danh sách kênh đang treo kèm nút "⏹ Dừng @kênh".
   - /stop username   : dừng ngay kênh đó.
   - /stop all        : dừng tất cả kênh của chính bạn.
   - Nút "⏹ Dừng auto" ở menu chính, dưới /hoatdong và dưới tin "Auto enabled".
   - Chỉ chủ kênh hoặc Admin mới dừng được (kênh cũ không có owner: chỉ Admin).

3. Đã bỏ 116 module "DIAGNOSTIC & OPERATIONS" nằm sau lệnh khởi chạy bot
   (code chết, không bao giờ được thực thi).

4. GIỮ NGUYÊN: /api/token, /api/process, /fl, /auto, auto_loop, xác minh 2 nhóm
   + bypass Admin, menu hiệu ứng, thanh toán QR + mã 6 ký tự, /report, /setup,
   /buyvip, /share, /checkin, /profile, /user, /lang, /hoatdong và lệnh Admin.
================================================================================
"""

from __future__ import annotations

import hashlib
import html
import io
import json
import logging
import os
import random
import re
import secrets
import sqlite3
import string
import sys
import threading
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

import requests
import telebot
from telebot.apihelper import ApiTelegramException
from telebot.types import (
    BotCommand,
    BotCommandScopeChat,
    BotCommandScopeDefault,
    CallbackQuery,
    Chat,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    MenuButtonCommands,
    Message,
    User,
)

# ==============================================================================
# CẤU HÌNH HỆ THỐNG
# ==============================================================================

BOT_TOKEN: str = os.getenv(
    "BOT_TOKEN",
    "9094218679:AAHH2ud3PTWm_kUTRkzFMs4Pc_J3RgYkf-A",
)
BOT_USERNAME: str = os.getenv("BOT_USERNAME", "").strip().lstrip("@")

ADMIN_IDS: Set[int] = {8972721798}
PRIMARY_ADMIN_ID: int = 8972721798

DEFAULT_USER_ID: str = os.getenv("DEFAULT_USER_ID", "7065966925088064539")
AUTO_AUTH_GROUP: int = int(os.getenv("AUTO_AUTH_GROUP", "-1006095700192"))
AUTO_LOG_GROUP: int = int(os.getenv("AUTO_LOG_GROUP", "-1005901716079"))
# Nhóm dùng /fl nay cấp bằng lệnh /allowchat (không cần sửa code). Có thể thêm @username cố định ở đây.
ALLOWED_FL_CHATS: Set[str] = set()

AUTO_INTERVAL: int = int(os.getenv("AUTO_INTERVAL", str(15 * 60)))
AUTO_POLL_INTERVAL: int = int(os.getenv("AUTO_POLL_INTERVAL", "10"))
MAX_WORKERS: int = int(os.getenv("MAX_WORKERS", "16"))

# v4.2
AUTO_REQUIRE_AUTH_GROUP: bool = os.getenv("AUTO_REQUIRE_AUTH_GROUP", "0") == "1"
COUNTDOWN_EDIT_INTERVAL: int = max(10, int(os.getenv("COUNTDOWN_EDIT_INTERVAL", "20")))
COUNTDOWN_TICK: int = 2
FOLOCD_MAX_GOAL: int = int(os.getenv("FOLOCD_MAX_GOAL", "100000"))
# ID hiệu ứng tin nhắn Telegram (chỉ chạy ở chat riêng). Để trống "" để tắt.
MENU_MESSAGE_EFFECT_ID: str = os.getenv("MENU_MESSAGE_EFFECT_ID", "5046509860389126442")
MENU_IDLE_FRAMES_PRIVATE: int = 8
MENU_IDLE_FRAMES_GROUP: int = 4

VN_TZ = timezone(timedelta(hours=7))
CHECKIN_HOUR_VN: int = 12
CHECKIN_REWARD_POINTS: int = 5
SHARE_REWARD_POINTS: int = 5
FL_POINT_COST: int = 1

ORDER_CODE_LENGTH: int = 6
ORDER_CODE_ALPHABET: str = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
ORDER_EXPIRE_SECONDS: int = 3600

GROUP_1_NAME: str = "Nhóm 1"
GROUP_1_URL: str = "https://t.me/+2kq693bFBqc1YTBl"
GROUP_1_DEFAULT_ID: Any = os.getenv("GROUP_1_CHAT_ID", "")

GROUP_2_NAME: str = "Nhóm 2"
GROUP_2_URL: str = "https://t.me/+6wIA2Qs3ahs2NDc1"
GROUP_2_DEFAULT_ID: Any = os.getenv("GROUP_2_CHAT_ID", "")

VALID_MEMBER_STATUSES: Set[str] = {"creator", "administrator", "member", "restricted"}

# v4.1: lỗi cấu hình nhóm (thiếu chat ID / bot không đủ quyền / lỗi API) có khóa
# người dùng hay không. "1" = không khóa + báo Admin, "0" = khóa cứng như v4.0.
VERIFY_FAIL_OPEN: bool = os.getenv("VERIFY_FAIL_OPEN", "1") == "1"
GROUP_WARN_COOLDOWN_SEC: int = 3600

API_URL: str = "https://tikfollowers.com/api/process"
TOKEN_URL: str = "https://tikfollowers.com/api/token"

REQUEST_TIMEOUT_TOKEN: int = 20
REQUEST_TIMEOUT_PROCESS: int = 30
TOKEN_REFRESH_MARGIN_SEC: float = 30.0
DEFAULT_TOKEN_TTL_SEC: float = 1800.0
DEFAULT_COOLDOWN_MINS: int = 15

DATA_DIR: Path = Path(os.getenv("DATA_DIR", "."))
AUTO_FILE: Path = DATA_DIR / os.getenv("AUTO_FILE", "auto_users.json")
STATS_FILE: Path = DATA_DIR / os.getenv("STATS_FILE", "bot_stats.json")
VERIFY_FILE: Path = DATA_DIR / os.getenv("VERIFY_FILE", "verify_cache.json")
GROUPS_CONFIG_FILE: Path = DATA_DIR / os.getenv("GROUPS_CONFIG_FILE", "groups_config.json")
ALLOWED_CHATS_FILE: Path = DATA_DIR / os.getenv("ALLOWED_CHATS_FILE", "allowed_chats.json")
PAYMENT_CONFIG_FILE: Path = DATA_DIR / os.getenv("PAYMENT_CONFIG_FILE", "payment_setup.json")
USERS_DB_FILE: Path = DATA_DIR / os.getenv("USERS_DB_FILE", "users_state.json")
BILLS_FILE: Path = DATA_DIR / os.getenv("BILLS_FILE", "vip_bills.json")
ORDERS_FILE: Path = DATA_DIR / os.getenv("ORDERS_FILE", "vip_orders.json")
REPORTS_FILE: Path = DATA_DIR / os.getenv("REPORTS_FILE", "bug_reports.json")
SQLITE_DB_FILE: Path = DATA_DIR / os.getenv("SQLITE_DB_FILE", "tikbot_audit.sqlite3")

USERNAME_PATTERN: re.Pattern[str] = re.compile(r"^[A-Za-z0-9._]{2,24}$")
REF_CODE_PATTERN: re.Pattern[str] = re.compile(r"^[A-Za-z0-9_-]{4,32}$")

# ---- v4.4: buff theo video ---------------------------------------------------
SEARCH_URL: str = "https://tikfollowers.com/api/search"
VIDEO_URL_PATTERN: re.Pattern[str] = re.compile(r"^https?://([\w-]+\.)?tiktok\.com/\S+$", re.IGNORECASE)
# type = giá trị gửi lên /api/process (theo hướng dẫn: like / video_saves / video_views)
ENGAGE_SERVICES: Dict[str, Dict[str, str]] = {
    "like": {"type": "like", "icon": "❤️", "name_vi": "Like", "name_en": "Likes", "cmd": "like", "auto_cmd": "autolike", "unit": "like"},
    "save": {"type": "video_saves", "icon": "⭐", "name_vi": "Yêu thích", "name_en": "Favorites", "cmd": "yeuthich", "auto_cmd": "autoyeuthich", "unit": "fav"},
    "views": {"type": "video_views", "icon": "👁", "name_vi": "Lượt xem", "name_en": "Views", "cmd": "luotxem", "auto_cmd": "autoluotxem", "unit": "view"},
}
# >>> DỊCH VỤ ĐANG BẢO TRÌ (1 dòng): thêm/bớt "like", "save", "views". Để trống = không bảo trì. <<<
MAINTENANCE_SERVICES: Set[str] = {x.strip() for x in os.getenv("MAINTENANCE_SERVICES", "views").split(",") if x.strip()}
REPLAY_ACTIONS: Set[str] = {"fl", "auto", "folocd", "vuotlink", "getkey", "code"} | {v["cmd"] for v in ENGAGE_SERVICES.values()} | {v["auto_cmd"] for v in ENGAGE_SERVICES.values()}

# ---- v4.5 ---------------------------------------------------------------------
# Tính năng có thể đặt bảo trì bằng /setupbaotri (key -> icon, tên vi, tên en)
FEATURES: Dict[str, Dict[str, str]] = {
    "fl": {"icon": "👤", "vi": "Buff follow (/fl)", "en": "Follow (/fl)"},
    "auto": {"icon": "🤖", "vi": "Auto follow (/auto)", "en": "Auto follow (/auto)"},
    "folocd": {"icon": "🎯", "vi": "Folo cố định (/folocd)", "en": "Fixed follow (/folocd)"},
    "like": {"icon": "❤️", "vi": "Like + Auto like", "en": "Likes + Auto likes"},
    "save": {"icon": "⭐", "vi": "Yêu thích + Auto yêu thích", "en": "Favorites + Auto favorites"},
    "views": {"icon": "👁", "vi": "Lượt xem + Auto lượt xem", "en": "Views + Auto views"},
    "vuotlink": {"icon": "🔗", "vi": "Vượt link (/vuotlink, /getkey)", "en": "Link task (/vuotlink, /getkey)"},
    "code": {"icon": "🎁", "vi": "Nhập mã quà tặng (/code)", "en": "Gift codes (/code)"},
}
MAINT_FILE: Path = DATA_DIR / os.getenv("MAINT_FILE", "maintenance.json")
VUOTLINK_FILE: Path = DATA_DIR / os.getenv("VUOTLINK_FILE", "vuotlink.json")
CODES_FILE: Path = DATA_DIR / os.getenv("CODES_FILE", "codes.json")
NO_RESOURCE_RETRY_MINS: int = 15

# Vượt link (Link4M)
LINK4M_API_URL: str = "https://link4m.co/api-shorten/v2"
LINK4M_API_TOKEN: str = os.getenv("LINK4M_API_TOKEN", "6b2a7ada083ffe9aac066c29")
KEY_PAGE_URL: str = os.getenv("KEY_PAGE_URL", "").strip()   # URL công khai của trang key (key_page.html)
KEY_SERVER_PORT: int = int(os.getenv("KEY_SERVER_PORT", "0") or 0)  # >0: bot tự phục vụ trang key ở cổng này
VL_POINTS: int = 3
VL_DAILY_MAX: int = 5
VL_KEY_TTL: int = 1800
VL_MIN_SECONDS: int = int(os.getenv("VL_MIN_SECONDS", "40"))

# Danh sách lệnh menu 3 gạch (song ngữ): (lệnh, tiếng Việt, English, chỉ Admin)
COMMAND_DEFS: List[Tuple[str, str, str, bool]] = [
    ("start", "Khởi động & xác minh nhóm", "Start & group verification", False),
    ("menu", "Menu hiệu ứng buff TikTok", "Animated TikTok buff menu", False),
    ("fl", "Buff follow TikTok (/fl username)", "Buff TikTok followers (/fl username)", False),
    ("auto", "Auto buff 15 phút (VIP / Admin)", "Auto buff every 15 min (VIP / Admin)", False),
    ("folocd", "Buff đủ số folo rồi dừng (/folocd id 500)", "Buff a fixed amount then stop (/folocd id 500)", False),
    ("like", "Buff tim cho video (/like link)", "Buff video likes (/like link)", False),
    ("yeuthich", "Buff yêu thích cho video (/yeuthich link)", "Buff video favorites (/yeuthich link)", False),
    ("luotxem", "Buff lượt xem cho video (/luotxem link)", "Buff video views (/luotxem link)", False),
    ("autolike", "Auto like video 15 phút (VIP / Admin)", "Auto video likes every 15 min (VIP / Admin)", False),
    ("autoyeuthich", "Auto yêu thích video 15 phút (VIP / Admin)", "Auto video favorites every 15 min (VIP / Admin)", False),
    ("autoluotxem", "Auto lượt xem video 15 phút (VIP / Admin)", "Auto video views every 15 min (VIP / Admin)", False),
    ("vuotlink", "Vượt link nhận +3 điểm (tối đa 5 link/ngày)", "Complete a link for +3 points (max 5/day)", False),
    ("getkey", "Nhập mã key để nhận điểm", "Enter your key to get points", False),
    ("code", "Nhập mã quà tặng (VIP / điểm)", "Redeem a gift code (VIP / points)", False),
    ("stop", "Dừng auto buff (/stop username)", "Stop auto buff (/stop username)", False),
    ("buyvip", "Mua VIP (1 tuần/tháng/năm)", "Buy VIP (1 week/month/year)", False),
    ("share", "Lấy link chia sẻ nhận +5 điểm", "Get your referral link (+5 points)", False),
    ("checkin", "Điểm danh 12h trưa nhận +5 điểm", "Daily check-in at 12:00 for +5 points", False),
    ("hoatdong", "Xem các mục đang treo buff", "View your active auto-buff targets", False),
    ("lang", "Đổi ngôn ngữ (Tiếng Việt / English)", "Change language (Tiếng Việt / English)", False),
    ("profile", "Xem điểm, VIP & mã giới thiệu", "View points, VIP & referral code", False),
    ("user", "Xem vai trò VIP & số ngày còn lại", "View VIP role & days left", False),
    ("report", "Báo lỗi gửi trực tiếp tới Admin", "Report a bug directly to Admin", False),
    ("setup", "Cài đặt QR ngân hàng & nội dung (Admin)", "Bank QR & payment text setup (Admin)", True),
    ("setgroup1", "Gán ID Nhóm 1 (Admin)", "Set Group 1 ID (Admin)", True),
    ("setgroup2", "Gán ID Nhóm 2 (Admin)", "Set Group 2 ID (Admin)", True),
    ("grantvip", "Cấp VIP thủ công (Admin)", "Grant VIP manually (Admin)", True),
    ("addpoints", "Cộng điểm thủ công (Admin)", "Add points manually (Admin)", True),
    ("allowchat", "Cấp quyền dùng /fl cho nhóm này (Admin)", "Allow /fl in this group (Admin)", True),
    ("denychat", "Gỡ quyền dùng /fl của nhóm này (Admin)", "Remove /fl permission of this group (Admin)", True),
    ("nhom1", "Đặt nhóm này làm Nhóm 1 (Admin)", "Make this group Group 1 (Admin)", True),
    ("nhom2", "Đặt nhóm này làm Nhóm 2 (Admin)", "Make this group Group 2 (Admin)", True),
    ("tb", "Gửi thông báo tới mọi người dùng (Admin)", "Broadcast to all users (Admin)", True),
    ("setupbaotri", "Cài đặt bảo trì tính năng (Admin)", "Feature maintenance settings (Admin)", True),
    ("newcode", "Tạo mã quà tặng VIP / điểm (Admin)", "Create a VIP / points gift code (Admin)", True),
    ("delcode", "Xóa mã quà tặng (Admin)", "Delete a gift code (Admin)", True),
    ("listcode", "Danh sách mã quà tặng (Admin)", "List gift codes (Admin)", True),
]


def build_commands(lang: str, admin: bool) -> List[BotCommand]:
    return [BotCommand(c, en if lang == "en" else vi) for c, vi, en, adm in COMMAND_DEFS if admin or not adm]


# Trang hiển thị key sau khi vượt link (cùng nội dung file key_page.html)
KEY_PAGE_HTML: str = r'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#f2e8d0">
<title>TikBot Pro</title>
<style>
:root{
  --paper:#f2e8d0; --paper2:#eadfc0; --ink:#17130d; --red:#ff5a36; --yel:#ffc928;
  --sky:#5ab8ff; --mint:#34d6a0; --pink:#ff9ec0; --white:#fffdf6;
  --font:"Arial Rounded MT Bold","Nunito","Trebuchet MS","Segoe UI",Roboto,sans-serif;
  --mono:"Courier New",ui-monospace,Menlo,Consolas,monospace;
  --sh:5px 5px 0 var(--ink);
}
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
html,body{min-height:100%}
body{
  font-family:var(--font);color:var(--ink);background:var(--paper);
  background-image:radial-gradient(rgba(23,19,13,.13) 1px,transparent 1.4px);background-size:14px 14px;
  min-height:100vh;display:flex;flex-direction:column;align-items:center;overflow-x:hidden;
  padding:max(14px,env(safe-area-inset-top)) 14px 0;
}
/* tia nắng xoay phía sau */
.sun{position:fixed;left:50%;top:44%;width:150vmax;height:150vmax;margin:-75vmax 0 0 -75vmax;z-index:0;pointer-events:none;
  background:repeating-conic-gradient(from 0deg,rgba(255,201,40,.2) 0 7.5deg,transparent 7.5deg 15deg);
  animation:turn 90s linear infinite;-webkit-mask-image:radial-gradient(circle,#000 8%,transparent 55%);mask-image:radial-gradient(circle,#000 8%,transparent 55%)}
@keyframes turn{to{transform:rotate(360deg)}}
#fx{position:fixed;inset:0;width:100%;height:100%;z-index:20;pointer-events:none}

main{position:relative;z-index:2;width:min(440px,100%);flex:1;display:flex;flex-direction:column;align-items:center;padding-bottom:70px}
.top{width:100%;display:flex;align-items:center;justify-content:space-between;margin:2px 0 16px}
.sticker{display:inline-block;background:var(--yel);border:3px solid var(--ink);border-radius:10px;padding:6px 12px;
  font-size:15px;letter-spacing:1.5px;box-shadow:3px 3px 0 var(--ink);transform:rotate(-3deg);animation:tilt 4s ease-in-out infinite alternate}
@keyframes tilt{to{transform:rotate(2deg)}}
.pill{border:3px solid var(--ink);background:var(--white);border-radius:999px;padding:5px 12px;font-size:13px;box-shadow:3px 3px 0 var(--ink)}
h1{font-size:clamp(25px,7.4vw,32px);line-height:1.1;text-align:center;letter-spacing:-.5px}
h1 em{font-style:normal;background:var(--yel);padding:0 7px;border-radius:8px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.sub{text-align:center;margin:10px 6px 0;font:15px/1.45 var(--font);opacity:.78}
section[hidden]{display:none}
section{width:100%;display:flex;flex-direction:column;align-items:center;animation:in .5s cubic-bezier(.2,1.3,.4,1) both}
@keyframes in{from{opacity:0;transform:translateY(18px) scale(.97)}}

/* ===== menu tròn ===== */
.dial{position:relative;width:min(88vw,366px);aspect-ratio:1;margin:20px 0 8px}
.dial svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.dial .deco{transform-origin:50% 50%;animation:turn 40s linear infinite}
.dial .base{fill:var(--white);stroke:var(--ink);stroke-width:1.2}
.arc{fill:none;stroke:rgba(23,19,13,.14);stroke-width:6.5;stroke-linecap:round;transition:stroke .35s}
.arc.on{stroke:var(--red)}
.core{position:absolute;left:50%;top:50%;width:37%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;
  background:var(--yel);border:4px solid var(--ink);box-shadow:var(--sh);display:flex;flex-direction:column;align-items:center;justify-content:center;transition:background .3s}
.core .q{font:700 clamp(20px,6.6vw,28px) var(--mono);letter-spacing:-1px;white-space:nowrap}
.core .eq{font:700 15px var(--font);opacity:.7;margin-top:2px}
.core.ok{background:var(--mint)}.core.bad{background:var(--red);animation:shakec .45s}
.opt{position:absolute;width:25%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;border:3px solid var(--ink);cursor:pointer;
  font:700 clamp(17px,5.5vw,23px) var(--mono);color:var(--ink);box-shadow:4px 4px 0 var(--ink);transition:box-shadow .08s,margin .08s;
  animation:bob 2.6s ease-in-out infinite alternate}
.opt:nth-of-type(1){background:var(--red);animation-delay:-.3s}.opt:nth-of-type(2){background:var(--sky);animation-delay:-1.1s}
.opt:nth-of-type(3){background:var(--mint);animation-delay:-1.9s}.opt:nth-of-type(4){background:var(--pink);animation-delay:-.7s}
.opt:active{box-shadow:1px 1px 0 var(--ink)}
.opt:focus-visible{outline:3px dashed var(--ink);outline-offset:3px}
.opt.right{animation:pop .45s}.opt.wrong{animation:shake .45s}
@keyframes bob{from{margin-top:-3px}to{margin-top:3px}}
@keyframes pop{40%{transform:translate(-50%,-50%) scale(1.25)}}
@keyframes shake{20%{transform:translate(-50%,-50%) translateX(-9px)}40%{transform:translate(-50%,-50%) translateX(9px)}60%{transform:translate(-50%,-50%) translateX(-6px)}80%{transform:translate(-50%,-50%) translateX(6px)}}
@keyframes shakec{20%{transform:translate(-50%,-50%) translateX(-8px)}40%{transform:translate(-50%,-50%) translateX(8px)}60%{transform:translate(-50%,-50%) translateX(-5px)}80%{transform:translate(-50%,-50%) translateX(5px)}}
.dial.locked .opt,.dial.done .opt{opacity:.35;pointer-events:none;animation:none}

.lives{display:flex;gap:9px;margin:10px 0 4px}
.lives i{width:15px;height:15px;border-radius:50%;border:3px solid var(--ink);background:var(--red);transition:background .25s,transform .25s}
.lives i.off{background:transparent;transform:scale(.7)}
.status{min-height:24px;font:15px var(--font);text-align:center;margin-top:6px}
.status b{background:var(--yel);padding:1px 7px;border-radius:7px}

.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;width:100%;margin-top:14px;padding:15px 18px;cursor:pointer;
  font:700 17px var(--font);color:var(--ink);text-decoration:none;background:var(--red);border:3px solid var(--ink);border-radius:16px;box-shadow:var(--sh);
  transition:box-shadow .08s,transform .08s}
.btn:active{transform:translate(4px,4px);box-shadow:1px 1px 0 var(--ink)}
.btn:focus-visible{outline:3px dashed var(--ink);outline-offset:3px}
.btn.alt{background:var(--white)}
.btn[hidden]{display:none}

/* ===== vé key ===== */
.ticket{position:relative;width:100%;margin:22px 0 4px;background:var(--white);border:3px solid var(--ink);border-radius:20px;box-shadow:var(--sh);overflow:hidden}
.tk-top{display:flex;align-items:center;justify-content:space-between;padding:12px 16px;background:var(--ink);color:var(--paper);font-size:13px;letter-spacing:2px}
.tk-body{padding:26px 14px 22px;text-align:center;background:repeating-linear-gradient(90deg,transparent 0 11px,rgba(23,19,13,.04) 11px 12px)}
.tk-lbl{font-size:12.5px;letter-spacing:2px;opacity:.7;margin-bottom:12px}
.tk-key{display:flex;justify-content:center;gap:3px}
.ch{flex:1 1 0;min-width:0;max-width:30px;height:clamp(36px,10.4vw,48px);display:grid;place-items:center;border:3px solid var(--ink);border-radius:9px;
  background:var(--yel);font:700 clamp(15px,4.6vw,23px) var(--mono);box-shadow:2px 2px 0 var(--ink)}
.ch.dash{flex:0 0 10px;max-width:10px;background:none;border:0;box-shadow:none}
.ch.set{animation:pop2 .4s cubic-bezier(.2,1.8,.4,1)}
@keyframes pop2{from{transform:scale(.3) rotate(-14deg)}}
.ch.mask{background:var(--paper2);color:rgba(23,19,13,.35)}
.stamp{width:44px;height:44px;border-radius:50%;border:3px solid var(--paper);display:grid;place-items:center;font-size:20px;color:var(--mint);transform:rotate(-14deg);margin:-6px 0}
.lockmsg{margin-top:16px;display:flex;align-items:center;justify-content:center;gap:12px;font-size:15px}
.lockmsg[hidden]{display:none}
.lockmsg svg{width:46px;height:46px;transform:rotate(-90deg);flex:none}
.lockmsg circle{fill:none;stroke-width:7}.lockmsg .bg{stroke:rgba(23,19,13,.15)}.lockmsg .fg{stroke:var(--red);stroke-linecap:round;transition:stroke-dashoffset .25s linear}

ol.steps{list-style:none;width:100%;margin-top:20px;display:grid;gap:10px;counter-reset:s}
ol.steps[hidden]{display:none}
ol.steps li{counter-increment:s;display:flex;gap:12px;align-items:center;padding:11px 12px;background:var(--white);border:3px solid var(--ink);border-radius:14px;font:15px/1.4 var(--font)}
ol.steps li::before{content:counter(s);flex:none;width:30px;height:30px;border-radius:50%;border:3px solid var(--ink);background:var(--sky);display:grid;place-items:center;font:700 14px var(--font)}
ol.steps li:nth-child(2)::before{background:var(--pink)}ol.steps li:nth-child(3)::before{background:var(--mint)}
.foot{margin-top:16px;font-size:13px;text-align:center;opacity:.65;line-height:1.45}
.foot[hidden]{display:none}
.big{font-size:74px;line-height:1;margin:18px 0 6px;animation:bob 1.6s ease-in-out infinite alternate}

.ticker{position:fixed;left:0;right:0;bottom:0;z-index:5;background:var(--ink);color:var(--yel);height:38px;overflow:hidden;display:flex;align-items:center;padding-bottom:env(safe-area-inset-bottom)}
.track{display:flex;white-space:nowrap;font:700 13px var(--font);letter-spacing:3px;animation:slide 26s linear infinite}
.track span{padding-right:30px}
@keyframes slide{to{transform:translateX(-50%)}}
.toast{position:fixed;left:50%;bottom:58px;transform:translate(-50%,24px);z-index:30;background:var(--ink);color:var(--paper);padding:11px 18px;border-radius:999px;font-size:14px;opacity:0;pointer-events:none;transition:.28s}
.toast.on{opacity:1;transform:translate(-50%,0)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}#fx,.sun{display:none}}
</style>
</head>
<body>
<div class="sun" aria-hidden="true"></div>
<canvas id="fx" aria-hidden="true"></canvas>

<main>
  <div class="top"><span class="sticker">TIKBOT PRO</span><span class="pill" id="pill"></span></div>

  <!-- ===== CỔNG: 3 câu hỏi ===== -->
  <section id="gate" hidden>
    <h1 id="gTitle"></h1>
    <p class="sub" id="gSub"></p>
    <div class="dial" id="dial">
      <svg viewBox="0 0 100 100" aria-hidden="true">
        <circle class="base" cx="50" cy="50" r="48.5"/>
        <circle class="deco" cx="50" cy="50" r="46.5" fill="none" stroke="#17130d" stroke-width=".7" stroke-dasharray="1.2 3.2" stroke-linecap="round"/>
        <g id="arcs"></g>
      </svg>
      <div class="core" id="core"><div class="q" id="q">--</div><div class="eq">= ?</div></div>
    </div>
    <div class="lives" id="lives" aria-hidden="true"><i></i><i></i><i></i></div>
    <p class="status" id="gStatus" aria-live="polite"></p>
    <a class="btn" id="go" href="#" hidden></a>
    <p class="foot" id="gFoot"></p>
  </section>

  <!-- ===== VÉ KEY ===== -->
  <section id="keyv" hidden>
    <h1 id="kTitle"></h1>
    <p class="sub" id="kSub"></p>
    <div class="ticket">
      <div class="tk-top"><span id="tkTop"></span><span class="stamp" id="stamp">✓</span></div>
      <div class="tk-body">
        <div class="tk-lbl" id="tkLbl"></div>
        <div class="tk-key" id="key" role="text"></div>
        <div class="lockmsg" id="lockMsg" hidden>
          <svg viewBox="0 0 50 50"><circle class="bg" cx="25" cy="25" r="20"/><circle class="fg" id="lockFg" cx="25" cy="25" r="20" stroke-dasharray="125.66" stroke-dashoffset="125.66"/></svg>
          <span id="lockTxt"></span>
        </div>
      </div>
    </div>
    <button class="btn" id="copy" type="button" hidden></button>
    <a class="btn alt" id="bot" href="#" target="_blank" rel="noopener" hidden></a>
    <ol class="steps" id="steps"></ol>
    <p class="foot" id="kFoot"></p>
  </section>

  <!-- ===== LỖI ===== -->
  <section id="err" hidden>
    <div class="big">?!</div>
    <h1 id="eTitle"></h1>
    <p class="sub" id="eSub"></p>
  </section>
</main>
<div class="ticker" aria-hidden="true"><div class="track" id="track"></div></div>
<div class="toast" id="toast" role="status"></div>

<script>
(function(){
  "use strict";
  var Q = new URLSearchParams(location.search);
  var KEY = (Q.get("k") || "").trim().toUpperCase();
  var BOT = (Q.get("b") || "").trim();
  var G = (Q.get("g") || "").trim();
  var okKey = /^[A-Z0-9][A-Z0-9-]{3,31}$/.test(KEY);
  var okBot = /^[A-Za-z0-9_]{3,32}$/.test(BOT);
  var en = /^en/i.test(navigator.language || "");
  var STORE = "tb_gate_v1", WAIT_MS = 25000, NEED = 3, LOCK_S = 15, GATE_TTL = 2 * 3600 * 1000;
  var T = en ? {
    pill:"Quick check", gT:"Answer <em>3</em> questions to continue", gS:"Tap the right answer on the wheel. It only takes a few seconds.",
    ok:"Correct!", bad:"Not quite, try the next one", lock:"Too many misses. Take a breath:", s:"s", unlocked:"Unlocked! Opening your link…",
    go:"Continue", gF:"This keeps bots away from the link.",
    kT:"Your <em>key</em> is ready", kS:"One-time key. Copy it and send it to the bot.", top:"POINTS TICKET", lbl:"YOUR KEY",
    copy:"Copy key", copied:"Key copied!", nocopy:"Press and hold the key to copy", open:"Open the bot",
    s1:"Tap <b>Copy key</b>.", s2:"Open the bot and type <b>/getkey</b>.", s3:"Paste the key to get <b>+3 points</b>.",
    kF:"Single use • valid 30 minutes • tied to the Telegram account that made the link.",
    wait:"Unlocking in", noGate:"Start from the link the bot sent you", noGateS:"This page only shows the key after you pass the quick check and finish the link. Go back to Telegram and use /vuotlink.",
    eT:"This link is not valid", eS:"Go back to Telegram and use /vuotlink to get a fresh link."
  } : {
    pill:"Xác minh nhanh", gT:"Trả lời đúng <em>3</em> câu để đi tiếp", gS:"Chạm vào đáp án đúng trên vòng tròn. Chỉ mất vài giây thôi.",
    ok:"Chính xác!", bad:"Chưa đúng, thử câu tiếp theo", lock:"Sai nhiều quá. Nghỉ chút nhé:", s:"s", unlocked:"Mở khoá rồi! Đang chuyển tới link…",
    go:"Đi tiếp", gF:"Bước này giúp chặn bot lướt qua link.",
    kT:"Mã <em>key</em> của bạn đây", kS:"Mã dùng một lần. Sao chép rồi gửi cho bot nhé.", top:"VÉ NHẬN ĐIỂM", lbl:"MÃ KEY CỦA BẠN",
    copy:"Sao chép mã key", copied:"Đã sao chép mã!", nocopy:"Nhấn giữ mã để sao chép", open:"Mở bot",
    s1:"Bấm <b>Sao chép mã key</b>.", s2:"Mở bot và gõ lệnh <b>/getkey</b>.", s3:"Dán mã vào chat để nhận <b>+3 điểm</b>.",
    kF:"Dùng 1 lần • hiệu lực 30 phút • chỉ dùng được cho tài khoản Telegram đã tạo link.",
    wait:"Mở khoá sau", noGate:"Hãy bắt đầu từ link bot gửi cho bạn", noGateS:"Trang này chỉ hiện key sau khi bạn qua bước xác minh nhanh và vượt xong link. Quay lại Telegram và dùng /vuotlink nhé.",
    eT:"Link này không hợp lệ", eS:"Quay lại Telegram và dùng /vuotlink để lấy link mới."
  };
  document.documentElement.lang = en ? "en" : "vi";
  var $ = function(id){ return document.getElementById(id); };
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function html(el, s){ el.innerHTML = s; }   /* chỉ nhận chuỗi cố định trong T, không bao giờ chèn dữ liệu từ URL */

  function safeLink(s){
    try{
      var u = new URL(s);
      if(u.protocol !== "https:") return null;
      if(!/^([a-z0-9-]+\.)*link4m\.(co|com)$/i.test(u.hostname)) return null;
      return u.href;
    }catch(e){ return null; }
  }
  /* băng chữ chạy dưới đáy */
  var phrase = en ? "QUICK CHECK  ✦  LINK  ✦  KEY  ✦  POINTS  ✦  " : "XÁC MINH  ✦  VƯỢT LINK  ✦  LẤY KEY  ✦  NHẬN ĐIỂM  ✦  ";
  var tr = $("track"); for(var i=0;i<2;i++){ var sp = document.createElement("span"); sp.textContent = new Array(7).join(phrase); tr.appendChild(sp); }

  var mode = !okKey ? "err" : (G ? "gate" : "key");
  var gateUrl = null;
  if(mode === "gate"){ gateUrl = safeLink(G); if(!gateUrl) mode = "err"; }
  $("pill").textContent = T.pill;

  /* ---------------- hiệu ứng giấy ---------------- */
  var fx = $("fx"), cx = fx.getContext("2d"), W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2), bits = [];
  function fit(){ W = fx.width = innerWidth * dpr; H = fx.height = innerHeight * dpr; }
  fit(); addEventListener("resize", fit);
  var cols = ["#ff5a36","#ffc928","#5ab8ff","#34d6a0","#ff9ec0","#17130d"];
  function burst(x, y, n){
    if(reduce) return;
    for(var i=0;i<n;i++){
      var a = Math.random()*6.283, v = (Math.random()*8+3)*dpr;
      bits.push({x:x*dpr,y:y*dpr,vx:Math.cos(a)*v,vy:Math.sin(a)*v-5*dpr,r:(Math.random()*6+4)*dpr,c:cols[i%cols.length],shape:i%3,rot:Math.random()*6,vr:(Math.random()-.5)*.35,life:1});
    }
  }
  function frame(){
    cx.clearRect(0,0,W,H);
    for(var i=bits.length-1;i>=0;i--){
      var b = bits[i]; b.vy += .28*dpr; b.vx *= .99; b.x += b.vx; b.y += b.vy; b.rot += b.vr; b.life -= .008;
      if(b.life <= 0 || b.y > H + 40){ bits.splice(i,1); continue; }
      cx.save(); cx.translate(b.x,b.y); cx.rotate(b.rot); cx.fillStyle = b.c; cx.strokeStyle = "#17130d"; cx.lineWidth = 2*dpr;
      if(b.shape === 0){ cx.beginPath(); cx.arc(0,0,b.r/1.6,0,6.283); cx.fill(); cx.stroke(); }
      else if(b.shape === 1){ cx.fillRect(-b.r/1.4,-b.r/2.4,b.r*1.4,b.r*.8); cx.strokeRect(-b.r/1.4,-b.r/2.4,b.r*1.4,b.r*.8); }
      else { cx.beginPath(); for(var k=0;k<10;k++){ var rr = k%2 ? b.r/3 : b.r/1.2, an = k*Math.PI/5; cx.lineTo(Math.cos(an)*rr, Math.sin(an)*rr); } cx.closePath(); cx.fill(); cx.stroke(); }
      cx.restore();
    }
    requestAnimationFrame(frame);
  }
  if(!reduce) frame();

  var toastT;
  function toast(msg){ var t = $("toast"); t.textContent = msg; t.classList.add("on"); clearTimeout(toastT); toastT = setTimeout(function(){ t.classList.remove("on"); }, 1900); }

  /* =============== CHẾ ĐỘ CỔNG =============== */
  if(mode === "gate"){
    $("gate").hidden = false;
    html($("gTitle"), T.gT); $("gSub").textContent = T.gS; $("gFoot").textContent = T.gF;
    var dial = $("dial"), core = $("core"), qEl = $("q"), stat = $("gStatus"), lives = $("lives").children;
    var C = 2*Math.PI*44, SEG = C/3, arcs = [];
    for(var i=0;i<NEED;i++){
      var c = document.createElementNS("http://www.w3.org/2000/svg","circle");
      c.setAttribute("class","arc"); c.setAttribute("cx",50); c.setAttribute("cy",50); c.setAttribute("r",44);
      c.setAttribute("stroke-dasharray",(SEG-11)+" "+(C-(SEG-11)));
      c.setAttribute("transform","rotate("+(-90+i*120+4)+" 50 50)");
      $("arcs").appendChild(c); arcs.push(c);
    }
    var pos = [-135,-45,135,45], opts = [];
    for(var i=0;i<4;i++){
      var b = document.createElement("button"); b.type = "button"; b.className = "opt";
      var ang = pos[i]*Math.PI/180;
      b.style.left = (50 + 35*Math.cos(ang)) + "%"; b.style.top = (50 + 35*Math.sin(ang)) + "%";
      dial.appendChild(b); opts.push(b);
    }
    var solved = 0, hearts = 3, answer = 0, busy = false;
    function rnd(a,b){ return a + Math.floor(Math.random()*(b-a+1)); }
    function newQ(){
      var a, b, text;
      if(Math.random() < .5){ a = rnd(2,9); b = rnd(3,9); answer = a*b; text = a+" × "+b; }
      else { a = rnd(11,49); b = rnd(11,49); answer = a+b; text = a+" + "+b; }
      qEl.textContent = text;
      var set = {}; set[answer] = 1; var list = [answer], guard = 0;
      while(list.length < 4 && guard++ < 60){
        var d = rnd(1,10) * (Math.random()<.5 ? -1 : 1), v = answer + d;
        if(Math.random() < .25 && answer > 9){ var s = String(answer).split("").reverse().join(""); v = parseInt(s,10); }
        if(v > 0 && !set[v]){ set[v] = 1; list.push(v); }
      }
      list.sort(function(){ return Math.random()-.5; });
      opts.forEach(function(o,i){ o.textContent = list[i]; o.dataset.v = list[i]; o.className = "opt"; });
    }
    function paintLives(){ for(var i=0;i<3;i++) lives[i].className = i < hearts ? "" : "off"; }
    function pass(){
      dial.classList.add("done"); core.className = "core ok"; qEl.textContent = "✓";
      html(stat, "<b>"+T.unlocked+"</b>");
      try{ localStorage.setItem(STORE, JSON.stringify({k:KEY, t:Date.now()})); }catch(e){}
      var r = dial.getBoundingClientRect(); burst(r.left + r.width/2, r.top + r.height/2, 110);
      var go = $("go"); go.hidden = false; go.href = gateUrl; go.textContent = T.go + "  →";
      setTimeout(function(){ location.assign(gateUrl); }, 1700);
    }
    function lockOut(){
      dial.classList.add("locked"); var s = LOCK_S;
      (function tick(){
        html(stat, T.lock + " <b>"+s+T.s+"</b>");
        if(s-- > 0){ setTimeout(tick, 1000); return; }
        dial.classList.remove("locked"); hearts = 3; paintLives(); stat.textContent = ""; core.className = "core"; busy = false; newQ();
      })();
    }
    opts.forEach(function(o){
      o.addEventListener("click", function(){
        if(busy) return; busy = true;
        if(parseInt(o.dataset.v,10) === answer){
          o.classList.add("right"); arcs[solved].classList.add("on"); solved++; core.className = "core ok";
          if(solved >= NEED){ pass(); return; }
          html(stat, "<b>"+T.ok+"</b> "+solved+"/"+NEED);
          setTimeout(function(){ core.className = "core"; newQ(); busy = false; }, 650);
        } else {
          o.classList.add("wrong"); core.className = "core bad"; hearts--; paintLives();
          if(hearts <= 0){ lockOut(); return; }
          stat.textContent = T.bad;
          setTimeout(function(){ core.className = "core"; newQ(); busy = false; }, 650);
        }
      });
    });
    paintLives(); newQ();
  }

  /* =============== CHẾ ĐỘ KEY =============== */
  if(mode === "key"){
    $("keyv").hidden = false;
    html($("kTitle"), T.kT); $("kSub").textContent = T.kS; $("tkTop").textContent = T.top; $("tkLbl").textContent = T.lbl;
    html($("steps"), "<li><span>"+T.s1+"</span></li><li><span>"+T.s2+"</span></li><li><span>"+T.s3+"</span></li>");
    $("kFoot").textContent = T.kF; $("copy").textContent = "⧉  " + T.copy;
    if(okBot){ var a = $("bot"); a.href = "https://t.me/" + BOT; a.textContent = "✈  " + T.open + " @" + BOT; a.hidden = false; }
    var keyEl = $("key");

    function drawMask(){
      keyEl.textContent = "";
      KEY.split("").forEach(function(c){ var d = document.createElement("span"); if(c === "-"){ d.className = "ch dash"; d.textContent = "-"; } else { d.className = "ch mask"; d.textContent = "•"; } keyEl.appendChild(d); });
    }
    function reveal(){
      $("lockMsg").hidden = true; $("copy").hidden = false; keyEl.textContent = "";
      var cells = [];
      KEY.split("").forEach(function(c){ var d = document.createElement("span"); if(c === "-"){ d.className = "ch dash"; d.textContent = "-"; } else { d.className = "ch"; d.style.visibility = "hidden"; d.textContent = c; cells.push(d); } keyEl.appendChild(d); });
      keyEl.setAttribute("aria-label", KEY);
      cells.forEach(function(d, i){ setTimeout(function(){ d.style.visibility = "visible"; d.classList.add("set"); }, reduce ? 0 : 90*i); });
      setTimeout(function(){ var r = keyEl.getBoundingClientRect(); burst(r.left + r.width/2, r.top, 80); }, reduce ? 0 : 90*cells.length + 120);
    }
    function lockedView(txt, sub){ drawMask(); $("kTitle").textContent = txt; $("kSub").textContent = sub; $("steps").hidden = true; $("kFoot").hidden = true; $("stamp").textContent = "🔒"; $("bot").hidden = true; }

    var st = null, storeOk = true;
    try{ localStorage.setItem("tb_probe","1"); localStorage.removeItem("tb_probe"); st = JSON.parse(localStorage.getItem(STORE) || "null"); }catch(e){ storeOk = false; }
    var elapsed = st && st.k === KEY ? Date.now() - st.t : -1;
    if(storeOk && (elapsed < 0 || elapsed > GATE_TTL)){
      lockedView(T.noGate, T.noGateS);
    } else if(storeOk && elapsed < WAIT_MS){
      drawMask(); $("lockMsg").hidden = false; var fg = $("lockFg");
      (function tick(){
        var e2 = Date.now() - st.t, rem = WAIT_MS - e2;
        if(rem <= 0){ reveal(); return; }
        $("lockTxt").textContent = T.wait + " " + Math.ceil(rem/1000) + T.s;
        fg.style.strokeDashoffset = String(125.66 * (1 - Math.min(1, e2 / WAIT_MS)));
        setTimeout(tick, 250);
      })();
    } else { reveal(); }

    function fallbackCopy(text){
      var ta = document.createElement("textarea"); ta.value = text; ta.setAttribute("readonly","");
      ta.style.cssText = "position:fixed;top:-1000px;opacity:0"; document.body.appendChild(ta);
      ta.select(); ta.setSelectionRange(0, text.length); var ok = false;
      try{ ok = document.execCommand("copy"); }catch(e){} document.body.removeChild(ta); return ok;
    }
    $("copy").addEventListener("click", function(){
      var r = $("copy").getBoundingClientRect();
      var done = function(ok){ if(ok){ toast(T.copied); burst(r.left + r.width/2, r.top, 60); } else toast(T.nocopy); };
      if(navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(KEY).then(function(){ done(true); }, function(){ done(fallbackCopy(KEY)); });
      else done(fallbackCopy(KEY));
    });
  }

  /* =============== LỖI =============== */
  if(mode === "err"){
    $("err").hidden = false; $("eTitle").textContent = T.eT; $("eSub").textContent = T.eS;
  }
})();
</script>
</body>
</html>
'''


HEADERS: Dict[str, str] = {
    "User-Agent": (
        "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/159.0.0.0 Mobile Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
    "Accept-Encoding": "gzip, deflate",
    "Content-Type": "application/json",
    "sec-ch-ua-platform": '"Android"',
    "sec-ch-ua": '"Google Chrome";v="159", "Not/A)Brand";v="8", "Chromium";v="159"',
    "sec-ch-ua-mobile": "?1",
    "save-data": "on",
    "x-requested-with": "XMLHttpRequest",
    "sec-fetch-site": "same-origin",
    "sec-fetch-mode": "cors",
    "sec-fetch-dest": "empty",
    "accept-language": "vi-VN,vi;q=0.9,en-VN;q=0.8,en;q=0.7,fr-FR;q=0.6,fr;q=0.5,en-US;q=0.4",
    "priority": "u=1, i",
    "Origin": "https://tikfollowers.com",
    "Referer": "https://tikfollowers.com/",
}
# Cookie đi qua cookie-jar của session (tự cập nhật Set-Cookie). Có thể dán thêm cf_clearance: "a=1; b=2"
TIK_COOKIE: str = os.getenv("TIK_COOKIE", "request_binding=pJggy1wCQmY-ay9k4wZyBg")
TIK_PROXY: str = os.getenv("TIK_PROXY", "").strip()   # ví dụ http://user:pass@host:port
API_RETRIES: int = 3
FOLLOW_VERIFY_DELAY: int = int(os.getenv("FOLLOW_VERIFY_DELAY", "180"))  # 0 = không kiểm tra lại số follow thực


class UpstreamBlocked(RuntimeError):
    """Máy chủ buff chặn kết nối (Cloudflare/403/429/503)."""


HTTP_CLIENT_KIND: str = "requests"


def make_http_session() -> Any:
    """Ưu tiên curl_cffi (giả lập TLS của Chrome thật, tránh bị Cloudflare chặn); không có thì dùng requests."""
    global HTTP_CLIENT_KIND
    try:
        from curl_cffi import requests as cffi_requests  # type: ignore
        sess: Any = cffi_requests.Session(impersonate="chrome")
        HTTP_CLIENT_KIND = "curl_cffi"
    except Exception:
        sess = requests.Session()
        HTTP_CLIENT_KIND = "requests"
    if TIK_PROXY:
        sess.proxies = {"http": TIK_PROXY, "https": TIK_PROXY}
    for part in TIK_COOKIE.split(";"):
        if "=" in part:
            name, val = part.strip().split("=", 1)
            try:
                sess.cookies.set(name.strip(), val.strip(), domain="tikfollowers.com")
            except Exception:
                pass
    return sess


VIP_PLANS: Dict[str, Dict[str, Any]] = {
    "week": {
        "key": "week",
        "title": "VIP 1 Tuần",
        "price_text": "15.000đ (15k)",
        "price_vnd": 15000,
        "days": 7,
    },
    "month": {
        "key": "month",
        "title": "VIP 1 Tháng",
        "price_text": "30.000đ (30k)",
        "price_vnd": 30000,
        "days": 30,
    },
    "year": {
        "key": "year",
        "title": "VIP 1 Năm",
        "price_text": "150.000đ (150k)",
        "price_vnd": 150000,
        "days": 365,
    },
}

MENU_ICONS: List[str] = ["🚀", "⚡", "💎", "🔥", "✨", "👑", "🎯", "🌟"]


def progress_bar(pct: float, width: int = 10) -> str:
    pct = max(0.0, min(100.0, float(pct)))
    filled = int(round(width * pct / 100.0))
    return "▰" * filled + "▱" * (width - filled)


def fmt_mmss(sec: float) -> str:
    sec = max(0, int(sec))
    h, rem = divmod(sec, 3600)
    m, sc = divmod(rem, 60)
    return f"{h}:{m:02d}:{sc:02d}" if h else f"{m:02d}:{sc:02d}"


def menu_header(frame_idx: int = 0) -> str:
    """Tiêu đề menu: 2 icon xoay vòng + thanh sáng chạy ngang (mỗi frame lệch 1 ô)."""
    n = len(MENU_ICONS)
    a = MENU_ICONS[frame_idx % n]
    b = MENU_ICONS[(frame_idx + 4) % n]
    bar = "".join("▰" if (j - frame_idx) % 10 < 3 else "▱" for j in range(10))
    return f"{a} <b>T I K B O T   P R O</b> {b}\n<code>{bar}</code>"


MENU_LOADING_STEPS: List[Tuple[str, int, str]] = [
    ("🌑", 0, "Đang khởi tạo menu"),
    ("🌒", 20, "Kết nối máy chủ"),
    ("🌓", 45, "Đồng bộ VIP & điểm"),
    ("🌔", 70, "Nạp dữ liệu buff"),
    ("🌕", 90, "Hoàn tất giao diện"),
    ("🚀", 100, "Sẵn sàng!"),
]
LOADING_FRAMES: List[str] = [
    f"{icon} <b>{txt}</b>\n<code>{progress_bar(pct)}</code> {pct}%"
    for icon, pct, txt in MENU_LOADING_STEPS
]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(threadName)s | %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger("TikBotProV4")


# ==============================================================================
# CÁC LỚP DỮ LIỆU (DATACLASSES)
# ==============================================================================

@dataclass
class AutoJob:
    by: str
    next_at: float
    runs: int = 0
    total_added: int = 0
    last_status: str = "pending"
    created_at: float = field(default_factory=time.time)
    owner_id: int = 0
    mode: str = "auto"      # "auto" = chạy mãi | "fixed" = /folocd (đủ goal thì dừng)
    goal: int = 0
    chat_id: int = 0        # nơi có tin nhắn đồng hồ đếm ngược
    msg_id: int = 0
    kind: str = "fl"        # "fl" | "like" | "save" | "views"  (key job = "kind:aweme_id" nếu khác fl)
    url: str = ""           # link video gốc (chỉ cho like/save/views)

    def feature(self) -> str:
        """Khóa tính năng (cho bảo trì): fl -> auto / folocd, còn lại theo kind."""
        if self.kind == "fl":
            return "folocd" if self.is_fixed() else "auto"
        return self.kind

    def disp(self, key: str) -> str:
        return job_label(self.kind, key)

    def unit(self) -> str:
        return "fl" if self.kind == "fl" else ENGAGE_SERVICES.get(self.kind, {}).get("unit", self.kind)

    def is_fixed(self) -> bool:
        return self.mode == "fixed" and self.goal > 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "by": self.by,
            "next_at": self.next_at,
            "runs": self.runs,
            "total_added": self.total_added,
            "last_status": self.last_status,
            "created_at": self.created_at,
            "owner_id": self.owner_id,
            "mode": self.mode,
            "goal": self.goal,
            "chat_id": self.chat_id,
            "msg_id": self.msg_id,
            "kind": self.kind,
            "url": self.url,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any], now: float) -> "AutoJob":
        return cls(
            by=str(data.get("by", "")),
            next_at=float(data.get("next_at", now)),
            runs=int(data.get("runs", 0)),
            total_added=int(data.get("total_added", 0)),
            last_status=str(data.get("last_status", "pending")),
            created_at=float(data.get("created_at", now)),
            owner_id=int(data.get("owner_id", 0)),
            mode=str(data.get("mode", "auto")) if str(data.get("mode", "auto")) in ("auto", "fixed") else "auto",
            goal=int(data.get("goal", 0) or 0),
            chat_id=int(data.get("chat_id", 0) or 0),
            msg_id=int(data.get("msg_id", 0) or 0),
            kind=str(data.get("kind", "fl")) if str(data.get("kind", "fl")) in ("fl", "like", "save", "views") else "fl",
            url=str(data.get("url", "") or ""),
        )


@dataclass
class BotStats:
    manual_requests: int = 0
    manual_success: int = 0
    manual_cooldown: int = 0
    manual_not_found: int = 0
    manual_errors: int = 0
    auto_runs: int = 0
    auto_added_total: int = 0
    manual_added_total: int = 0
    verify_clicks: int = 0
    bills_submitted: int = 0
    bills_approved: int = 0
    bills_rejected: int = 0
    referrals_completed: int = 0
    checkins_total: int = 0
    reports_submitted: int = 0

    def to_dict(self) -> Dict[str, int]:
        return {k: getattr(self, k) for k in self.__dataclass_fields__}

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "BotStats":
        return cls(**{k: int(data.get(k, 0)) for k in cls.__dataclass_fields__})


@dataclass
class UserProfile:
    user_id: int
    username: str = ""
    full_name: str = ""
    points: int = 0
    vip_until: float = 0.0
    ref_code: str = ""
    referred_by: Optional[int] = None
    referral_count: int = 0
    last_checkin_date_vn: str = ""
    language: str = "vi"
    created_at: float = field(default_factory=time.time)
    updated_at: float = field(default_factory=time.time)

    def is_vip(self, now: Optional[float] = None) -> bool:
        return self.vip_until > (time.time() if now is None else now)

    def to_dict(self) -> Dict[str, Any]:
        return {k: getattr(self, k) for k in self.__dataclass_fields__}

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "UserProfile":
        ref_by_raw = data.get("referred_by")
        return cls(
            user_id=int(data.get("user_id", 0)),
            username=str(data.get("username", "")),
            full_name=str(data.get("full_name", "")),
            points=int(data.get("points", 0)),
            vip_until=float(data.get("vip_until", 0.0)),
            ref_code=str(data.get("ref_code", "")),
            referred_by=int(ref_by_raw) if ref_by_raw is not None else None,
            referral_count=int(data.get("referral_count", 0)),
            last_checkin_date_vn=str(data.get("last_checkin_date_vn", "")),
            language=str(data.get("language", "vi")) if str(data.get("language", "vi")) in ("vi", "en") else "vi",
            created_at=float(data.get("created_at", time.time())),
            updated_at=float(data.get("updated_at", time.time())),
        )


@dataclass
class PaymentSetup:
    qr_file_id: str = ""
    memo: str = ""
    bank_name: str = ""
    account_no: str = ""
    account_holder: str = ""
    updated_by: int = 0
    updated_at: float = 0.0

    def is_configured(self) -> bool:
        return bool(self.qr_file_id.strip())

    def to_dict(self) -> Dict[str, Any]:
        return {k: getattr(self, k) for k in self.__dataclass_fields__}

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PaymentSetup":
        return cls(
            qr_file_id=str(data.get("qr_file_id", "")),
            memo=str(data.get("memo", "")),
            bank_name=str(data.get("bank_name", "")),
            account_no=str(data.get("account_no", "")),
            account_holder=str(data.get("account_holder", "")),
            updated_by=int(data.get("updated_by", 0)),
            updated_at=float(data.get("updated_at", 0.0)),
        )


@dataclass
class VipOrder:
    order_code: str
    user_id: int
    plan_key: str
    plan_title: str
    price_text: str
    days: int
    memo_text: str
    status: str = "waiting_bill"
    created_at: float = field(default_factory=time.time)
    expires_at: float = field(default_factory=lambda: time.time() + ORDER_EXPIRE_SECONDS)

    def to_dict(self) -> Dict[str, Any]:
        return {k: getattr(self, k) for k in self.__dataclass_fields__}

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "VipOrder":
        return cls(
            order_code=str(data.get("order_code", "")),
            user_id=int(data.get("user_id", 0)),
            plan_key=str(data.get("plan_key", "week")),
            plan_title=str(data.get("plan_title", "VIP 1 Tuần")),
            price_text=str(data.get("price_text", "15.000đ")),
            days=int(data.get("days", 7)),
            memo_text=str(data.get("memo_text", "")),
            status=str(data.get("status", "waiting_bill")),
            created_at=float(data.get("created_at", time.time())),
            expires_at=float(data.get("expires_at", time.time() + ORDER_EXPIRE_SECONDS)),
        )


@dataclass
class VipBill:
    bill_id: str
    order_code: str
    user_id: int
    user_tag: str
    plan_key: str
    plan_title: str
    days: int
    price_text: str
    photo_file_id: str
    ocr_confidence: float
    ocr_notes: str
    code_matched: bool = False
    status: str = "pending"
    created_at: float = field(default_factory=time.time)
    reviewed_by: Optional[int] = None
    reviewed_at: Optional[float] = None
    admin_chat_id: Optional[int] = None
    admin_message_id: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        return {k: getattr(self, k) for k in self.__dataclass_fields__}

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "VipBill":
        return cls(
            bill_id=str(data.get("bill_id", "")),
            order_code=str(data.get("order_code", "")),
            user_id=int(data.get("user_id", 0)),
            user_tag=str(data.get("user_tag", "")),
            plan_key=str(data.get("plan_key", "week")),
            plan_title=str(data.get("plan_title", "VIP 1 Tuần")),
            days=int(data.get("days", 7)),
            price_text=str(data.get("price_text", "15.000đ")),
            photo_file_id=str(data.get("photo_file_id", "")),
            ocr_confidence=float(data.get("ocr_confidence", 0.0)),
            ocr_notes=str(data.get("ocr_notes", "")),
            code_matched=bool(data.get("code_matched", False)),
            status=str(data.get("status", "pending")),
            created_at=float(data.get("created_at", time.time())),
            reviewed_by=int(data["reviewed_by"]) if data.get("reviewed_by") is not None else None,
            reviewed_at=float(data["reviewed_at"]) if data.get("reviewed_at") is not None else None,
            admin_chat_id=int(data["admin_chat_id"]) if data.get("admin_chat_id") is not None else None,
            admin_message_id=int(data["admin_message_id"]) if data.get("admin_message_id") is not None else None,
        )


@dataclass
class BugReport:
    report_id: str
    user_id: int
    user_tag: str
    content: str
    photo_file_id: str = ""
    created_at: float = field(default_factory=time.time)
    status: str = "open"

    def to_dict(self) -> Dict[str, Any]:
        return {k: getattr(self, k) for k in self.__dataclass_fields__}

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "BugReport":
        return cls(
            report_id=str(data.get("report_id", "")),
            user_id=int(data.get("user_id", 0)),
            user_tag=str(data.get("user_tag", "")),
            content=str(data.get("content", "")),
            photo_file_id=str(data.get("photo_file_id", "")),
            created_at=float(data.get("created_at", time.time())),
            status=str(data.get("status", "open")),
        )


# ==============================================================================
# TIỆN ÍCH CHUNG
# ==============================================================================

def utc_now_str() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def vn_now() -> datetime:
    return datetime.now(VN_TZ)


def format_ts_vn(ts: float) -> str:
    if ts <= 0:
        return "Không có"
    return datetime.fromtimestamp(ts, tz=VN_TZ).strftime("%d/%m/%Y %H:%M:%S")


def esc(val: Any) -> str:
    return html.escape(str(val or ""), quote=False)


def normalize_username(raw: str) -> str:
    return raw.strip().lstrip("@").strip()


def is_valid_tiktok_username(username: str) -> bool:
    return bool(USERNAME_PATTERN.match(username))


def is_tiktok_video_url(url: str) -> bool:
    return bool(url) and bool(VIDEO_URL_PATTERN.match(url.strip()))


def job_label(kind: str, key: str) -> str:
    """Tên hiển thị của 1 job: @username (follow) hoặc video …123456 (like/yêu thích/view)."""
    if kind == "fl" or ":" not in key:
        return f"@{key}"
    return f"video …{key.split(':', 1)[1][-6:]}"


def parse_chat_id(val: Any) -> Any:
    if isinstance(val, int):
        return val
    s = str(val).strip()
    if not s:
        return None
    if (s.startswith("-") and s[1:].isdigit()) or s.isdigit():
        return int(s)
    return s


def safe_json_load(path: Path) -> Optional[Dict[str, Any]]:
    if not path.exists():
        return None
    try:
        raw = path.read_text(encoding="utf-8").strip()
        if not raw:
            return None
        parsed = json.loads(raw)
        return parsed if isinstance(parsed, dict) else None
    except Exception as exc:
        logger.warning("Không thể đọc JSON từ %s: %s", path, exc)
        return None


def safe_json_write(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    tmp_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp_path.replace(path)


def generate_order_code(existing_codes: Set[str]) -> str:
    for _ in range(50):
        code = "".join(secrets.choice(ORDER_CODE_ALPHABET) for _ in range(ORDER_CODE_LENGTH))
        if code not in existing_codes:
            return code
    return "".join(secrets.choice(string.ascii_uppercase + string.digits) for _ in range(ORDER_CODE_LENGTH))


def analyze_bank_bill_bytes(image_bytes: bytes, expected_code: str = "") -> Tuple[bool, bool, float, str]:
    """
    Phân tích ảnh bill ngân hàng và đối chiếu mã chuyển khoản 6 ký tự.
    Trả về: (is_valid_bill, code_matched, confidence, notes)
    """
    if not image_bytes or len(image_bytes) < 1024:
        return False, False, 0.05, "Ảnh quá nhỏ hoặc rỗng"
    is_jpeg = image_bytes.startswith(b"\xff\xd8\xff")
    is_png = image_bytes.startswith(b"\x89PNG\r\n\x1a\n")
    is_webp = image_bytes[:4] == b"RIFF" and image_bytes[8:12] == b"WEBP"
    if not (is_jpeg or is_png or is_webp):
        return False, False, 0.15, "Định dạng ảnh không hợp lệ"

    ocr_text = ""
    aspect_ok = True
    try:
        from PIL import Image  # type: ignore

        img = Image.open(io.BytesIO(image_bytes))
        w, h = img.size
        if w < 200 or h < 200:
            return False, False, 0.20, f"Kích thước ảnh nhỏ ({w}x{h})"
        aspect = h / max(1, w)
        aspect_ok = 0.7 <= aspect <= 3.5
        try:
            import pytesseract  # type: ignore

            ocr_text = pytesseract.image_to_string(img.convert("L"), lang="vie+eng") or ""
        except Exception:
            ocr_text = ""
    except Exception:
        aspect_ok = True

    code_upper = expected_code.strip().upper()
    if ocr_text.strip():
        low = ocr_text.lower()
        upper = ocr_text.upper()
        keywords = [
            "chuyển khoản", "giao dịch", "thành công", "ngân hàng", "bank",
            "vietcombank", "vcb", "mbbank", "mb", "techcombank", "tcb", "acb",
            "bidv", "agribank", "vpbank", "tpbank", "momo", "zalopay",
            "vnd", "số tiền", "nội dung", "transfer", "mã giao dịch",
        ]
        hits = [kw for kw in keywords if kw in low]
        code_found = bool(code_upper and code_upper in re.sub(r"[^A-Z0-9]", "", upper))
        conf = min(0.99, 0.30 + 0.10 * len(hits) + (0.35 if code_found else 0.0))
        if code_found and len(hits) >= 1:
            return True, True, conf, f"OCR khớp mã {code_upper} & từ khóa: {', '.join(hits[:4])}"
        if len(hits) >= 2:
            if code_upper:
                return True, False, conf, f"Có từ khóa bill ({', '.join(hits[:4])}), chưa thấy rõ mã {code_upper}"
            return True, False, conf, f"OCR khớp: {', '.join(hits[:5])}"
        if code_found:
            return True, True, conf, f"OCR thấy đúng mã {code_upper}"
        return False, False, conf, f"OCR thiếu từ khóa bill & chưa thấy mã {code_upper}"

    size_kb = len(image_bytes) / 1024.0
    if aspect_ok and size_kb >= 15.0:
        return True, False, 0.65, f"Ảnh bill hợp lệ ({size_kb:.1f} KB, server chưa cài Tesseract OCR — gửi Admin duyệt)"
    return False, False, 0.35, f"Ảnh mờ/nhỏ ({size_kb:.1f} KB)"


# ==============================================================================
# LƯU TRỮ SQLITE AUDIT & REFERRAL
# ==============================================================================

class AuditStore:
    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.lock = threading.Lock()
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), timeout=30)
        conn.execute("PRAGMA journal_mode=WAL;")
        return conn

    def _init_db(self) -> None:
        with self.lock:
            with self._connect() as conn:
                conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS audit_events (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        ts REAL NOT NULL,
                        user_id INTEGER NOT NULL,
                        event_type TEXT NOT NULL,
                        detail TEXT NOT NULL
                    )
                    """
                )
                conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS referral_pairs (
                        referee_id INTEGER PRIMARY KEY,
                        referrer_id INTEGER NOT NULL,
                        ref_code TEXT NOT NULL,
                        reward_points INTEGER NOT NULL,
                        created_at REAL NOT NULL
                    )
                    """
                )
                conn.commit()

    def log_event(self, user_id: int, event_type: str, detail: str) -> None:
        with self.lock:
            try:
                with self._connect() as conn:
                    conn.execute(
                        "INSERT INTO audit_events (ts, user_id, event_type, detail) VALUES (?, ?, ?, ?)",
                        (time.time(), int(user_id), str(event_type), str(detail)),
                    )
                    conn.commit()
            except Exception as exc:
                logger.warning("Audit log lỗi: %s", exc)

    def has_referral(self, referee_id: int) -> bool:
        with self.lock:
            try:
                with self._connect() as conn:
                    row = conn.execute(
                        "SELECT 1 FROM referral_pairs WHERE referee_id = ?",
                        (int(referee_id),),
                    ).fetchone()
                    return row is not None
            except Exception:
                return False

    def record_referral(self, referee_id: int, referrer_id: int, ref_code: str, reward_points: int) -> bool:
        with self.lock:
            try:
                with self._connect() as conn:
                    conn.execute(
                        """
                        INSERT INTO referral_pairs (referee_id, referrer_id, ref_code, reward_points, created_at)
                        VALUES (?, ?, ?, ?, ?)
                        """,
                        (int(referee_id), int(referrer_id), str(ref_code), int(reward_points), time.time()),
                    )
                    conn.commit()
                    return True
            except sqlite3.IntegrityError:
                return False
            except Exception as exc:
                logger.warning("Lỗi ghi referral: %s", exc)
                return False


# ==============================================================================
# LỚP CHÍNH: TIKBOT PRO v4.1
# ==============================================================================

class TikBotPro:
    def __init__(self) -> None:
        self.bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")
        self.lock = threading.Lock()
        self.pool = ThreadPoolExecutor(max_workers=MAX_WORKERS)
        self.session = make_http_session()
        self._token_lock = threading.Lock()
        self._alert_ts: Dict[str, float] = {}
        self.audit = AuditStore(SQLITE_DB_FILE)

        self.token: str = ""
        self.token_exp: float = 0.0
        self.bot_username_cache: str = BOT_USERNAME

        self.auto_jobs: Dict[str, AutoJob] = self.load_auto_jobs()
        self.stats: BotStats = self.load_stats()
        self.verified_users: Dict[str, Dict[str, Any]] = self.load_verified_users()
        self.group_ids: Dict[str, Any] = self.load_group_ids()
        self.payment_setup: PaymentSetup = self.load_payment_setup()
        self.users: Dict[str, UserProfile] = self.load_users()
        self.bills: Dict[str, VipBill] = self.load_bills()
        self.orders: Dict[str, VipOrder] = self.load_orders()
        self.reports: Dict[str, BugReport] = self.load_reports()
        self.allowed_chat_ids: Set[int] = self.load_allowed_chats()
        self._welcome_last: Dict[int, float] = {}
        self.maint: Set[str] = self.load_maint()
        self.vl: Dict[str, Any] = self.load_vl()
        self.key_wait: Dict[int, Dict[str, float]] = {}
        self.codes: Dict[str, Dict[str, Any]] = self.load_codes()
        self.code_wait: Dict[int, Dict[str, float]] = {}
        self._cmd_synced: Dict[int, str] = {}

        self.pending_actions: Dict[str, Dict[str, str]] = {}
        self.admin_setup_state: Dict[int, Dict[str, Any]] = {}
        self.user_bill_state: Dict[int, Dict[str, Any]] = {}
        self.user_report_state: Dict[int, Dict[str, Any]] = {}
        self._group_warn_ts: Dict[str, float] = {}
        self._countdown_last: Dict[str, float] = {}
        self._anim_active: Set[Tuple[int, int]] = set()

        self.register_commands_menu()
        self.register_handlers()
        self._start_background_threads()

    def _start_background_threads(self) -> None:
        threading.Thread(target=self.auto_loop, name="AutoLoopThread", daemon=True).start()
        threading.Thread(target=self._heartbeat_loop, name="HeartbeatThread", daemon=True).start()
        threading.Thread(target=self.countdown_loop, name="CountdownThread", daemon=True).start()
        self.start_key_server()

    def _heartbeat_loop(self) -> None:
        while True:
            time.sleep(300)
            try:
                with self.lock:
                    self.save_stats_locked()
                    self.save_users_locked()
                    self.save_bills_locked()
                    self.save_orders_locked()
                    self.save_reports_locked()
                logger.info(
                    "Heartbeat | users=%d | auto_jobs=%d | orders=%d | reports=%d",
                    len(self.users),
                    len(self.auto_jobs),
                    len(self.orders),
                    len(self.reports),
                )
            except Exception as exc:
                logger.warning("Heartbeat lỗi: %s", exc)

    def register_commands_menu(self) -> None:
        try:
            self.bot.set_my_commands(build_commands("vi", False), scope=BotCommandScopeDefault())
            for aid in ADMIN_IDS:
                try:
                    self.bot.set_my_commands(build_commands(self.get_user_lang(aid), True), scope=BotCommandScopeChat(chat_id=aid))
                except Exception:
                    pass
            self.bot.set_chat_menu_button(menu_button=MenuButtonCommands())
        except Exception as exc:
            logger.warning("Không thể đăng ký menu 3 gạch: %s", exc)

    def sync_user_commands(self, uid: int) -> None:
        """Đặt menu 3 gạch theo ngôn ngữ người dùng đã chọn (chỉ gọi API khi ngôn ngữ đổi)."""
        lang = self.get_user_lang(uid)
        with self.lock:
            if self._cmd_synced.get(uid) == lang:
                return
        try:
            self.bot.set_my_commands(build_commands(lang, self.is_admin(uid)), scope=BotCommandScopeChat(chat_id=uid))
            with self.lock:
                self._cmd_synced[uid] = lang
        except Exception as exc:
            logger.debug("Sync commands %s lỗi: %s", uid, exc)

    def get_bot_username(self) -> str:
        if self.bot_username_cache:
            return self.bot_username_cache
        try:
            me = self.bot.get_me()
            if me and me.username:
                self.bot_username_cache = me.username.strip()
                return self.bot_username_cache
        except Exception:
            pass
        return "your_bot"

    def load_group_ids(self) -> Dict[str, Any]:
        raw = safe_json_load(GROUPS_CONFIG_FILE) or {}
        out: Dict[str, Any] = {
            "group1": parse_chat_id(raw.get("group1", GROUP_1_DEFAULT_ID)),
            "group2": parse_chat_id(raw.get("group2", GROUP_2_DEFAULT_ID)),
        }
        for k in ("group1_url", "group2_url"):
            if k in raw:
                out[k] = str(raw.get(k) or "")
        return out

    def load_allowed_chats(self) -> Set[int]:
        raw = safe_json_load(ALLOWED_CHATS_FILE) or {}
        out: Set[int] = set()
        for v in raw.get("chats", []):
            try:
                out.add(int(v))
            except (TypeError, ValueError):
                pass
        return out

    def save_allowed_chats_locked(self) -> None:
        safe_json_write(ALLOWED_CHATS_FILE, {"chats": sorted(self.allowed_chat_ids)})

    def save_group_ids_locked(self) -> None:
        safe_json_write(GROUPS_CONFIG_FILE, self.group_ids)

    def load_payment_setup(self) -> PaymentSetup:
        raw = safe_json_load(PAYMENT_CONFIG_FILE)
        return PaymentSetup.from_dict(raw) if raw else PaymentSetup()

    def save_payment_setup_locked(self) -> None:
        safe_json_write(PAYMENT_CONFIG_FILE, self.payment_setup.to_dict())

    def load_auto_jobs(self) -> Dict[str, AutoJob]:
        raw = safe_json_load(AUTO_FILE) or {}
        now = time.time()
        jobs: Dict[str, AutoJob] = {}
        for k, v in raw.items():
            if isinstance(v, dict):
                target = normalize_username(str(k))
                if target:
                    jobs[target] = AutoJob.from_dict(v, now)
        return jobs

    def save_auto_jobs(self) -> None:
        safe_json_write(AUTO_FILE, {t: j.to_dict() for t, j in self.auto_jobs.items()})

    def load_stats(self) -> BotStats:
        raw = safe_json_load(STATS_FILE)
        return BotStats.from_dict(raw) if raw else BotStats()

    def save_stats_locked(self) -> None:
        safe_json_write(STATS_FILE, self.stats.to_dict())

    def load_verified_users(self) -> Dict[str, Dict[str, Any]]:
        return safe_json_load(VERIFY_FILE) or {}

    def save_verified_users_locked(self) -> None:
        safe_json_write(VERIFY_FILE, self.verified_users)

    def load_users(self) -> Dict[str, UserProfile]:
        raw = safe_json_load(USERS_DB_FILE) or {}
        out: Dict[str, UserProfile] = {}
        for k, v in raw.items():
            if isinstance(v, dict):
                prof = UserProfile.from_dict(v)
                if prof.user_id:
                    out[str(prof.user_id)] = prof
        return out

    def save_users_locked(self) -> None:
        safe_json_write(USERS_DB_FILE, {uid: p.to_dict() for uid, p in self.users.items()})

    def load_bills(self) -> Dict[str, VipBill]:
        raw = safe_json_load(BILLS_FILE) or {}
        out: Dict[str, VipBill] = {}
        for bid, v in raw.items():
            if isinstance(v, dict):
                bill = VipBill.from_dict(v)
                if bill.bill_id:
                    out[bill.bill_id] = bill
        return out

    def save_bills_locked(self) -> None:
        safe_json_write(BILLS_FILE, {bid: b.to_dict() for bid, b in self.bills.items()})

    def load_orders(self) -> Dict[str, VipOrder]:
        raw = safe_json_load(ORDERS_FILE) or {}
        out: Dict[str, VipOrder] = {}
        for code, v in raw.items():
            if isinstance(v, dict):
                order = VipOrder.from_dict(v)
                if order.order_code:
                    out[order.order_code] = order
        return out

    def save_orders_locked(self) -> None:
        safe_json_write(ORDERS_FILE, {code: o.to_dict() for code, o in self.orders.items()})

    def load_reports(self) -> Dict[str, BugReport]:
        raw = safe_json_load(REPORTS_FILE) or {}
        out: Dict[str, BugReport] = {}
        for rid, v in raw.items():
            if isinstance(v, dict):
                rep = BugReport.from_dict(v)
                if rep.report_id:
                    out[rep.report_id] = rep
        return out

    def save_reports_locked(self) -> None:
        safe_json_write(REPORTS_FILE, {rid: r.to_dict() for rid, r in self.reports.items()})

    def _generate_unique_ref_code_locked(self, user_id: int) -> str:
        existing = {p.ref_code for p in self.users.values() if p.ref_code}
        for _ in range(20):
            code = f"U{user_id}_{secrets.token_hex(3).upper()}"
            if code not in existing:
                return code
        return f"U{user_id}_{uuid.uuid4().hex[:8].upper()}"

    def ensure_user(self, u: User) -> UserProfile:
        key = str(u.id)
        with self.lock:
            prof = self.users.get(key)
            if prof is None:
                prof = UserProfile(
                    user_id=u.id,
                    username=u.username or "",
                    full_name=u.full_name or "",
                    ref_code=self._generate_unique_ref_code_locked(u.id),
                )
                self.users[key] = prof
                self.save_users_locked()
            else:
                changed = False
                if u.username and u.username != prof.username:
                    prof.username = u.username
                    changed = True
                if u.full_name and u.full_name != prof.full_name:
                    prof.full_name = u.full_name
                    changed = True
                if not prof.ref_code:
                    prof.ref_code = self._generate_unique_ref_code_locked(u.id)
                    changed = True
                if changed:
                    prof.updated_at = time.time()
                    self.save_users_locked()
            return UserProfile.from_dict(prof.to_dict())

    def is_admin(self, uid: int) -> bool:
        return int(uid) in ADMIN_IDS

    def is_vip_user(self, uid: int) -> bool:
        if self.is_admin(uid):
            return True
        with self.lock:
            prof = self.users.get(str(uid))
            return bool(prof and prof.is_vip())

    def add_points(self, uid: int, delta: int, reason: str = "") -> int:
        key = str(uid)
        with self.lock:
            prof = self.users.get(key)
            if prof is None:
                prof = UserProfile(user_id=uid, ref_code=self._generate_unique_ref_code_locked(uid))
                self.users[key] = prof
            prof.points = max(0, prof.points + int(delta))
            prof.updated_at = time.time()
            self.save_users_locked()
            bal = prof.points
        self.audit.log_event(uid, "points", f"delta={delta:+d} balance={bal} {reason}")
        return bal

    def grant_vip_days(self, uid: int, days: int, source: str = "bill") -> float:
        key = str(uid)
        now = time.time()
        with self.lock:
            prof = self.users.get(key)
            if prof is None:
                prof = UserProfile(user_id=uid, ref_code=self._generate_unique_ref_code_locked(uid))
                self.users[key] = prof
            base = prof.vip_until if prof.vip_until > now else now
            prof.vip_until = base + float(days) * 86400.0
            prof.updated_at = now
            self.save_users_locked()
            exp = prof.vip_until
        self.audit.log_event(uid, "vip_grant", f"days={days} source={source} exp={exp}")
        return exp

    def get_user_lang(self, uid: int) -> str:
        with self.lock:
            prof = self.users.get(str(uid))
            if prof and prof.language in ("vi", "en"):
                return prof.language
        return "vi"

    def _t(self, uid: int, vi: str, en: str) -> str:
        """Chọn chuỗi theo ngôn ngữ người dùng (không gọi khi đang giữ self.lock)."""
        return en if self.get_user_lang(uid) == "en" else vi

    def set_user_lang(self, uid: int, lang: str) -> str:
        lang = "en" if str(lang).lower().startswith("en") else "vi"
        key = str(uid)
        with self.lock:
            prof = self.users.get(key)
            if prof is None:
                prof = UserProfile(user_id=uid, ref_code=self._generate_unique_ref_code_locked(uid), language=lang)
                self.users[key] = prof
            else:
                prof.language = lang
                prof.updated_at = time.time()
            self.save_users_locked()
        self.audit.log_event(uid, "language", f"lang={lang}")
        self.pool.submit(self.sync_user_commands, uid)
        return lang

    def get_user_activity_summary(self, uid: int) -> Dict[str, Any]:
        with self.lock:
            user_jobs = [
                (target, AutoJob.from_dict(job.to_dict(), time.time()))
                for target, job in self.auto_jobs.items()
                if int(job.owner_id) == int(uid)
            ]
            total_auto_added = sum(j.total_added for _, j in user_jobs if j.kind == "fl")
            total_auto_runs = sum(j.runs for _, j in user_jobs)
            sys_auto_added = self.stats.auto_added_total
            sys_manual_added = self.stats.manual_added_total
            sys_auto_runs = self.stats.auto_runs
            sys_active_jobs = len(self.auto_jobs)
        return {
            "user_jobs": user_jobs,
            "total_auto_added": total_auto_added,
            "total_auto_runs": total_auto_runs,
            "sys_auto_added": sys_auto_added,
            "sys_manual_added": sys_manual_added,
            "sys_auto_runs": sys_auto_runs,
            "sys_active_jobs": sys_active_jobs,
        }

    def build_activity_text(self, u: User) -> str:
        lang = self.get_user_lang(u.id)
        summary = self.get_user_activity_summary(u.id)
        user_jobs = summary["user_jobs"]
        if lang == "en":
            header = (
                "📊 <b>YOUR BUFF ACTIVITY (/hoatdong)</b>\n"
                "━━━━━━━━━━━━━━━━━━━━\n"
                f"• Active auto targets: <b>{len(user_jobs)}</b>\n"
                f"• Total auto runs: <b>{summary['total_auto_runs']}</b>\n"
                f"• Total followers buffered (Auto): <b>+{summary['total_auto_added']}</b>\n"
            )
            if user_jobs:
                job_lines = []
                for target, job in user_jobs[:15]:
                    job_lines.append(
                        f"  ↳ <code>{esc(job.disp(target))}</code> | <b>+{job.total_added}</b> {job.unit()} | "
                        f"{job.runs} runs | <i>{esc(job.last_status)}</i>{self._job_extra(job)}"
                    )
                details = "\n<b>📋 Your active targets:</b>\n" + "\n".join(job_lines)
            else:
                details = "\n<i>You don't have any active /auto targets yet. Use <code>/auto username</code> (VIP/Admin).</i>"
            footer = (
                "\n━━━━━━━━━━━━━━━━━━━━\n"
                f"🌐 System total — Auto: <b>+{summary['sys_auto_added']}</b> | "
                f"Manual (/fl): <b>+{summary['sys_manual_added']}</b> | "
                f"Active jobs: <b>{summary['sys_active_jobs']}</b>"
            )
            return header + details + footer

        header = (
            "📊 <b>HOẠT ĐỘNG TREO BUFF CỦA BẠN (/hoatdong)</b>\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            f"• Số kênh đang treo Auto: <b>{len(user_jobs)}</b>\n"
            f"• Tổng số lượt chạy Auto: <b>{summary['total_auto_runs']}</b>\n"
            f"• Tổng follow đã buff (Auto): <b>+{summary['total_auto_added']}</b>\n"
        )
        if user_jobs:
            job_lines = []
            for target, job in user_jobs[:15]:
                job_lines.append(
                    f"  ↳ <code>{esc(job.disp(target))}</code> | <b>+{job.total_added}</b> {job.unit()} | "
                    f"{job.runs} lượt | <i>{esc(job.last_status)}</i>{self._job_extra(job)}"
                )
            details = "\n<b>📋 Danh sách kênh đang treo:</b>\n" + "\n".join(job_lines)
        else:
            details = "\n<i>Bạn chưa có kênh nào đang treo /auto. Dùng <code>/auto username</code> (VIP/Admin).</i>"
        footer = (
            "\n━━━━━━━━━━━━━━━━━━━━\n"
            f"🌐 Toàn hệ thống — Auto: <b>+{summary['sys_auto_added']}</b> | "
            f"Thủ công (/fl): <b>+{summary['sys_manual_added']}</b> | "
            f"Đang treo: <b>{summary['sys_active_jobs']}</b> kênh"
        )
        return header + details + footer

    def language_markup(self) -> InlineKeyboardMarkup:
        kb = InlineKeyboardMarkup(row_width=2)
        kb.add(
            InlineKeyboardButton("🇻🇳 Tiếng Việt", callback_data="set_lang:vi"),
            InlineKeyboardButton("🇬🇧 English", callback_data="set_lang:en"),
        )
        return kb

    def get_vip_remaining_info(self, uid: int) -> Tuple[str, str, str]:
        if self.is_admin(uid):
            return "👑 ADMIN VÔ HẠN", "Vĩnh viễn (∞ ngày)", "∞"
        with self.lock:
            prof = self.users.get(str(uid))
        now = time.time()
        if prof and prof.vip_until > now:
            rem_sec = prof.vip_until - now
            days = int(rem_sec // 86400)
            hours = int((rem_sec % 86400) // 3600)
            mins = int((rem_sec % 3600) // 60)
            rem_text = f"{days} ngày {hours} giờ {mins} phút (HSD: {format_ts_vn(prof.vip_until)})"
            return "💎 VIP", rem_text, str(prof.points)
        return "🔹 Thành viên thường (Không có VIP)", "0 ngày (Đã hết hạn / Chưa kích hoạt)", str(prof.points if prof else 0)

    def build_setup_panel(self) -> Tuple[str, InlineKeyboardMarkup]:
        with self.lock:
            g1 = self.group_ids.get("group1") or "Chưa đặt"
            g2 = self.group_ids.get("group2") or "Chưa đặt"
            ps = PaymentSetup.from_dict(self.payment_setup.to_dict())
            pending_bills = sum(1 for b in self.bills.values() if b.status == "pending")
            open_reports = sum(1 for r in self.reports.values() if r.status == "open")
        qr_status = "✅ Đã lưu" if ps.qr_file_id else "❌ Chưa có"
        memo_preview = esc(ps.memo[:60] + ("..." if len(ps.memo) > 60 else "")) if ps.memo else "Tự sinh mã 6 ký tự"
        bank_line = esc(f"{ps.bank_name or '-'} | {ps.account_no or '-'} | {ps.account_holder or '-'}")
        text = (
            "⚙️ <b>BẢNG SETUP HỆ THỐNG (ADMIN)</b>\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            f"📌 <b>Setup QR Bank:</b> {qr_status}\n"
            f"📝 <b>Ghi chú CK mặc định:</b> <code>{memo_preview}</code>\n"
            f"🏦 <b>Thông tin Bank:</b> <code>{bank_line}</code>\n"
            f"👥 <b>Setup Nhóm 1:</b> <code>{esc(g1)}</code>\n"
            f"👥 <b>Setup Nhóm 2:</b> <code>{esc(g2)}</code>\n"
            f"🧾 <b>Bill chờ duyệt:</b> <b>{pending_bills}</b>\n"
            f"🐞 <b>Báo lỗi đang mở:</b> <b>{open_reports}</b>\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "<i>Mỗi đơn mua VIP sẽ tự động tạo 1 mã 6 ký tự riêng!</i>"
        )
        kb = InlineKeyboardMarkup(row_width=2)
        kb.add(
            InlineKeyboardButton("🏦 Setup QR Bank", callback_data="setup_qr"),
            InlineKeyboardButton("📝 Ghi chú CK", callback_data="setup_memo"),
        )
        kb.add(
            InlineKeyboardButton("🏛️ Thông tin Bank", callback_data="setup_bank_info"),
            InlineKeyboardButton("🗑️ Xóa QR Bank", callback_data="setup_clear_qr"),
        )
        kb.add(
            InlineKeyboardButton("👥 Setup Nhóm 1", callback_data="setup_g1"),
            InlineKeyboardButton("👥 Setup Nhóm 2", callback_data="setup_g2"),
        )
        kb.add(
            InlineKeyboardButton("🧾 Bill chờ duyệt", callback_data="setup_bills"),
            InlineKeyboardButton("🔄 Làm mới", callback_data="setup_refresh"),
        )
        return text, kb

    def user_tag(self, u: User) -> str:
        if u.username:
            return f"@{u.username}"
        return f'<a href="tg://user?id={u.id}">{esc(u.full_name or "User")}</a>'

    # --------------------------------------------------------------------------
    # XÁC MINH NHÓM (v4.1: phân biệt "chưa vào nhóm" và "lỗi cấu hình")
    # --------------------------------------------------------------------------

    def get_required_groups(self) -> List[Tuple[str, Any, str]]:
        with self.lock:
            return [
                (GROUP_1_NAME, self.group_ids.get("group1"), self.group_ids.get("group1_url", GROUP_1_URL)),
                (GROUP_2_NAME, self.group_ids.get("group2"), self.group_ids.get("group2_url", GROUP_2_URL)),
            ]

    def check_member_status(self, chat_id: Any, uid: int) -> Tuple[bool, str]:
        if chat_id is None or chat_id == "":
            return False, "missing_chat_id"
        try:
            member = self.bot.get_chat_member(chat_id, uid)
            status = getattr(member, "status", "") or "unknown"
            if status == "restricted":
                # restricted nhưng đã rời nhóm thì is_member = False
                return bool(getattr(member, "is_member", True)), status
            return (status in VALID_MEMBER_STATUSES), status
        except ApiTelegramException as exc:
            return False, f"api_error:{exc.description}"
        except Exception as exc:
            return False, f"error:{exc}"

    def in_group(self, chat_id: Any, uid: int) -> bool:
        ok, _ = self.check_member_status(chat_id, uid)
        return ok

    def inspect_required_groups(self, uid: int) -> Tuple[List[Tuple[str, Any, str, str]], List[Tuple[str, Any, str, str]]]:
        joined, missing = [], []
        for name, cid, url in self.get_required_groups():
            ok, reason = self.check_member_status(cid, uid)
            (joined if ok else missing).append((name, cid, url, reason))
        return joined, missing

    @staticmethod
    def _is_config_problem(reason: str) -> bool:
        return reason == "missing_chat_id" or reason.startswith(("api_error", "error"))

    def _warn_admin_group_problem(self, name: str, cid: Any, reason: str) -> None:
        now = time.time()
        if now - self._group_warn_ts.get(name, 0.0) < GROUP_WARN_COOLDOWN_SEC:
            return
        self._group_warn_ts[name] = now
        logger.warning("Kiểm tra %s lỗi cấu hình: chat_id=%r reason=%s", name, cid, reason)
        try:
            self.bot.send_message(
                PRIMARY_ADMIN_ID,
                f"⚠️ <b>Không kiểm tra được {esc(name)}</b>\n"
                f"• chat_id: <code>{esc(cid)}</code>\n"
                f"• Lý do: <code>{esc(reason)}</code>\n"
                f"Kiểm tra: đã /setgroup1 /setgroup2 chưa (ID dạng <code>-100...</code>), "
                f"bot có là admin trong nhóm đó không.",
            )
        except Exception:
            pass

    def get_blocking_groups(self, uid: int) -> List[Tuple[str, Any, str, str]]:
        """Các nhóm người dùng THỰC SỰ còn thiếu (đã loại lỗi cấu hình nếu VERIFY_FAIL_OPEN)."""
        _joined, missing = self.inspect_required_groups(uid)
        blocking: List[Tuple[str, Any, str, str]] = []
        for name, cid, url, reason in missing:
            if VERIFY_FAIL_OPEN and self._is_config_problem(reason):
                self._warn_admin_group_problem(name, cid, reason)
                continue
            blocking.append((name, cid, url, reason))
        return blocking

    def join_markup(self, missing: Optional[List[Tuple[str, Any, str, str]]] = None) -> InlineKeyboardMarkup:
        kb = InlineKeyboardMarkup(row_width=1)
        if missing:
            for name, _cid, url, _reason in missing:
                if url:
                    kb.add(InlineKeyboardButton(text=f"Tham gia {name}", url=url))
        else:
            kb.add(InlineKeyboardButton(text=f"Tham gia {GROUP_1_NAME}", url=GROUP_1_URL))
            kb.add(InlineKeyboardButton(text=f"Tham gia {GROUP_2_NAME}", url=GROUP_2_URL))
        kb.add(InlineKeyboardButton(text="Xác minh", callback_data="check_join"))
        return kb

    def _action_key(self, chat_id: int, user_id: int) -> str:
        return f"{chat_id}:{user_id}"

    def _save_pending_action(self, chat_id: int, user_id: int, action: str, target: str = "") -> None:
        with self.lock:
            self.pending_actions[self._action_key(chat_id, user_id)] = {"action": action, "target": target}

    def _pop_pending_action(self, chat_id: int, user_id: int) -> Optional[Dict[str, str]]:
        with self.lock:
            return self.pending_actions.pop(self._action_key(chat_id, user_id), None)

    def require_verified(self, chat_id: int, user: User, action: str, target: str = "", reply_to_message_id: Optional[int] = None) -> bool:
        self.ensure_user(user)
        if self.is_admin(user.id):
            return True
        missing = self.get_blocking_groups(user.id)
        if not missing:
            with self.lock:
                self.verified_users[str(user.id)] = {"verified_all": True, "updated_at": time.time()}
                self.save_verified_users_locked()
            return True
        self._save_pending_action(chat_id, user.id, action, target)
        tag = self.user_tag(user)
        text = (
            f"<b>{tag} vui lòng tham gia đủ 2 nhóm bên dưới để mở khóa tính năng:</b>\n"
            f"• <b>{GROUP_1_NAME}</b> (bấm nút bên dưới)\n"
            f"• <b>{GROUP_2_NAME}</b> (bấm nút bên dưới)\n\n"
            f"<i>Sau khi tham gia xong, bấm <b>Xác minh</b>.</i>"
        )
        self.bot.send_message(chat_id, text, reply_markup=self.join_markup(missing), reply_to_message_id=reply_to_message_id)
        return False

    # --------------------------------------------------------------------------
    # MENU
    # --------------------------------------------------------------------------

    def build_menu_text(self, u: User, frame_idx: int = 0) -> str:
        prof = self.ensure_user(u)
        en = prof.language == "en"
        tag = self.user_tag(u)
        header = menu_header(frame_idx)
        if self.is_admin(u.id):
            rank_line = "👑 <b>UNLIMITED ADMIN</b>" if en else "👑 <b>ADMIN VÔ HẠN</b>"
            pts_line = "∞"
        elif prof.is_vip():
            exp = format_ts_vn(prof.vip_until)
            rank_line = f"💎 <b>VIP</b> ({'Exp' if en else 'HSD'}: <code>{exp}</code>)"
            pts_line = f"<b>{prof.points}</b>"
        else:
            rank_line = "🔹 <b>Standard Member</b>" if en else "🔹 <b>Thành viên thường</b>"
            pts_line = f"<b>{prof.points}</b>"
        now = time.time()
        with self.lock:
            active_autos = len(self.auto_jobs)
            maint_now = set(self.maint)
            req_cnt = self.stats.manual_requests
            auto_cnt = self.stats.auto_runs
            own = [(t, j.next_at, j.last_status, j.disp(t)) for t, j in self.auto_jobs.items() if int(j.owner_id) == int(u.id)]
        next_line = ""
        if own:
            _t, nxt, st, shown = min(own, key=lambda x: x[1])
            remain = fmt_mmss(nxt - now)
            if st == "running":
                next_line = f"\n🔄 <code>{esc(shown)}</code> — {'running...' if en else 'đang chạy lượt...'}"
            else:
                next_line = f"\n⏳ {'Next auto' if en else 'Auto kế tiếp'}: <code>{esc(shown)}</code> • <b>{remain}</b>"

        def mt(kind: str) -> str:
            if kind not in maint_now:
                return ""
            return " 🛠 <i>maintenance</i>" if en else " 🛠 <i>bảo trì</i>"

        if en:
            return (
                f"{header}\n"
                f"╭──────────────────╮\n"
                f"│ 👋 Hello {tag}\n"
                f"│ 🏅 {rank_line}\n"
                f"│ 💰 Points: {pts_line}\n"
                f"╰──────────────────╯\n"
                f"⚡ <b>MANUAL BUFF</b> <i>(VIP ∞ • Free 1pt)</i>\n"
                f"├ 👤 <code>/fl username</code> — Followers{mt('fl')}\n"
                f"├ ❤️ <code>/like link</code> — Likes{mt('like')}\n"
                f"├ ⭐ <code>/yeuthich link</code> — Favorites{mt('save')}\n"
                f"└ 👁 <code>/luotxem link</code> — Views{mt('views')}\n\n"
                f"🤖 <b>AUTO EVERY 15 MIN</b> <i>(VIP)</i>\n"
                f"├ 👤 <code>/auto username</code>{mt('auto')}\n"
                f"├ ❤️ <code>/autolike link</code>{mt('like')}\n"
                f"├ ⭐ <code>/autoyeuthich link</code>{mt('save')}\n"
                f"├ 👁 <code>/autoluotxem link</code>{mt('views')}\n"
                f"├ 🎯 <code>/folocd username 500</code> — stop at goal{mt('folocd')}\n"
                f"└ ⏹ <code>/stop</code> — Stop any auto\n\n"
                f"📊 <b>TRACKING</b>\n"
                f"├ 📈 <code>/hoatdong</code> — Your buff activity\n"
                f"└ 🪪 <code>/profile</code> • <code>/user</code> — Profile & VIP\n\n"
                f"🎁 <b>POINTS & VIP</b>\n"
                f"├ 💎 <code>/buyvip</code> — 1W 15k • 1M 30k • 1Y 150k\n"
                f"├ 🔗 <code>/share</code> — Referral link (+5pts)\n"
                f"├ 🔑 <code>/vuotlink</code> • <code>/getkey</code> — Link task +3pts (max 5/day){mt('vuotlink')}\n"
                f"├ 🎁 <code>/code</code> — Redeem a gift code{mt('code')}\n"
                f"└ 🕛 <code>/checkin</code> — Daily 12:00 VN (+5pts)\n\n"
                f"🛠 <code>/lang</code> • <code>/report</code>\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"📡 Active: <b>{active_autos}</b> • /fl: <b>{req_cnt}</b> • Auto runs: <b>{auto_cnt}</b>"
                f"{next_line}"
            )
        return (
            f"{header}\n"
            f"╭──────────────────╮\n"
            f"│ 👋 Xin chào {tag}\n"
            f"│ 🏅 {rank_line}\n"
            f"│ 💰 Số dư: {pts_line} điểm\n"
            f"╰──────────────────╯\n"
            f"⚡ <b>BUFF THỦ CÔNG</b> <i>(VIP ∞ • Thường 1đ)</i>\n"
            f"├ 👤 <code>/fl username</code> — Follow{mt('fl')}\n"
            f"├ ❤️ <code>/like link</code> — Tim{mt('like')}\n"
            f"├ ⭐ <code>/yeuthich link</code> — Yêu thích{mt('save')}\n"
            f"└ 👁 <code>/luotxem link</code> — Lượt xem{mt('views')}\n\n"
            f"🤖 <b>AUTO MỖI 15 PHÚT</b> <i>(VIP)</i>\n"
            f"├ 👤 <code>/auto username</code>{mt('auto')}\n"
            f"├ ❤️ <code>/autolike link</code>{mt('like')}\n"
            f"├ ⭐ <code>/autoyeuthich link</code>{mt('save')}\n"
            f"├ 👁 <code>/autoluotxem link</code>{mt('views')}\n"
            f"├ 🎯 <code>/folocd username 500</code> — đủ số folo thì dừng{mt('folocd')}\n"
            f"└ ⏹ <code>/stop</code> — Dừng mọi auto\n\n"
            f"📊 <b>THEO DÕI</b>\n"
            f"├ 📈 <code>/hoatdong</code> — Các mục đang treo buff\n"
            f"└ 🪪 <code>/profile</code> • <code>/user</code> — Hồ sơ & hạn VIP\n\n"
            f"🎁 <b>ĐIỂM & VIP</b>\n"
            f"├ 💎 <code>/buyvip</code> — 1 Tuần 15k • 1 Tháng 30k • 1 Năm 150k\n"
            f"├ 🔗 <code>/share</code> — Link mời (+5đ mỗi bạn mới)\n"
            f"├ 🔑 <code>/vuotlink</code> • <code>/getkey</code> — Vượt link +3đ (tối đa 5 link/ngày){mt('vuotlink')}\n"
            f"├ 🎁 <code>/code</code> — Nhập mã quà tặng{mt('code')}\n"
            f"└ 🕛 <code>/checkin</code> — Điểm danh 12:00 (+5đ/ngày)\n\n"
            f"🛠 <code>/lang</code> • <code>/report</code>\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"📡 Đang treo: <b>{active_autos}</b> • /fl: <b>{req_cnt}</b> • Lượt auto: <b>{auto_cnt}</b>"
            f"{next_line}"
        )

    def verified_menu_markup(self) -> InlineKeyboardMarkup:
        kb = InlineKeyboardMarkup(row_width=2)
        kb.add(
            InlineKeyboardButton("🤖 Auto follow", callback_data="open_auto_help"),
            InlineKeyboardButton("🎯 Folo cố định", callback_data="open_folocd_help"),
        )
        kb.add(
            InlineKeyboardButton("❤️ Like", callback_data="svc_help:like"),
            InlineKeyboardButton("⭐ Yêu thích", callback_data="svc_help:save"),
            InlineKeyboardButton("👁 Lượt xem", callback_data="svc_help:views"),
            row_width=3,
        )
        kb.add(
            InlineKeyboardButton("⏹ Dừng auto", callback_data="open_stop"),
            InlineKeyboardButton("📈 Hoạt động", callback_data="open_activity"),
        )
        kb.add(
            InlineKeyboardButton("💎 Mua VIP", callback_data="open_buyvip"),
            InlineKeyboardButton("🔗 Chia sẻ +5đ", callback_data="open_share"),
        )
        kb.add(
            InlineKeyboardButton("🔑 Vượt link +3đ", callback_data="open_vuotlink"),
            InlineKeyboardButton("🔓 Nhập key", callback_data="open_getkey"),
        )
        kb.add(InlineKeyboardButton("🎁 Nhập code quà tặng", callback_data="open_code"))
        kb.add(
            InlineKeyboardButton("🕛 Check-in +5đ", callback_data="do_checkin"),
            InlineKeyboardButton("👤 Hồ sơ", callback_data="open_profile"),
        )
        kb.add(
            InlineKeyboardButton("🌐 Ngôn ngữ", callback_data="open_lang"),
            InlineKeyboardButton("🐞 Báo lỗi", callback_data="open_report"),
        )
        kb.add(InlineKeyboardButton("✨ Chạy lại hiệu ứng", callback_data="menu_fx"))
        return kb

    def _send_fx(self, chat_id: int, text: str, **kwargs: Any) -> Message:
        """Gửi tin nhắn kèm hiệu ứng Telegram (chỉ chat riêng). Lỗi/thư viện cũ -> gửi thường."""
        if MENU_MESSAGE_EFFECT_ID and chat_id > 0:
            try:
                return self.bot.send_message(chat_id, text, message_effect_id=MENU_MESSAGE_EFFECT_ID, **kwargs)
            except (TypeError, ApiTelegramException):
                pass
        return self.bot.send_message(chat_id, text, **kwargs)

    def send_animated_menu(self, chat_id: int, user: User, reply_to: Optional[int] = None) -> None:
        # Chạy ở luồng riêng để không chiếm worker của telebot trong lúc chạy hiệu ứng.
        self.pool.submit(self._run_menu_animation, chat_id, user, reply_to)
        self.pool.submit(self.sync_user_commands, user.id)

    def _run_menu_animation(self, chat_id: int, user: User, reply_to: Optional[int]) -> None:
        try:
            msg = self._send_fx(chat_id, LOADING_FRAMES[0], reply_to_message_id=reply_to)
            for frame in LOADING_FRAMES[1:]:
                time.sleep(0.35)
                try:
                    self.bot.edit_message_text(frame, chat_id, msg.message_id)
                except ApiTelegramException:
                    break
            time.sleep(0.3)
            self.bot.edit_message_text(
                self.build_menu_text(user, frame_idx=0),
                chat_id,
                msg.message_id,
                reply_markup=self.verified_menu_markup(),
            )
            frames = MENU_IDLE_FRAMES_PRIVATE if chat_id > 0 else MENU_IDLE_FRAMES_GROUP
            self._idle_animation(chat_id, msg.message_id, user, frames=frames, start=1)
        except Exception as exc:
            logger.warning("Animation menu lỗi: %s", exc)

    def _idle_animation(self, chat_id: int, message_id: int, user: User, frames: int, start: int = 1) -> None:
        """Xoay icon + thanh sáng ở tiêu đề menu (mỗi frame = 1 lần sửa tin nhắn)."""
        key = (chat_id, message_id)
        with self.lock:
            if key in self._anim_active:
                return
            self._anim_active.add(key)
        try:
            kb = self.verified_menu_markup()
            for i in range(start, start + frames):
                time.sleep(1.2)
                try:
                    self.bot.edit_message_text(
                        self.build_menu_text(user, frame_idx=i), chat_id, message_id, reply_markup=kb
                    )
                except ApiTelegramException as exc:
                    if "not modified" in str(getattr(exc, "description", exc)).lower():
                        continue
                    break
        finally:
            with self.lock:
                self._anim_active.discard(key)

    @staticmethod
    def _cap_plain(text: str, limit: int = 950) -> str:
        if len(text) <= limit:
            return text
        return text[: limit - 3] + "..."

    # --------------------------------------------------------------------------
    # API TIKFOLLOWERS
    # --------------------------------------------------------------------------

    def parse_json(self, resp: requests.Response, label: str) -> Dict[str, Any]:
        raw = resp.content or b""
        txt = raw.decode("utf-8", errors="ignore").strip()
        if not txt:
            raise RuntimeError(f"{label} HTTP {resp.status_code} (empty)")
        idx = txt.find("{")
        if idx != -1:
            try:
                parsed = json.loads(txt[idx:])
                if isinstance(parsed, dict):
                    return parsed
            except Exception:
                pass
        try:
            parsed = resp.json()
            if isinstance(parsed, dict):
                return parsed
        except Exception:
            pass
        low = txt[:800].lower()
        if resp.status_code in (403, 429, 503) or "cloudflare" in low or "<!doctype html" in low or "<html" in low:
            raise UpstreamBlocked(f"máy chủ buff đang chặn kết nối ({label} HTTP {resp.status_code}). Thử lại sau ít phút.")
        raise RuntimeError(f"{label} HTTP {resp.status_code}: {txt[:160]}")

    def _token_valid_locked(self) -> bool:
        return bool(self.token) and time.time() < self.token_exp - TOKEN_REFRESH_MARGIN_SEC

    def get_token(self, force: bool = False) -> str:
        """Lấy token. KHÔNG giữ khoá chung trong lúc chờ mạng (trước đây làm bot bị đơ khi Cloudflare chậm)."""
        with self.lock:
            if not force and self._token_valid_locked():
                return self.token
        with self._token_lock:
            with self.lock:
                if not force and self._token_valid_locked():
                    return self.token
            data = self._api_json("GET", TOKEN_URL, "token", params={"scope": "tools"})
            if "token" not in data:
                raise RuntimeError(f"token missing: {str(data)[:120]}")
            with self.lock:
                self.token = str(data["token"])
                self.token_exp = time.time() + float(data.get("expires_in", DEFAULT_TOKEN_TTL_SEC))
                return self.token

    def _api_json(self, method: str, url: str, label: str, payload: Optional[Dict[str, Any]] = None,
                  params: Optional[Dict[str, str]] = None, with_token: bool = False) -> Dict[str, Any]:
        last: Optional[Exception] = None
        refreshed = False
        for attempt in range(API_RETRIES):
            hdrs = dict(HEADERS)
            if method == "GET":
                hdrs.pop("Content-Type", None)
            if with_token:
                hdrs["x-request-token"] = self.get_token()  # có cơ chế thử lại riêng; lỗi thì báo ngay
            try:
                if method == "GET":
                    resp = self.session.get(url, params=params, headers=hdrs, timeout=REQUEST_TIMEOUT_TOKEN)
                else:
                    resp = self.session.post(url, data=json.dumps(payload), headers=hdrs, timeout=REQUEST_TIMEOUT_PROCESS)
                data = self.parse_json(resp, label)
                if with_token and data.get("code") == "token_expired" and not refreshed:
                    refreshed = True
                    self.get_token(force=True)
                    continue
                return data
            except Exception as exc:
                last = exc
                if attempt < API_RETRIES - 1:
                    time.sleep(1.5 * (attempt + 1) + random.random())
        self._note_upstream_failure(last)
        assert last is not None
        raise last

    def _note_upstream_failure(self, exc: Optional[Exception]) -> None:
        """Báo Admin (tối đa 1 lần/giờ) khi máy chủ buff chặn kết nối."""
        if not isinstance(exc, UpstreamBlocked):
            return
        now = time.time()
        with self.lock:
            if now - self._alert_ts.get("blocked", 0.0) < 3600:
                return
            self._alert_ts["blocked"] = now
        try:
            self.bot.send_message(
                PRIMARY_ADMIN_ID,
                "⚠️ <b>Máy chủ buff đang chặn kết nối (Cloudflare 403)</b>\n"
                "Bot vẫn tự thử lại; người dùng không bị trừ điểm.\n\n"
                f"Đang dùng: <code>{HTTP_CLIENT_KIND}</code>\n"
                "Nếu kéo dài:\n"
                "1) Cài <code>curl_cffi</code> (pip install curl_cffi) rồi restart — giả lập trình duyệt thật.\n"
                "2) Đặt <code>TIK_PROXY</code> (proxy dân cư) nếu IP server bị chặn.\n"
                "3) Cập nhật <code>TIK_COOKIE</code> bằng cookie lấy từ trình duyệt (kèm cf_clearance).",
            )
        except Exception:
            pass

    def cooldown_mins(self, data: Dict[str, Any]) -> int:
        retry_in = data.get("retry_in")
        if isinstance(retry_in, (int, float)) and retry_in > 0:
            return max(1, int((retry_in + 59) // 60))
        retry_at = data.get("retry_at")
        if isinstance(retry_at, str) and retry_at:
            try:
                dt = datetime.fromisoformat(retry_at.replace("Z", "+00:00"))
                sec = (dt - datetime.now(timezone.utc)).total_seconds()
                if sec > 0:
                    return max(1, int((sec + 59) // 60))
            except Exception:
                pass
        return DEFAULT_COOLDOWN_MINS

    def call_api(self, user: str, uid: str = DEFAULT_USER_ID) -> Dict[str, Any]:
        clean_user = normalize_username(user)
        return self._api_json("POST", API_URL, "process", payload={"type": "followers", "username": clean_user, "user_id": str(uid)}, with_token=True)

    # ---- v4.4: buff theo video (like / yêu thích / lượt xem) ----------------------

    def _post_tik(self, url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        return self._api_json("POST", url, "api", payload=payload, with_token=True)

    def resolve_aweme_id(self, url: str) -> str:
        data = self._post_tik(SEARCH_URL, {"input": url.strip(), "type": "videoDetails", "tool": "like"})
        aweme = data.get("aweme_id")
        if not aweme:
            raise RuntimeError("không tìm thấy video (kiểm tra lại link)")
        return str(aweme)

    def call_engage(self, kind: str, aweme_id: str) -> Dict[str, Any]:
        return self._post_tik(API_URL, {"type": ENGAGE_SERVICES[kind]["type"], "aweme_id": aweme_id})

    @staticmethod
    def classify_engage(data: Dict[str, Any]) -> Tuple[str, int, str]:
        """-> (status, amount, message). status: ok | cooldown | not_found | error."""
        code = str(data.get("code") or "")
        if code == "cooldown":
            return "cooldown", 0, ""
        if code in ("not_found", "video_not_found"):
            return "not_found", 0, ""
        delivery = data.get("delivery") if isinstance(data.get("delivery"), dict) else {}
        try:
            amt = int(delivery.get("amount", 0) or 0)
        except (TypeError, ValueError):
            amt = 0
        if "amount" in delivery and amt <= 0:
            return "no_resource", 0, ""
        if delivery or data.get("success") is True or code in ("success", "ok"):
            return "ok", amt, ""
        msg = str(data.get("message") or data.get("error") or code or json.dumps(data, ensure_ascii=False))[:120]
        return "error", 0, msg

    # ---- v4.5: bảo trì (chỉ Admin dùng được khi đang bảo trì) ------------------

    def load_maint(self) -> Set[str]:
        raw = safe_json_load(MAINT_FILE)
        if isinstance(raw, dict) and isinstance(raw.get("features"), list):
            return {f for f in raw["features"] if f in FEATURES}
        return {f for f in MAINTENANCE_SERVICES if f in FEATURES}

    def save_maint_locked(self) -> None:
        safe_json_write(MAINT_FILE, {"features": sorted(self.maint)})

    def is_maint(self, feat: str) -> bool:
        with self.lock:
            return feat in self.maint

    def maint_blocks(self, feat: str, uid: int) -> bool:
        return self.is_maint(feat) and not self.is_admin(uid)

    def _maint_text(self, uid: int, kind: str) -> str:
        f = FEATURES.get(kind) or {"vi": kind, "en": kind}
        return self._t(
            uid,
            f"🛠 Tính năng <b>{f['vi']}</b> hiện đang bảo trì, vui lòng quay lại sau.",
            f"🛠 <b>{f['en']}</b> is under maintenance, please come back later.",
        )

    def maint_gate(self, m: Message, feat: str) -> bool:
        """True nếu bị chặn do bảo trì (đã gửi thông báo). Admin luôn được qua để test."""
        if self.maint_blocks(feat, m.from_user.id):
            self.bot.send_message(m.chat.id, self._maint_text(m.from_user.id, feat), reply_to_message_id=m.message_id)
            return True
        return False

    @staticmethod
    def is_no_resource(data: Dict[str, Any]) -> bool:
        """API trả về số lượng giao = 0 nghĩa là hết tài nguyên."""
        d = data.get("delivery")
        if not isinstance(d, dict) or "amount" not in d:
            return False
        try:
            return int(d.get("amount") or 0) <= 0
        except (TypeError, ValueError):
            return False

    def _no_resource_text(self, uid: int) -> str:
        return self._t(
            uid,
            f"⚠️ Hiện tại đang <b>hết tài nguyên</b> nên bạn <b>không bị trừ điểm</b>. Vui lòng quay lại sau {NO_RESOURCE_RETRY_MINS} phút.",
            f"⚠️ We are <b>out of resources</b> right now, so <b>no points were deducted</b>. Please come back in {NO_RESOURCE_RETRY_MINS} minutes.",
        )

    def _chat_gate(self, m: Message, cmd: str) -> bool:
        """Admin: mọi nơi • VIP: nhắn riêng + nhóm cấp phép • Member: chỉ nhóm cấp phép."""
        uid = m.from_user.id
        if self.is_admin(uid) or self.allowed_chat(m.chat, uid):
            return True
        if m.chat.type == "private":
            txt = self._t(
                uid,
                f"💎 Nhắn riêng với bot chỉ dành cho <b>VIP</b>. Thành viên thường hãy dùng <code>/{cmd}</code> trong nhóm được cấp phép, hoặc <code>/buyvip</code>.",
                f"💎 Private chat is for <b>VIP</b> only. Free members: use <code>/{cmd}</code> in an approved group, or <code>/buyvip</code>.",
            )
        else:
            txt = self._t(
                uid,
                f"❌ Nhóm này chưa được Admin cấp phép dùng <code>/{cmd}</code>. (VIP có thể nhắn riêng với bot.)",
                f"❌ This group is not approved for <code>/{cmd}</code>. (VIP can chat with the bot privately.)",
            )
        self.bot.send_message(m.chat.id, txt, reply_to_message_id=m.message_id)
        return False

    def process_engage(self, m: Message, kind: str, url: str, charged_points: int = 0) -> None:
        svc = ENGAGE_SERVICES[kind]
        tag = self.user_tag(m.from_user)
        uid = m.from_user.id
        head = f"{svc['icon']} {svc['name_vi']}"
        wait = self.bot.send_message(m.chat.id, f"<b>{tag} please wait a moment..</b>", reply_to_message_id=m.message_id)

        def refund(reason: str) -> None:
            if charged_points > 0:
                self.add_points(uid, charged_points, reason=reason)

        try:
            aweme = self.resolve_aweme_id(url)
            data = self.call_engage(kind, aweme)
        except Exception as exc:
            refund(f"refund_{kind}_error")
            self.bot.edit_message_text(f"<b>Hi {tag}\n{head}\nError: {esc(exc)}</b>", wait.chat.id, wait.message_id)
            return
        status, amt, msg = self.classify_engage(data)
        self.audit.log_event(uid, f"{svc['cmd']}_manual", f"video={aweme} status={status} amount={amt}")
        if status == "cooldown":
            refund(f"refund_{kind}_cooldown")
            self.bot.edit_message_text(f"<b>{tag} please wait {self.cooldown_mins(data)} minutes to continue.</b>", wait.chat.id, wait.message_id)
        elif status == "no_resource":
            refund(f"refund_{kind}_no_resource")
            self.bot.edit_message_text(f"<b>{tag}</b>\n{self._no_resource_text(uid)}", wait.chat.id, wait.message_id)
        elif status == "not_found":
            refund(f"refund_{kind}_not_found")
            self.bot.edit_message_text(f"<b>Hi {tag}\n{head}\nVideo not found.</b>", wait.chat.id, wait.message_id)
        elif status == "error":
            refund(f"refund_{kind}_error")
            self.bot.edit_message_text(f"<b>Hi {tag}\n{head}\nError: {esc(msg)}</b>", wait.chat.id, wait.message_id)
        else:
            added = f"Added => +{amt}" if amt else "✅ Request sent!"
            self.bot.edit_message_text(f"<b>Hi {tag}\n{head}\n\n{added}</b>", wait.chat.id, wait.message_id)

    def _start_engage_job(self, m: Message, kind: str, url: str) -> None:
        try:
            aweme = self.resolve_aweme_id(url)
        except Exception as exc:
            self.bot.send_message(m.chat.id, f"❌ Không lấy được video: {esc(exc)}", reply_to_message_id=m.message_id)
            return
        self._start_job(m, f"{kind}:{aweme}", "auto", 0, kind=kind, url=url.strip())

    def _run_engage_auto_once(self, key: str, kind: str) -> None:
        svc = ENGAGE_SERVICES[kind]
        aweme = key.split(":", 1)[1]
        try:
            data = self.call_engage(kind, aweme)
        except Exception as exc:
            _blk = isinstance(exc, UpstreamBlocked)
            self._update_auto_job_status(key, "blocked" if _blk else "error", 0, retry_mins=3 if _blk else 0)
            self._log_group(f"<b>Auto {svc['name_vi']}\n{esc(job_label(kind, key))}\nError: {esc(exc)}</b>")
            return
        status, amt, msg = self.classify_engage(data)
        if status == "cooldown":
            mins = self.cooldown_mins(data)
            self._update_auto_job_status(key, f"cooldown:{mins}m", 0, retry_mins=mins)
            self._log_group(f"<b>Auto {svc['name_vi']}\n{esc(job_label(kind, key))}\nCooldown: {mins}m</b>")
        elif status == "no_resource":
            self._update_auto_job_status(key, "no_resource", 0, retry_mins=NO_RESOURCE_RETRY_MINS)
            self._log_group(f"<b>Auto {svc['name_vi']}\n{esc(job_label(kind, key))}\n⚠️ Hết tài nguyên</b>")
        elif status in ("not_found", "error"):
            self._update_auto_job_status(key, status, 0)
            self._log_group(f"<b>Auto {svc['name_vi']}\n{esc(job_label(kind, key))}\n{esc(msg or status)}</b>")
        else:
            self._update_auto_job_status(key, "ok", amt)
            self._log_group(f"<b>Auto {svc['name_vi']}\n{esc(job_label(kind, key))}\n+{amt}</b>")

    def _register_engage_handlers(self, kind: str) -> None:
        svc = ENGAGE_SERVICES[kind]
        cmd, acmd = svc["cmd"], svc["auto_cmd"]

        @self.bot.message_handler(commands=[cmd])
        def cmd_manual(m: Message) -> None:
            uid = m.from_user.id
            if self.maint_gate(m, kind):
                return
            parts = (m.text or "").split()
            url = parts[1].strip() if len(parts) >= 2 else ""
            if not self.require_verified(m.chat.id, m.from_user, action=cmd, target=url, reply_to_message_id=m.message_id):
                return
            if not self._chat_gate(m, cmd):
                return
            if not is_tiktok_video_url(url):
                self.bot.send_message(
                    m.chat.id,
                    f"{svc['icon']} <b>Cú pháp:</b> <code>/{cmd} link_video_tiktok</code>",
                    reply_to_message_id=m.message_id,
                )
                return
            charged = 0
            if not self.is_vip_user(uid):
                prof = self.ensure_user(m.from_user)
                if prof.points < FL_POINT_COST:
                    self.bot.send_message(m.chat.id, "❌ Không đủ điểm! Dùng <code>/share</code>, <code>/checkin</code> hoặc <code>/buyvip</code>.", reply_to_message_id=m.message_id)
                    return
                self.add_points(uid, -FL_POINT_COST, reason=f"{cmd}_{url[-20:]}")
                charged = FL_POINT_COST
            self.pool.submit(self.process_engage, m, kind, url, charged)

        @self.bot.message_handler(commands=[acmd])
        def cmd_auto_video(m: Message) -> None:
            uid = m.from_user.id
            if self.maint_gate(m, kind):
                return
            parts = (m.text or "").split()
            url = parts[1].strip() if len(parts) >= 2 else ""
            if not self.require_verified(m.chat.id, m.from_user, action=acmd, target=url, reply_to_message_id=m.message_id):
                return
            if not self.is_vip_user(uid):
                self.bot.send_message(m.chat.id, f"💎 <b>/{acmd} chỉ dành cho VIP & Admin!</b> Dùng <code>/buyvip</code>.", reply_to_message_id=m.message_id)
                return
            if not self._auto_group_ok(uid):
                self.bot.send_message(m.chat.id, f"<b>Only members of the authorized group can use /{acmd}.</b>", reply_to_message_id=m.message_id)
                return
            if not is_tiktok_video_url(url):
                self.bot.send_message(
                    m.chat.id,
                    f"{svc['icon']} <b>Cú pháp:</b> <code>/{acmd} link_video_tiktok</code>",
                    reply_to_message_id=m.message_id,
                )
                return
            self.pool.submit(self._start_engage_job, m, kind, url)

    def allowed_chat(self, chat: Chat, uid: int = 0) -> bool:
        """Nơi được dùng /fl (Admin đã được bỏ qua ở ngoài).
        - Chat riêng với bot: chỉ VIP.
        - Nhóm: nhóm cấp bằng /allowchat, hoặc @username/ID cố định trong cấu hình."""
        if getattr(chat, "type", "") == "private":
            return bool(uid) and self.is_vip_user(uid)
        uname = (chat.username or "").lower()
        if uname and f"@{uname}" in ALLOWED_FL_CHATS:
            return True
        if chat.id in (AUTO_AUTH_GROUP, AUTO_LOG_GROUP):
            return True
        with self.lock:
            return chat.id in self.allowed_chat_ids

    # ---- v4.5: thông báo toàn hệ thống ---------------------------------------------

    def _broadcast(self, admin_chat: int, admin_id: int, content: str) -> None:
        with self.lock:
            ids = [int(p.user_id) for p in self.users.values()]
        total = len(ids)
        prog = self.bot.send_message(admin_chat, f"📤 Đang gửi thông báo tới <b>{total}</b> người dùng...")
        sent = failed = 0
        for i, uid in enumerate(ids, 1):
            head = self._t(uid, "📢 <b>THÔNG BÁO TỪ ADMIN</b>", "📢 <b>ANNOUNCEMENT FROM ADMIN</b>")
            body = f"{head}\n━━━━━━━━━━━━━━━━━━━━\n{esc(content)}"
            for attempt in range(2):
                try:
                    self.bot.send_message(uid, body)
                    sent += 1
                    break
                except ApiTelegramException as exc:
                    if getattr(exc, "error_code", 0) == 429 and attempt == 0:
                        retry = 5
                        try:
                            retry = int(exc.result_json.get("parameters", {}).get("retry_after", 5))
                        except Exception:
                            pass
                        time.sleep(min(retry, 30))
                        continue
                    failed += 1
                    break
                except Exception:
                    failed += 1
                    break
            time.sleep(0.05)
            if i % 40 == 0:
                try:
                    self.bot.edit_message_text(f"📤 Đang gửi... <b>{i}/{total}</b>", prog.chat.id, prog.message_id)
                except Exception:
                    pass
        self.audit.log_event(admin_id, "broadcast", f"total={total} sent={sent} failed={failed}")
        try:
            self.bot.edit_message_text(
                f"✅ <b>Đã gửi thông báo xong</b>\n👥 Tổng: <b>{total}</b>\n📨 Thành công: <b>{sent}</b>\n⚠️ Không gửi được: <b>{failed}</b> (đã chặn bot / chưa bắt đầu chat)",
                prog.chat.id,
                prog.message_id,
            )
        except Exception:
            pass

    # ---- v4.5: bảng cài đặt bảo trì ---------------------------------------------------

    def _maint_panel(self) -> Tuple[str, InlineKeyboardMarkup]:
        with self.lock:
            cur = set(self.maint)
        kb = InlineKeyboardMarkup(row_width=1)
        for key, f in FEATURES.items():
            label = ("🛠 BẢO TRÌ" if key in cur else "✅ HOẠT ĐỘNG") + f" • {f['icon']} {f['vi']}"
            kb.add(InlineKeyboardButton(label, callback_data=f"mt_toggle:{key}"))
        kb.add(
            InlineKeyboardButton("🛠 Bảo trì tất cả", callback_data="mt_toggle:__on"),
            InlineKeyboardButton("✅ Mở tất cả", callback_data="mt_toggle:__off"),
            row_width=2,
        )
        text = (
            "🛠 <b>CÀI ĐẶT BẢO TRÌ</b>\n━━━━━━━━━━━━━━━━━━━━\n"
            "Bấm vào tính năng để <b>bật / tắt</b> bảo trì.\n"
            "• 🛠 <b>Bảo trì</b>: chỉ Admin dùng được (để test), người khác nhận thông báo bảo trì, auto của họ tạm dừng.\n"
            "• ✅ <b>Hoạt động</b>: mọi người dùng bình thường.\n\n"
            f"📊 Đang bảo trì: <b>{len(cur)}</b> • Hoạt động: <b>{len(FEATURES) - len(cur)}</b>"
        )
        return text, kb

    # ---- v4.5: vượt link Link4M + key ------------------------------------------------

    def load_vl(self) -> Dict[str, Any]:
        raw = safe_json_load(VUOTLINK_FILE)
        out: Dict[str, Any] = {"keys": {}, "daily": {}}
        if isinstance(raw, dict):
            out["keys"] = dict(raw.get("keys") or {})
            out["daily"] = dict(raw.get("daily") or {})
        return out

    def save_vl_locked(self) -> None:
        safe_json_write(VUOTLINK_FILE, self.vl)

    def _vl_today_locked(self, uid: int) -> Dict[str, Any]:
        today = vn_now().strftime("%Y-%m-%d")
        d = self.vl["daily"].get(str(uid))
        if not d or d.get("date") != today:
            d = {"date": today, "done": 0}
            self.vl["daily"][str(uid)] = d
        return d

    def shorten_link4m(self, dest_url: str) -> str:
        resp = self.session.get(LINK4M_API_URL, params={"api": LINK4M_API_TOKEN, "url": dest_url}, timeout=20)
        data = self.parse_json(resp, "link4m")
        if data.get("status") != "success" or not data.get("shortenedUrl"):
            raise RuntimeError(str(data.get("message") or "Link4M error"))
        return str(data["shortenedUrl"])

    def _gate_url(self, key: str, short: str) -> str:
        """Link gửi cho người dùng: trang cổng xác minh (3 câu hỏi) rồi mới chuyển sang link Link4M."""
        from urllib.parse import quote

        sep = "&" if "?" in KEY_PAGE_URL else "?"
        return f"{KEY_PAGE_URL}{sep}g={quote(short, safe='')}&k={key}&b={self.get_bot_username()}"

    def _open_bot_markup(self, label: str) -> InlineKeyboardMarkup:
        kb = InlineKeyboardMarkup(row_width=1)
        kb.add(InlineKeyboardButton(label, url=f"https://t.me/{self.get_bot_username()}"))
        return kb

    def _do_vuotlink(self, chat_id: int, chat_type: str, user: User, reply_to: Optional[int] = None) -> None:
        uid = user.id
        if chat_type != "private":
            self.bot.send_message(
                chat_id,
                self._t(
                    uid,
                    "🔗 Vượt link nhận điểm chỉ dùng ở <b>chat riêng</b> với bot. Bấm nút bên dưới rồi gõ <code>/vuotlink</code>.",
                    "🔗 The link task works in a <b>private chat</b> with the bot. Tap below, then type <code>/vuotlink</code>.",
                ),
                reply_markup=self._open_bot_markup(self._t(uid, "🤖 Mở chat riêng với bot", "🤖 Open private chat")),
                reply_to_message_id=reply_to,
            )
            return
        if not KEY_PAGE_URL:
            self.bot.send_message(chat_id, self._t(uid, "⚠️ Tính năng vượt link đang chờ Admin cấu hình trang key.", "⚠️ The link task is waiting for the admin to configure the key page."))
            return
        now = time.time()
        with self.lock:
            done = self._vl_today_locked(uid)["done"]
            active = None
            for k, v in self.vl["keys"].items():
                if int(v.get("uid", 0)) == uid and not v.get("used") and now - float(v.get("created", 0)) < VL_KEY_TTL and v.get("short"):
                    active = (k, str(v["short"]))
                    break
        if done >= VL_DAILY_MAX:
            self.bot.send_message(
                chat_id,
                self._t(uid, f"⛔ Hôm nay bạn đã vượt đủ <b>{VL_DAILY_MAX}/{VL_DAILY_MAX}</b> link. Quay lại vào ngày mai nhé!", f"⛔ You completed <b>{VL_DAILY_MAX}/{VL_DAILY_MAX}</b> links today. Come back tomorrow!"),
            )
            return
        key: Optional[str] = None
        short: Optional[str] = None
        if active:
            key, short = active
        if not short:
            key = "TB-" + secrets.token_hex(5).upper()
            sep = "&" if "?" in KEY_PAGE_URL else "?"
            dest = f"{KEY_PAGE_URL}{sep}k={key}&b={self.get_bot_username()}"
            try:
                short = self.shorten_link4m(dest)
            except Exception as exc:
                self.bot.send_message(chat_id, self._t(uid, f"❌ Không tạo được link: {esc(exc)}", f"❌ Could not create the link: {esc(exc)}"))
                return
            with self.lock:
                for k in [k for k, v in self.vl["keys"].items() if now - float(v.get("created", 0)) > 86400]:
                    del self.vl["keys"][k]
                self.vl["keys"][key] = {"uid": uid, "created": now, "used": False, "short": short}
                self.save_vl_locked()
        with self.lock:
            self.key_wait[uid] = {"exp": now + 900, "fails": 0}
            self.code_wait.pop(uid, None)
        kb = InlineKeyboardMarkup(row_width=1)
        kb.add(InlineKeyboardButton(self._t(uid, "🔗 Vượt link ngay", "🔗 Open the link"), url=self._gate_url(str(key), str(short))))
        self.bot.send_message(
            chat_id,
            self._t(
                uid,
                "🔗 <b>VƯỢT LINK NHẬN ĐIỂM</b>\n━━━━━━━━━━━━━━━━━━━━\n"
                "1️⃣ Bấm nút bên dưới → trả lời đúng <b>3 câu hỏi nhanh</b> → vượt link theo các bước trên trang.\n"
                "2️⃣ Cuối cùng sẽ hiện trang có <b>mã key</b> ở giữa.\n"
                "3️⃣ Sao chép mã đó và <b>gửi vào khung chat này</b>.\n\n"
                f"🎁 Mỗi link: <b>+{VL_POINTS} điểm</b> • Hôm nay: <b>{done}/{VL_DAILY_MAX}</b>\n"
                f"⌛ Mã dùng 1 lần, hiệu lực {VL_KEY_TTL // 60} phút.",
                "🔗 <b>LINK TASK FOR POINTS</b>\n━━━━━━━━━━━━━━━━━━━━\n"
                "1️⃣ Tap the button below → answer <b>3 quick questions</b> → complete the link steps.\n"
                "2️⃣ A page with your <b>key</b> in the middle will appear.\n"
                "3️⃣ Copy the key and <b>send it in this chat</b>.\n\n"
                f"🎁 Per link: <b>+{VL_POINTS} points</b> • Today: <b>{done}/{VL_DAILY_MAX}</b>\n"
                f"⌛ One-time key, valid for {VL_KEY_TTL // 60} minutes.",
            ),
            reply_markup=kb,
            reply_to_message_id=reply_to,
        )

    def _do_getkey(self, chat_id: int, chat_type: str, user: User, reply_to: Optional[int] = None) -> None:
        uid = user.id
        if chat_type != "private":
            self.bot.send_message(
                chat_id,
                self._t(uid, "🔑 Hãy nhắn riêng với bot và gõ <code>/getkey</code> để nhập mã.", "🔑 Message the bot privately and type <code>/getkey</code> to enter your key."),
                reply_markup=self._open_bot_markup(self._t(uid, "🤖 Mở chat riêng với bot", "🤖 Open private chat")),
                reply_to_message_id=reply_to,
            )
            return
        with self.lock:
            self.key_wait[uid] = {"exp": time.time() + 600, "fails": 0}
            self.code_wait.pop(uid, None)
        self.bot.send_message(
            chat_id,
            self._t(
                uid,
                "🔑 <b>NHẬP MÃ KEY</b>\nHãy <b>gửi mã key</b> bạn lấy được (dạng <code>TB-XXXXXXXXXX</code>) vào khung chat này.\n"
                f"Mã đúng sẽ được cộng <b>+{VL_POINTS} điểm</b>. Chưa có mã? Dùng <code>/vuotlink</code>.",
                "🔑 <b>ENTER YOUR KEY</b>\nPlease <b>send the key</b> you received (like <code>TB-XXXXXXXXXX</code>) in this chat.\n"
                f"A correct key gives <b>+{VL_POINTS} points</b>. No key yet? Use <code>/vuotlink</code>.",
            ),
            reply_to_message_id=reply_to,
        )

    def _try_redeem_key(self, m: Message, txt: str) -> bool:
        """True nếu tin nhắn được xử lý như một lần nhập key (người dùng đang ở chế độ chờ key)."""
        uid = m.from_user.id
        now = time.time()
        with self.lock:
            w = self.key_wait.get(uid)
            if not w:
                return False
            if now > float(w.get("exp", 0)):
                self.key_wait.pop(uid, None)
                return False
            if self.user_report_state.get(uid):
                return False
        if m.chat.type != "private" or self.maint_blocks("vuotlink", uid):
            return False
        key = txt.strip().upper().replace(" ", "")
        verdict = "bad"
        done = 0
        with self.lock:
            rec = self.vl["keys"].get(key)
            day = self._vl_today_locked(uid)
            if rec is None or int(rec.get("uid", 0)) != uid:
                verdict = "bad"
            elif rec.get("used"):
                verdict = "used"
            elif now - float(rec.get("created", 0)) > VL_KEY_TTL:
                verdict = "expired"
            elif now - float(rec.get("created", 0)) < VL_MIN_SECONDS:
                verdict = "early"
            elif day["done"] >= VL_DAILY_MAX:
                verdict = "limit"
            else:
                rec["used"] = True
                rec["used_at"] = now
                day["done"] += 1
                done = day["done"]
                verdict = "ok"
                self.key_wait.pop(uid, None)
            if verdict == "bad":
                w["fails"] = float(w.get("fails", 0)) + 1
                if w["fails"] >= 5:
                    self.key_wait.pop(uid, None)
            self.save_vl_locked()
        if verdict == "ok":
            bal = self.add_points(uid, VL_POINTS, reason="vuotlink")
            self.audit.log_event(uid, "vuotlink_ok", f"key={key} done={done}")
            self.bot.send_message(
                m.chat.id,
                self._t(
                    uid,
                    f"✅ <b>Chính xác!</b> Bạn được cộng <b>+{VL_POINTS} điểm</b> (Tổng: <b>{bal}</b>)\n🔗 Hôm nay: <b>{done}/{VL_DAILY_MAX}</b> link",
                    f"✅ <b>Correct!</b> You got <b>+{VL_POINTS} points</b> (Total: <b>{bal}</b>)\n🔗 Today: <b>{done}/{VL_DAILY_MAX}</b> links",
                ),
                reply_to_message_id=m.message_id,
            )
            return True
        msgs = {
            "bad": ("❌ <b>Mã key không đúng.</b> Hãy kiểm tra lại và gửi lại mã.", "❌ <b>Wrong key.</b> Please check it and send it again."),
            "used": ("❌ Mã này <b>đã được sử dụng</b>. Dùng /vuotlink để lấy link mới.", "❌ This key was <b>already used</b>. Use /vuotlink for a new link."),
            "expired": ("⌛ Mã đã <b>hết hạn</b>. Dùng /vuotlink để lấy link mới.", "⌛ This key has <b>expired</b>. Use /vuotlink for a new link."),
            "early": ("⏳ Có vẻ bạn <b>chưa vượt link xong</b>. Hãy hoàn thành các bước ở link rồi lấy mã.", "⏳ It looks like you <b>haven't finished the link</b> yet. Complete the steps first."),
            "limit": (f"⛔ Hôm nay bạn đã nhận đủ <b>{VL_DAILY_MAX}/{VL_DAILY_MAX}</b> link. Quay lại vào ngày mai!", f"⛔ You already got <b>{VL_DAILY_MAX}/{VL_DAILY_MAX}</b> links today. Come back tomorrow!"),
        }
        vi_t, en_t = msgs[verdict]
        self.bot.send_message(m.chat.id, self._t(uid, vi_t, en_t), reply_to_message_id=m.message_id)
        return True

    def start_key_server(self) -> None:
        """Tùy chọn: bot tự phục vụ trang key (đặt KEY_SERVER_PORT, và KEY_PAGE_URL là URL công khai tương ứng)."""
        if KEY_SERVER_PORT <= 0:
            return
        from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

        payload = KEY_PAGE_HTML.encode("utf-8")

        class _Handler(BaseHTTPRequestHandler):
            def do_GET(self) -> None:  # noqa: N802
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(payload)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(payload)

            def log_message(self, *args: Any) -> None:
                return

        try:
            srv = ThreadingHTTPServer(("0.0.0.0", KEY_SERVER_PORT), _Handler)
        except OSError as exc:
            logger.warning("Không mở được cổng %s cho trang key: %s", KEY_SERVER_PORT, exc)
            return
        threading.Thread(target=srv.serve_forever, name="KeyPageServer", daemon=True).start()
        logger.info("Trang key đang chạy ở cổng %s", KEY_SERVER_PORT)

    # ---- v4.6: mã quà tặng ------------------------------------------------------------

    def load_codes(self) -> Dict[str, Dict[str, Any]]:
        raw = safe_json_load(CODES_FILE)
        return dict(raw.get("codes") or {}) if isinstance(raw, dict) else {}

    def save_codes_locked(self) -> None:
        safe_json_write(CODES_FILE, {"codes": self.codes})

    @staticmethod
    def _norm_code(text: str) -> str:
        return re.sub(r"[^A-Za-z0-9_-]", "", text or "").upper()

    def _redeem_code(self, uid: int, raw_code: str) -> Tuple[str, Dict[str, Any], Any]:
        """-> (verdict, rec, extra). verdict: ok | invalid | used | full. extra: hạn VIP mới hoặc số dư điểm."""
        code = self._norm_code(raw_code)
        with self.lock:
            rec = self.codes.get(code)
            if rec is None:
                return "invalid", {}, None
            used = [int(x) for x in rec.get("used_by", [])]
            if uid in used:
                return "used", dict(rec), None
            if len(used) >= int(rec.get("max_uses", 1)):
                return "full", dict(rec), None
            used.append(uid)
            rec["used_by"] = used
            self.save_codes_locked()
            snap = dict(rec)
        if snap["type"] == "vip":
            extra: Any = self.grant_vip_days(uid, int(snap["value"]), source="code")
        else:
            extra = self.add_points(uid, int(snap["value"]), reason=f"code_{code}")
        self.audit.log_event(uid, "code_redeem", f"code={code} type={snap['type']} value={snap['value']}")
        return "ok", snap, extra

    def _reply_redeem(self, chat_id: int, uid: int, reply_to: Optional[int], text: str) -> str:
        verdict, rec, extra = self._redeem_code(uid, text)
        if verdict == "ok":
            if rec["type"] == "vip":
                msg = self._t(
                    uid,
                    f"🎉 <b>Nhập code thành công!</b>\n💎 Bạn được tặng <b>{rec['value']} ngày VIP</b>\n📅 HSD: <code>{format_ts_vn(extra)}</code>",
                    f"🎉 <b>Code redeemed!</b>\n💎 You received <b>{rec['value']} VIP days</b>\n📅 Expires: <code>{format_ts_vn(extra)}</code>",
                )
            else:
                msg = self._t(
                    uid,
                    f"🎉 <b>Nhập code thành công!</b>\n💰 Bạn được tặng <b>+{rec['value']} điểm</b> (Tổng: <b>{extra}</b>)",
                    f"🎉 <b>Code redeemed!</b>\n💰 You received <b>+{rec['value']} points</b> (Total: <b>{extra}</b>)",
                )
        else:
            vi_t, en_t = {
                "invalid": ("❌ Mã code <b>không đúng</b>. Hãy kiểm tra lại rồi gửi lại.", "❌ <b>Invalid code</b>. Please check it and try again."),
                "used": ("❌ Bạn <b>đã dùng</b> mã này rồi.", "❌ You have <b>already used</b> this code."),
                "full": ("❌ Mã này <b>đã hết lượt</b> sử dụng.", "❌ This code has <b>no uses left</b>."),
            }[verdict]
            msg = self._t(uid, vi_t, en_t)
        self.bot.send_message(chat_id, msg, reply_to_message_id=reply_to)
        return verdict

    def _ask_code(self, chat_id: int, uid: int, reply_to: Optional[int] = None) -> None:
        with self.lock:
            self.code_wait[uid] = {"exp": time.time() + 300, "fails": 0}
            self.key_wait.pop(uid, None)
        self.bot.send_message(
            chat_id,
            self._t(
                uid,
                "🎁 <b>NHẬP MÃ QUÀ TẶNG</b>\nHãy <b>gửi mã code</b> của bạn vào khung chat này (hoặc gõ <code>/code MÃ</code>).",
                "🎁 <b>REDEEM A GIFT CODE</b>\nPlease <b>send your code</b> in this chat (or type <code>/code CODE</code>).",
            ),
            reply_to_message_id=reply_to,
        )

    def _try_code_wait(self, m: Message, txt: str) -> bool:
        uid = m.from_user.id
        with self.lock:
            w = self.code_wait.get(uid)
            if not w:
                return False
            if time.time() > float(w.get("exp", 0)):
                self.code_wait.pop(uid, None)
                return False
            if self.user_report_state.get(uid):
                return False
        if self.maint_blocks("code", uid):
            return False
        verdict = self._reply_redeem(m.chat.id, uid, m.message_id, txt)
        with self.lock:
            if verdict == "invalid":
                w["fails"] = float(w.get("fails", 0)) + 1
                if w["fails"] >= 5:
                    self.code_wait.pop(uid, None)
            else:
                self.code_wait.pop(uid, None)
        return True

    def is_welcome_group(self, chat: Chat) -> bool:
        if getattr(chat, "type", "") not in ("group", "supergroup"):
            return False
        if self.allowed_chat(chat):
            return True
        with self.lock:
            return chat.id in (self.group_ids.get("group1"), self.group_ids.get("group2"))

    def _make_group_link(self, chat: Chat) -> str:
        """Link mời cho nhóm (không thu hồi link cũ của nhóm). Rỗng nếu bot thiếu quyền."""
        if getattr(chat, "username", None):
            return f"https://t.me/{chat.username}"
        try:
            res = self.bot.create_chat_invite_link(chat.id, name="TikBot")
            return str(getattr(res, "invite_link", "") or "")
        except Exception as exc:
            logger.warning("Không tạo được link mời cho %s: %s", chat.id, exc)
            return ""

    def process_fl(self, m: Message, target: str, charged_points: int = 0) -> None:
        clean_target = normalize_username(target)
        tag = self.user_tag(m.from_user)
        wait = self.bot.send_message(m.chat.id, f"<b>{tag} please wait a moment..</b>", reply_to_message_id=m.message_id)
        with self.lock:
            self.stats.manual_requests += 1
            self.save_stats_locked()
        before_fut = self.pool.submit(self.fetch_follower_count, clean_target) if FOLLOW_VERIFY_DELAY > 0 else None
        try:
            data = self.call_api(clean_target, DEFAULT_USER_ID)
        except Exception as exc:
            if charged_points > 0:
                self.add_points(m.from_user.id, charged_points, reason="refund_fl_error")
            with self.lock:
                self.stats.manual_errors += 1
                self.save_stats_locked()
            self.bot.edit_message_text(f"<b>Hi {tag}\nError: {esc(exc)}</b>", wait.chat.id, wait.message_id)
            return
        code = data.get("code")
        if code == "not_found":
            if charged_points > 0:
                self.add_points(m.from_user.id, charged_points, reason="refund_fl_not_found")
            with self.lock:
                self.stats.manual_not_found += 1
                self.save_stats_locked()
            self.bot.edit_message_text(f"<b>Hi {tag}\nUser: @{esc(clean_target)}\nTikTok account not found.</b>", wait.chat.id, wait.message_id)
            return
        if code == "cooldown":
            if charged_points > 0:
                self.add_points(m.from_user.id, charged_points, reason="refund_fl_cooldown")
            mins = self.cooldown_mins(data)
            with self.lock:
                self.stats.manual_cooldown += 1
                self.save_stats_locked()
            self.bot.edit_message_text(f"<b>{tag} please wait {mins} minutes to continue.</b>", wait.chat.id, wait.message_id)
            return
        if self.is_no_resource(data):
            if charged_points > 0:
                self.add_points(m.from_user.id, charged_points, reason="refund_fl_no_resource")
            self.bot.edit_message_text(f"<b>{tag}</b>\n{self._no_resource_text(m.from_user.id)}", wait.chat.id, wait.message_id)
            return
        amt = int(data.get("delivery", {}).get("amount", 0) or 0)
        with self.lock:
            self.stats.manual_success += 1
            self.stats.manual_added_total += amt
            self.save_stats_locked()
        logger.info("fl raw response @%s: %s", clean_target, json.dumps(data, ensure_ascii=False)[:400])
        uid_ = m.from_user.id
        head = f"<b>Hi {tag}\nUser: @{esc(clean_target)}\n\nAdded => +{amt}</b>"
        note = self._t(uid_, "(số theo API báo, thực nhận có thể thấp hơn)", "(amount reported by the API, the real result may be lower)")
        self.bot.edit_message_text(f"{head}\n<i>{note}</i>", wait.chat.id, wait.message_id)
        before: Optional[int] = None
        if before_fut is not None:
            try:
                before = before_fut.result(timeout=12)
            except Exception:
                before = None
        if before is not None and FOLLOW_VERIFY_DELAY > 0:
            threading.Timer(FOLLOW_VERIFY_DELAY, self._verify_followers, args=(wait.chat.id, wait.message_id, head, clean_target, before, amt, uid_)).start()

    def fetch_follower_count(self, username: str) -> Optional[int]:
        """Đọc số follower công khai từ trang TikTok (có thể thất bại -> None, không ảnh hưởng buff)."""
        try:
            r = self.session.get(
                f"https://www.tiktok.com/@{normalize_username(username)}",
                headers={"User-Agent": HEADERS["User-Agent"], "Accept": "text/html,application/xhtml+xml", "Accept-Language": "en-US,en;q=0.9"},
                timeout=10,
            )
            if r.status_code != 200:
                return None
            mt = re.search(r'"followerCount"\s*:\s*(\d+)', r.text)
            return int(mt.group(1)) if mt else None
        except Exception:
            return None

    def _verify_followers(self, chat_id: int, msg_id: int, head: str, username: str, before: int, claimed: int, uid: int) -> None:
        after = self.fetch_follower_count(username)
        if after is None:
            return
        delta = after - before
        mins = max(1, FOLLOW_VERIFY_DELAY // 60)
        line = self._t(
            uid,
            f"📊 Kiểm tra thực tế sau {mins} phút: <b>{delta:+d}</b> follow (API báo +{claimed})",
            f"📊 Real check after {mins} min: <b>{delta:+d}</b> followers (API said +{claimed})",
        )
        try:
            self.bot.edit_message_text(f"{head}\n{line}", chat_id, msg_id)
        except Exception:
            pass

    def _log_group(self, text: str) -> None:
        try:
            self.bot.send_message(AUTO_LOG_GROUP, text)
        except Exception as exc:
            logger.warning("Không gửi được log group: %s", exc)

    def run_auto_once(self, target: str, by_tag: str) -> None:
        with self.lock:
            _job = self.auto_jobs.get(target)
            _kind = _job.kind if _job else "fl"
        if _kind != "fl":
            self._run_engage_auto_once(target, _kind)
            return
        clean_target = normalize_username(target)
        try:
            data = self.call_api(clean_target, DEFAULT_USER_ID)
        except Exception as exc:
            _blk = isinstance(exc, UpstreamBlocked)
            self._update_auto_job_status(clean_target, "blocked" if _blk else "error", 0, retry_mins=3 if _blk else 0)
            self._log_group(f"<b>Auto Fl\n@{esc(clean_target)}\nError: {esc(exc)}</b>")
            return
        code = data.get("code")
        if code == "not_found":
            self._update_auto_job_status(clean_target, "not_found", 0)
            self._log_group(f"<b>Auto Fl\n@{esc(clean_target)}\nTikTok account not found.</b>")
            return
        if code == "cooldown":
            mins = self.cooldown_mins(data)
            self._update_auto_job_status(clean_target, f"cooldown:{mins}m", 0, retry_mins=mins)
            self._log_group(f"<b>Auto Fl\n@{esc(clean_target)}\nCooldown: {mins}m</b>")
            return
        if self.is_no_resource(data):
            self._update_auto_job_status(clean_target, "no_resource", 0, retry_mins=NO_RESOURCE_RETRY_MINS)
            self._log_group(f"<b>Auto Fl\n@{esc(clean_target)}\n⚠️ Hết tài nguyên</b>")
            return
        amt = int(data.get("delivery", {}).get("amount", 0) or 0)
        self._update_auto_job_status(clean_target, "ok", amt)
        self._log_group(f"<b>Auto Fl\n@{esc(clean_target)}\nFl cộng +{amt}</b>")

    def _update_auto_job_status(self, target: str, status: str, added: int, retry_mins: int = 0) -> None:
        finished: Optional[AutoJob] = None
        with self.lock:
            job = self.auto_jobs.get(target)
            self.stats.auto_runs += 1
            if job is None or job.kind == "fl":
                self.stats.auto_added_total += added
            if job:
                job.runs += 1
                job.total_added += added
                job.last_status = status
                if retry_mins > 0:
                    # Server báo cooldown: đồng hồ đếm ngược phản ánh đúng thời điểm thử lại.
                    job.next_at = time.time() + retry_mins * 60 + 5
                if job.is_fixed() and (job.total_added >= job.goal or status == "not_found"):
                    finished = AutoJob.from_dict(job.to_dict(), time.time())
                    del self.auto_jobs[target]
                    self._countdown_last.pop(target, None)
                else:
                    self._countdown_last[target] = 0.0  # cập nhật tin nhắn đồng hồ ở tick kế tiếp
            self.save_auto_jobs()
            self.save_stats_locked()
        if finished is not None:
            self._finish_fixed_job(target, finished)

    def auto_loop(self) -> None:
        while True:
            time.sleep(AUTO_POLL_INTERVAL)
            now = time.time()
            due: List[Tuple[str, str]] = []
            with self.lock:
                for target, job in list(self.auto_jobs.items()):
                    if now >= job.next_at:
                        if job.feature() in self.maint and not self.is_admin(job.owner_id):
                            job.next_at = now + 60
                            job.last_status = "maintenance"
                            self._countdown_last[target] = 0.0
                            continue
                        job.next_at = now + AUTO_INTERVAL
                        job.last_status = "running"
                        self._countdown_last[target] = 0.0
                        due.append((target, job.by))
                if due:
                    self.save_auto_jobs()
            for target, by_tag in due:
                self.pool.submit(self.run_auto_once, target, by_tag)

    # ---- đồng hồ đếm ngược ---------------------------------------------------

    def _job_extra(self, job: AutoJob) -> str:
        extra = f" | ⏱ {fmt_mmss(job.next_at - time.time())}"
        if job.is_fixed():
            extra += f" | 🎯 {job.total_added}/{job.goal}"
        return extra

    @staticmethod
    def _status_label(status: str, lang: str) -> str:
        en = lang == "en"
        if status == "running":
            return "🔄 Running..." if en else "🔄 Đang chạy lượt..."
        if status == "pending":
            return "Waiting for first run" if en else "Chờ lượt đầu"
        if status == "blocked":
            return "⚠️ Server blocked us, retrying soon" if en else "⚠️ Máy chủ buff chặn kết nối, sắp thử lại"
        if status == "maintenance":
            return "🛠 Under maintenance (paused)" if en else "🛠 Đang bảo trì (tạm dừng)"
        if status == "no_resource":
            return "⚠️ Out of resources, will retry" if en else "⚠️ Hết tài nguyên, sẽ thử lại"
        if status == "ok":
            return "✅ Last run OK" if en else "✅ Lượt trước thành công"
        if status == "error":
            return "⚠️ API error (will retry)" if en else "⚠️ Lỗi API (sẽ thử lại)"
        if status == "not_found":
            return "❌ TikTok account not found" if en else "❌ Không tìm thấy tài khoản"
        if status.startswith("cooldown:"):
            return f"⏸ Cooldown {esc(status.split(':', 1)[1])}"
        return esc(status)

    def build_job_text(self, target: str, job: AutoJob, lang: str = "vi") -> str:
        en = lang == "en"
        now = time.time()
        remain = max(0.0, job.next_at - now)
        pct = 100.0 * (1.0 - remain / AUTO_INTERVAL) if AUTO_INTERVAL > 0 else 100.0
        running = job.last_status == "running"
        if running:
            sand = "🔄"
        else:
            sand = "⏳" if int(now // COUNTDOWN_EDIT_INTERVAL) % 2 == 0 else "⌛"
        fixed = job.is_fixed()
        icon = "🎯" if fixed else "🤖"
        title = ("FIXED FOLLOW" if en else "FOLO CỐ ĐỊNH") if fixed else "AUTO FOLLOW"
        if job.kind != "fl":
            svc = ENGAGE_SERVICES.get(job.kind, {})
            icon = svc.get("icon", "🤖")
            title = "AUTO " + str(svc.get("name_en" if en else "name_vi", job.kind)).upper()
        lines = [
            f"{icon} <b>{title} — {esc(job.disp(target))}</b>",
            "━━━━━━━━━━━━━━━━━━━━",
            f"👤 {'Owner' if en else 'Người tạo'}: {job.by}",
            f"{sand} {'Next run in' if en else 'Lượt kế tiếp sau'}: <b>{fmt_mmss(remain)}</b>",
            f"<code>{progress_bar(pct)}</code> {int(pct)}%",
            f"📈 {'Sent (per API)' if en else 'Đã gửi (theo API)'}: <b>+{job.total_added}</b> • 🔁 {job.runs} {'runs' if en else 'lượt'}",
        ]
        if job.kind != "fl" and job.url:
            lines.insert(2, f'🎬 <a href="{html.escape(job.url, quote=True)}">{"Open video" if en else "Mở video"}</a>')
        if fixed:
            gp = min(100.0, 100.0 * job.total_added / job.goal)
            lines.append(f"🎯 {'Goal' if en else 'Mục tiêu'}: <b>{job.total_added}/{job.goal}</b>")
            lines.append(f"<code>{progress_bar(gp)}</code> {int(gp)}%")
        lines.append(f"📌 {'Status' if en else 'Trạng thái'}: <i>{self._status_label(job.last_status, lang)}</i>")
        lines.append("━━━━━━━━━━━━━━━━━━━━")
        lines.append(f"🕒 <code>{vn_now().strftime('%H:%M:%S')}</code> • ⏹ /stop")
        return "\n".join(lines)

    def _job_stop_markup(self, target: str, lang: str = "vi", job: Optional[AutoJob] = None) -> InlineKeyboardMarkup:
        kb = InlineKeyboardMarkup(row_width=1)
        shown = job.disp(target) if job else f"@{target}"
        label = f"⏹ Stop {shown}" if lang == "en" else f"⏹ Dừng {shown}"
        kb.add(InlineKeyboardButton(label, callback_data=f"stop_auto:{target}"))
        return kb

    def countdown_loop(self) -> None:
        while True:
            time.sleep(COUNTDOWN_TICK)
            try:
                self._countdown_tick()
            except Exception as exc:
                logger.warning("Countdown lỗi: %s", exc)

    def _countdown_tick(self) -> None:
        now = time.time()
        todo: List[Tuple[str, AutoJob]] = []
        with self.lock:
            for target, job in self.auto_jobs.items():
                if not job.msg_id or not job.chat_id:
                    continue
                if now - self._countdown_last.get(target, 0.0) >= COUNTDOWN_EDIT_INTERVAL:
                    todo.append((target, AutoJob.from_dict(job.to_dict(), now)))
                    self._countdown_last[target] = now
        for target, job in todo:
            self._edit_job_message(target, job)
            time.sleep(0.2)

    def _edit_job_message(self, target: str, job: AutoJob) -> None:
        lang = self.get_user_lang(job.owner_id)
        try:
            self.bot.edit_message_text(
                self.build_job_text(target, job, lang),
                job.chat_id,
                job.msg_id,
                reply_markup=self._job_stop_markup(target, lang, job),
            )
        except ApiTelegramException as exc:
            desc = str(getattr(exc, "description", exc)).lower()
            if "not modified" in desc:
                return
            if "too many requests" in desc or getattr(exc, "error_code", 0) == 429:
                retry = 10
                try:
                    retry = int(exc.result_json.get("parameters", {}).get("retry_after", 10))
                except Exception:
                    pass
                with self.lock:
                    self._countdown_last[target] = time.time() + retry
                return
            if any(k in desc for k in ("not found", "can't be edited", "chat not found", "kicked", "forbidden")):
                with self.lock:
                    j = self.auto_jobs.get(target)
                    if j and j.msg_id == job.msg_id:
                        j.msg_id = 0  # ngừng cập nhật tin nhắn đã mất, job vẫn chạy bình thường
                        self.save_auto_jobs()
        except Exception as exc:
            logger.debug("Edit job message lỗi: %s", exc)

    def _mark_job_stopped(self, target: str, job: AutoJob) -> None:
        if not (job.chat_id and job.msg_id):
            return
        en = self.get_user_lang(job.owner_id) == "en"
        lines = [
            f"⏹ <b>{'STOPPED' if en else 'ĐÃ DỪNG'} — {esc(job.disp(target))}</b>",
            "━━━━━━━━━━━━━━━━━━━━",
            f"📈 {'Sent (per API)' if en else 'Đã gửi (theo API)'}: <b>+{job.total_added}</b> • 🔁 {job.runs} {'runs' if en else 'lượt'}",
        ]
        if job.is_fixed():
            lines.append(f"🎯 {job.total_added}/{job.goal}")
        try:
            self.bot.edit_message_text("\n".join(lines), job.chat_id, job.msg_id)
        except Exception:
            pass

    def _finish_fixed_job(self, target: str, job: AutoJob) -> None:
        """Job /folocd kết thúc (đủ mục tiêu hoặc không tìm thấy tài khoản)."""
        en = self.get_user_lang(job.owner_id) == "en"
        reached = job.total_added >= job.goal
        if reached:
            title = f"🎉 <b>{'FIXED FOLLOW COMPLETE' if en else 'HOÀN TẤT FOLO CỐ ĐỊNH'} — @{esc(target)}</b>"
            tail = "✅ Stopped automatically." if en else "✅ Đã tự động dừng."
        else:
            title = f"❌ <b>{'STOPPED' if en else 'ĐÃ DỪNG'} — @{esc(target)}</b>"
            tail = "TikTok account not found." if en else "Không tìm thấy tài khoản TikTok."
        text = (
            f"{title}\n━━━━━━━━━━━━━━━━━━━━\n"
            f"🎯 {'Goal' if en else 'Mục tiêu'}: <b>{job.goal}</b>\n"
            f"📈 {'Sent (per API)' if en else 'Đã gửi (theo API)'}: <b>+{job.total_added}</b> • 🔁 {job.runs} {'runs' if en else 'lượt'}\n"
            f"{tail}"
        )
        if job.chat_id and job.msg_id:
            try:
                self.bot.edit_message_text(text, job.chat_id, job.msg_id)
            except Exception:
                pass
        if job.chat_id:
            try:
                self.bot.send_message(job.chat_id, f"{job.by}\n{text}")
            except Exception:
                pass
        self._log_group(text)
        self.audit.log_event(job.owner_id, "folocd_done", f"target={target} goal={job.goal} added={job.total_added}")

    def _auto_group_ok(self, uid: int) -> bool:
        """Mặc định KHÔNG yêu cầu nhóm xác thực cho /auto (VIP là đủ)."""
        if self.is_admin(uid) or not AUTO_REQUIRE_AUTH_GROUP:
            return True
        ok, reason = self.check_member_status(AUTO_AUTH_GROUP, uid)
        if ok:
            return True
        if VERIFY_FAIL_OPEN and self._is_config_problem(reason):
            self._warn_admin_group_problem("AUTO_AUTH_GROUP", AUTO_AUTH_GROUP, reason)
            return True
        return False

    def _start_job(self, m: Message, target: str, mode: str, goal: int = 0, kind: str = "fl", url: str = "") -> None:
        u = m.from_user
        tag = self.user_tag(u)
        lang = self.get_user_lang(u.id)
        with self.lock:
            old_key = self._find_job_key_locked(target)
            old = AutoJob.from_dict(self.auto_jobs[old_key].to_dict(), time.time()) if old_key else None
        if old and not self.is_admin(u.id) and int(old.owner_id) != int(u.id):
            self.bot.send_message(
                m.chat.id,
                self._t(
                    u.id,
                    f"❌ <code>{esc(job_label(kind, target))}</code> đang được người khác treo.",
                    f"❌ <code>{esc(job_label(kind, target))}</code> is already running for another user.",
                ),
                reply_to_message_id=m.message_id,
            )
            return
        job = AutoJob(
            by=tag,
            next_at=time.time() + AUTO_INTERVAL,
            owner_id=u.id,
            mode=mode,
            goal=goal,
            chat_id=m.chat.id,
            last_status="running",
            kind=kind,
            url=url,
        )
        with self.lock:
            if old_key and old_key != target:
                self.auto_jobs.pop(old_key, None)
            self.auto_jobs[target] = job
            self._countdown_last[target] = time.time()
            self.save_auto_jobs()
        if old is not None:
            self._mark_job_stopped(target, old)  # tin đếm ngược cũ không còn cập nhật
        self.audit.log_event(u.id, "auto_start" if mode == "auto" else "folocd_start", f"target={target} goal={goal}")
        sent = self.bot.send_message(
            m.chat.id,
            self.build_job_text(target, job, lang),
            reply_markup=self._job_stop_markup(target, lang, job),
            reply_to_message_id=m.message_id,
        )
        with self.lock:
            if self.auto_jobs.get(target) is job:
                job.msg_id = sent.message_id
                self.save_auto_jobs()
        self.pool.submit(self.run_auto_once, target, tag)

    # --------------------------------------------------------------------------
    # --------------------------------------------------------------------------
    # DỪNG AUTO BUFF (v4.1)
    # --------------------------------------------------------------------------

    def _find_job_key_locked(self, target: str) -> Optional[str]:
        low = target.lower()
        for key, job in self.auto_jobs.items():
            if key.lower() == low or (job.url and job.url == target):
                return key
        return None

    def list_stoppable_jobs(self, uid: int, own_only: bool = False) -> List[Tuple[str, AutoJob]]:
        """Kênh mà uid được phép dừng. Admin (own_only=False) thấy toàn bộ hệ thống."""
        admin_all = self.is_admin(uid) and not own_only
        with self.lock:
            return [
                (t, AutoJob.from_dict(j.to_dict(), time.time()))
                for t, j in self.auto_jobs.items()
                if admin_all or int(j.owner_id) == int(uid)
            ]

    def stop_auto_job(self, uid: int, target: str) -> str:
        """Trả về: 'ok' | 'not_found' | 'forbidden'."""
        clean = normalize_username(target)
        with self.lock:
            key = self._find_job_key_locked(clean)
            if key is None:
                return "not_found"
            job = self.auto_jobs[key]
            if not self.is_admin(uid) and int(job.owner_id) != int(uid):
                return "forbidden"
            removed = AutoJob.from_dict(job.to_dict(), time.time())
            del self.auto_jobs[key]
            self._countdown_last.pop(key, None)
            self.save_auto_jobs()
        self.audit.log_event(uid, "auto_stop", f"target={clean}")
        self._mark_job_stopped(key, removed)
        return "ok"

    def stop_all_jobs(self, uid: int, own_only: bool = True) -> int:
        admin_all = self.is_admin(uid) and not own_only
        removed: List[Tuple[str, AutoJob]] = []
        with self.lock:
            keys = [t for t, j in self.auto_jobs.items() if admin_all or int(j.owner_id) == int(uid)]
            for key in keys:
                removed.append((key, self.auto_jobs.pop(key)))
                self._countdown_last.pop(key, None)
            if keys:
                self.save_auto_jobs()
        if keys:
            self.audit.log_event(uid, "auto_stop_all", f"count={len(keys)} own_only={own_only}")
        for key, job in removed:
            self._mark_job_stopped(key, job)
        return len(keys)

    def stop_markup(self, uid: int, own_only: bool = False) -> Optional[InlineKeyboardMarkup]:
        jobs = self.list_stoppable_jobs(uid, own_only=own_only)
        if not jobs:
            return None
        kb = InlineKeyboardMarkup(row_width=1)
        for target, job in jobs[:20]:
            suffix = f" 🎯{job.total_added}/{job.goal}" if job.is_fixed() else ""
            kb.add(InlineKeyboardButton(f"⏹ Dừng {job.disp(target)}{suffix}", callback_data=f"stop_auto:{target}"))
        if len(jobs) > 1:
            scope = "all" if (self.is_admin(uid) and not own_only) else "own"
            label = "⏹ Dừng tất cả (hệ thống)" if scope == "all" else "⏹ Dừng tất cả kênh của tôi"
            kb.add(InlineKeyboardButton(label, callback_data=f"stop_all:{scope}"))
        return kb

    def send_stop_panel(self, chat_id: int, uid: int, reply_to: Optional[int] = None) -> None:
        kb = self.stop_markup(uid)
        if kb is None:
            self.bot.send_message(
                chat_id,
                self._t(
                    uid,
                    "ℹ️ Bạn không có kênh nào đang treo <code>/auto</code>.",
                    "ℹ️ You have no active <code>/auto</code> targets.",
                ),
                reply_to_message_id=reply_to,
            )
            return
        self.bot.send_message(
            chat_id,
            self._t(uid, "⏹ <b>Chọn kênh muốn dừng auto:</b>", "⏹ <b>Pick a target to stop:</b>"),
            reply_markup=kb,
            reply_to_message_id=reply_to,
        )

    # --------------------------------------------------------------------------
    # THANH TOÁN VIP
    # --------------------------------------------------------------------------

    def buyvip_markup(self) -> InlineKeyboardMarkup:
        kb = InlineKeyboardMarkup(row_width=1)
        kb.add(
            InlineKeyboardButton("⚡ VIP 1 Tuần — 15.000đ (15k)", callback_data="vip_plan:week"),
            InlineKeyboardButton("🔥 VIP 1 Tháng — 30.000đ (30k)", callback_data="vip_plan:month"),
            InlineKeyboardButton("👑 VIP 1 Năm — 150.000đ (150k)", callback_data="vip_plan:year"),
        )
        return kb

    def send_buyvip_menu(self, chat_id: int, reply_to: Optional[int] = None) -> None:
        text = (
            "💎 <b>BẢNG GIÁ NÂNG CẤP VIP</b>\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "• <b>VIP 1 Tuần</b>: <code>15.000đ</code> (15k)\n"
            "• <b>VIP 1 Tháng</b>: <code>30.000đ</code> (30k)\n"
            "• <b>VIP 1 Năm</b>: <code>150.000đ</code> (150k)\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "✅ Dùng <code>/fl</code> vô hạn • Mở khóa <code>/auto</code> 15 phút\n"
            "<i>Mỗi đợt chuyển khoản sẽ được cấp 1 mã 6 ký tự riêng biệt.</i>"
        )
        self.bot.send_message(chat_id, text, reply_markup=self.buyvip_markup(), reply_to_message_id=reply_to)

    def _create_vip_order(self, uid: int, plan_key: str) -> VipOrder:
        plan = VIP_PLANS.get(plan_key, VIP_PLANS["week"])
        with self.lock:
            existing = set(self.orders.keys())
            code = generate_order_code(existing)
            memo_text = code
            order = VipOrder(
                order_code=code,
                user_id=uid,
                plan_key=plan["key"],
                plan_title=plan["title"],
                price_text=plan["price_text"],
                days=plan["days"],
                memo_text=memo_text,
                status="waiting_bill",
            )
            self.orders[code] = order
            self.save_orders_locked()
            return order

    def _submit_bill_to_admin(self, m: Message, order_code: str, plan_key: str, file_id: str) -> None:
        plan = VIP_PLANS.get(plan_key, VIP_PLANS["week"])
        u = m.from_user
        tag = self.user_tag(u)
        is_bill, code_matched, conf, note = True, False, 0.65, "Chờ Admin duyệt"
        try:
            file_info = self.bot.get_file(file_id)
            img_bytes = self.bot.download_file(file_info.file_path)
            is_bill, code_matched, conf, note = analyze_bank_bill_bytes(img_bytes, expected_code=order_code)
        except Exception as exc:
            note = f"Không đọc được file ({exc})"
        if not is_bill and conf < 0.30:
            self.bot.send_message(
                m.chat.id,
                f"❌ <b>Ảnh này không giống bill ngân hàng</b> ({esc(note)}).\n"
                f"Vui lòng gửi lại ảnh chụp giao dịch có rõ mã <code>{esc(order_code)}</code>.",
                reply_to_message_id=m.message_id,
            )
            return

        bill_id = f"BILL_{uuid.uuid4().hex[:8].upper()}"
        bill = VipBill(
            bill_id=bill_id,
            order_code=order_code,
            user_id=u.id,
            user_tag=tag,
            plan_key=plan["key"],
            plan_title=plan["title"],
            days=plan["days"],
            price_text=plan["price_text"],
            photo_file_id=file_id,
            ocr_confidence=conf,
            ocr_notes=note,
            code_matched=code_matched,
            status="pending",
        )
        with self.lock:
            self.bills[bill_id] = bill
            ord_obj = self.orders.get(order_code)
            if ord_obj:
                ord_obj.status = "bill_submitted"
                self.save_orders_locked()
            self.stats.bills_submitted += 1
            self.save_bills_locked()
            self.save_stats_locked()

        admin_kb = InlineKeyboardMarkup(row_width=2)
        admin_kb.add(
            InlineKeyboardButton("✅ Duyệt VIP", callback_data=f"bill_ok:{bill_id}"),
            InlineKeyboardButton("❌ Từ chối", callback_data=f"bill_no:{bill_id}"),
        )
        match_badge = "✅ KHỚP MÃ 6 KÝ TỰ" if code_matched else "⚠️ CẦN ADMIN KIỂM TRA MÃ"
        caption_plain = self._cap_plain(
            f"🧾 BILL MUA VIP — {bill_id}\n"
            f"• Mã CK 6 ký tự: {order_code} ({match_badge})\n"
            f"• User: {u.username or u.full_name} (ID: {u.id})\n"
            f"• Gói: {plan['title']} — {plan['price_text']}\n"
            f"• Đánh giá: {conf*100:.0f}% — {note}\n"
            f"👉 Admin bấm nút bên dưới để Duyệt hoặc Từ chối:"
        )
        for aid in ADMIN_IDS:
            try:
                sent = self.bot.send_photo(aid, file_id, caption=caption_plain, parse_mode=None, reply_markup=admin_kb)
                with self.lock:
                    b = self.bills.get(bill_id)
                    if b:
                        b.admin_chat_id = aid
                        b.admin_message_id = sent.message_id
                        self.save_bills_locked()
            except Exception as exc:
                logger.warning("Gửi bill tới admin %s lỗi: %s", aid, exc)

        self.bot.send_message(
            m.chat.id,
            f"✅ Đã tiếp nhận bill <code>{bill_id}</code> (mã CK: <code>{esc(order_code)}</code>)!\n"
            f"Bot đã chuyển ảnh bill tới Admin duyệt. Vui lòng chờ thông báo nhé!",
            reply_to_message_id=m.message_id,
        )

    def _dispatch_bug_report(self, m: Message, content: str, photo_file_id: str = "") -> None:
        u = m.from_user
        tag = self.user_tag(u)
        rid = f"REP_{uuid.uuid4().hex[:6].upper()}"
        rep = BugReport(
            report_id=rid,
            user_id=u.id,
            user_tag=tag,
            content=content,
            photo_file_id=photo_file_id,
        )
        with self.lock:
            self.reports[rid] = rep
            self.stats.reports_submitted += 1
            self.save_reports_locked()
            self.save_stats_locked()

        admin_text = (
            f"🐞 <b>BÁO LỖI MỚI — <code>{rid}</code></b>\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"• <b>Người gửi:</b> {tag} (ID: <code>{u.id}</code>)\n"
            f"• <b>Thời gian:</b> <code>{format_ts_vn(rep.created_at)}</code>\n"
            f"• <b>Nội dung:</b>\n{esc(content)}"
        )
        for aid in ADMIN_IDS:
            try:
                if photo_file_id:
                    self.bot.send_photo(
                        aid,
                        photo_file_id,
                        caption=self._cap_plain(f"🐞 BÁO LỖI {rid} | ID: {u.id} | {u.username or u.full_name}\n\n{content}"),
                        parse_mode=None,
                    )
                else:
                    self.bot.send_message(aid, admin_text)
            except Exception as exc:
                logger.warning("Gửi report tới admin %s lỗi: %s", aid, exc)

        self.bot.send_message(
            m.chat.id,
            f"✅ Đã gửi báo lỗi <code>{rid}</code> tới Admin thành công! Cảm ơn bạn đã phản hồi.",
            reply_to_message_id=m.message_id,
        )

    def register_handlers(self) -> None:
        @self.bot.message_handler(commands=["setup"])
        def cmd_setup(m: Message) -> None:
            if not self.is_admin(m.from_user.id):
                return
            text, kb = self.build_setup_panel()
            self.bot.send_message(m.chat.id, text, reply_markup=kb, reply_to_message_id=m.message_id)

        @self.bot.message_handler(commands=["setgroup1", "setgroup2"])
        def cmd_setgroup(m: Message) -> None:
            if not self.is_admin(m.from_user.id):
                return
            key = "group1" if (m.text or "").startswith("/setgroup1") else "group2"
            parts = (m.text or "").split(maxsplit=1)
            cid = parse_chat_id(parts[1]) if len(parts) >= 2 else m.chat.id
            with self.lock:
                self.group_ids[key] = cid
                self.save_group_ids_locked()
            self.bot.reply_to(m, f"✅ Đã lưu <b>{key}</b> = <code>{esc(cid)}</code>")

        @self.bot.message_handler(commands=["grantvip"])
        def cmd_grantvip(m: Message) -> None:
            if not self.is_admin(m.from_user.id):
                return
            parts = (m.text or "").split()
            if len(parts) < 3:
                self.bot.reply_to(m, "Dùng: <code>/grantvip user_id days</code>")
                return
            exp = self.grant_vip_days(int(parts[1]), int(parts[2]), source="admin_cmd")
            self.bot.reply_to(m, f"✅ Đã cấp VIP cho <code>{esc(parts[1])}</code> (HSD: <code>{format_ts_vn(exp)}</code>)")

        @self.bot.message_handler(commands=["addpoints"])
        def cmd_addpoints(m: Message) -> None:
            if not self.is_admin(m.from_user.id):
                return
            parts = (m.text or "").split()
            if len(parts) < 3:
                self.bot.reply_to(m, "Dùng: <code>/addpoints user_id points</code>")
                return
            bal = self.add_points(int(parts[1]), int(parts[2]), reason="admin_cmd")
            self.bot.reply_to(m, f"✅ Số dư mới của <code>{esc(parts[1])}</code>: <b>{bal}</b>")

        @self.bot.message_handler(commands=["report"])
        def cmd_report(m: Message) -> None:
            self.ensure_user(m.from_user)
            parts = (m.text or "").split(maxsplit=1)
            if len(parts) >= 2 and parts[1].strip():
                self._dispatch_bug_report(m, parts[1].strip())
                return
            with self.lock:
                self.user_report_state[m.from_user.id] = {"step": "wait_report"}
            self.bot.send_message(
                m.chat.id,
                "🐞 <b>BÁO LỖI CHO ADMIN</b>\n"
                "Hãy nhắn mô tả lỗi (hoặc gửi kèm ảnh chụp màn hình) ngay tại khung chat này.\n"
                "<i>Bot sẽ chuyển thẳng nội dung đó cho Admin xử lý.</i>",
                reply_to_message_id=m.message_id,
            )

        @self.bot.message_handler(commands=["start"])
        def cmd_start(m: Message) -> None:
            self.ensure_user(m.from_user)
            parts = (m.text or "").split(maxsplit=1)
            ref_code = parts[1].strip() if len(parts) == 2 else ""
            if ref_code and REF_CODE_PATTERN.match(ref_code):
                referrer_id: Optional[int] = None
                with self.lock:
                    for p in self.users.values():
                        if p.ref_code == ref_code and p.user_id != m.from_user.id:
                            referrer_id = p.user_id
                            break
                if referrer_id is not None and not self.audit.has_referral(m.from_user.id):
                    if self.audit.record_referral(m.from_user.id, referrer_id, ref_code, SHARE_REWARD_POINTS):
                        bal_ref = self.add_points(referrer_id, SHARE_REWARD_POINTS, reason=f"ref_{m.from_user.id}")
                        bal_new = self.add_points(m.from_user.id, SHARE_REWARD_POINTS, reason=f"by_{referrer_id}")
                        with self.lock:
                            self.stats.referrals_completed += 1
                            if str(referrer_id) in self.users:
                                self.users[str(referrer_id)].referral_count += 1
                            if str(m.from_user.id) in self.users and self.users[str(m.from_user.id)].referred_by is None:
                                self.users[str(m.from_user.id)].referred_by = referrer_id
                            self.save_users_locked()
                            self.save_stats_locked()
                        try:
                            self.bot.send_message(referrer_id, f"🎉 Bạn được cộng <b>+{SHARE_REWARD_POINTS} điểm</b> (Tổng: <b>{bal_ref}</b>).")
                        except Exception:
                            pass
                        self.bot.send_message(m.chat.id, f"🎉 Cả 2 bên được cộng <b>+{SHARE_REWARD_POINTS} điểm</b> (Tổng: <b>{bal_new}</b>).")
            if not self.require_verified(m.chat.id, m.from_user, action="start", reply_to_message_id=m.message_id):
                return
            self.send_animated_menu(m.chat.id, m.from_user, reply_to=m.message_id)

        @self.bot.message_handler(commands=["menu"])
        def cmd_menu(m: Message) -> None:
            if not self.require_verified(m.chat.id, m.from_user, action="menu", reply_to_message_id=m.message_id):
                return
            self.send_animated_menu(m.chat.id, m.from_user, reply_to=m.message_id)

        @self.bot.message_handler(commands=["hoatdong", "activity"])
        def cmd_hoatdong(m: Message) -> None:
            if not self.require_verified(m.chat.id, m.from_user, action="hoatdong", reply_to_message_id=m.message_id):
                return
            self.bot.send_message(
                m.chat.id,
                self.build_activity_text(m.from_user),
                reply_markup=self.stop_markup(m.from_user.id, own_only=True),
                reply_to_message_id=m.message_id,
            )

        @self.bot.message_handler(commands=["lang", "language"])
        def cmd_lang(m: Message) -> None:
            self.ensure_user(m.from_user)
            parts = (m.text or "").split()
            if len(parts) >= 2 and parts[1].lower() in ("vi", "vn", "viet", "vietnamese", "en", "eng", "english"):
                chosen = "en" if parts[1].lower().startswith("en") else "vi"
                self.set_user_lang(m.from_user.id, chosen)
                if chosen == "en":
                    self.bot.send_message(
                        m.chat.id,
                        "🇬🇧 <b>Language updated to English!</b>\nType <code>/menu</code> or <code>/hoatdong</code> to continue.",
                        reply_to_message_id=m.message_id,
                    )
                else:
                    self.bot.send_message(
                        m.chat.id,
                        "🇻🇳 <b>Đã chuyển ngôn ngữ về Tiếng Việt (bản gốc)!</b>\nGõ <code>/menu</code> hoặc <code>/hoatdong</code> để tiếp tục.",
                        reply_to_message_id=m.message_id,
                    )
                return
            cur = self.get_user_lang(m.from_user.id)
            cur_label = "🇬🇧 English" if cur == "en" else "🇻🇳 Tiếng Việt"
            self.bot.send_message(
                m.chat.id,
                f"🌐 <b>Chọn ngôn ngữ / Choose Language</b>\n"
                f"Hiện tại / Current: <b>{cur_label}</b>",
                reply_markup=self.language_markup(),
                reply_to_message_id=m.message_id,
            )

        @self.bot.message_handler(commands=["user"])
        def cmd_user(m: Message) -> None:
            if not self.require_verified(m.chat.id, m.from_user, action="user", reply_to_message_id=m.message_id):
                return
            target_uid = m.from_user.id
            parts = (m.text or "").split()
            if len(parts) >= 2 and self.is_admin(m.from_user.id) and parts[1].isdigit():
                target_uid = int(parts[1])
            role_txt, rem_txt, pts_txt = self.get_vip_remaining_info(target_uid)
            prof = self.users.get(str(target_uid))
            uname_txt = f"@{esc(prof.username)}" if (prof and prof.username) else "Không có"
            ref_code = esc(prof.ref_code) if (prof and prof.ref_code) else "Chưa có"
            self.bot.send_message(
                m.chat.id,
                (
                    f"🪪 <b>TRẠNG THÁI TÀI KHOẢN</b>\n"
                    f"━━━━━━━━━━━━━━━━━━━━\n"
                    f"• ID: <code>{target_uid}</code> ({uname_txt})\n"
                    f"• Vai trò: <b>{role_txt}</b>\n"
                    f"• Trạng thái VIP: <b>{rem_txt}</b>\n"
                    f"• Điểm hiện có: <b>{pts_txt}</b>\n"
                    f"• Mã giới thiệu: <code>{ref_code}</code>"
                ),
                reply_to_message_id=m.message_id,
            )

        @self.bot.message_handler(commands=["profile"])
        def cmd_profile(m: Message) -> None:
            if not self.require_verified(m.chat.id, m.from_user, action="profile", reply_to_message_id=m.message_id):
                return
            prof = self.ensure_user(m.from_user)
            vip_str = "👑 ADMIN VÔ HẠN" if self.is_admin(m.from_user.id) else (f"💎 VIP ({format_ts_vn(prof.vip_until)})" if prof.is_vip() else "🔹 Thường")
            pts_str = "∞" if self.is_admin(m.from_user.id) else str(prof.points)
            self.bot.send_message(
                m.chat.id,
                f"👤 <b>HỒ SƠ</b>\n• Hạng: <b>{vip_str}</b>\n• Điểm: <b>{pts_str}</b>\n• Đã mời: <b>{prof.referral_count}</b>\n• Mã: <code>{esc(prof.ref_code)}</code>",
                reply_to_message_id=m.message_id,
            )

        @self.bot.message_handler(commands=["buyvip"])
        def cmd_buyvip(m: Message) -> None:
            if not self.require_verified(m.chat.id, m.from_user, action="buyvip", reply_to_message_id=m.message_id):
                return
            self.send_buyvip_menu(m.chat.id, reply_to=m.message_id)

        @self.bot.message_handler(commands=["share"])
        def cmd_share(m: Message) -> None:
            if not self.require_verified(m.chat.id, m.from_user, action="share", reply_to_message_id=m.message_id):
                return
            prof = self.ensure_user(m.from_user)
            link = f"https://t.me/{self.get_bot_username()}?start={prof.ref_code}"
            self.bot.send_message(
                m.chat.id,
                f"🔗 <b>LINK CHIA SẺ RIÊNG</b>\n• Code: <code>{esc(prof.ref_code)}</code>\n• Link: <code>{esc(link)}</code>\n• Thưởng: <b>+{SHARE_REWARD_POINTS} điểm</b> mỗi lượt bạn mới /start (vô hạn lần share)",
                reply_to_message_id=m.message_id,
            )

        @self.bot.message_handler(commands=["checkin"])
        def cmd_checkin(m: Message) -> None:
            if not self.require_verified(m.chat.id, m.from_user, action="checkin", reply_to_message_id=m.message_id):
                return
            now_vn = vn_now()
            today_str = now_vn.strftime("%Y-%m-%d")
            if not self.is_admin(m.from_user.id) and now_vn.hour < CHECKIN_HOUR_VN:
                self.bot.send_message(m.chat.id, "🕛 Điểm danh mở lúc <b>12:00 trưa</b> (GMT+7).", reply_to_message_id=m.message_id)
                return
            prof = self.ensure_user(m.from_user)
            if not self.is_admin(m.from_user.id) and prof.last_checkin_date_vn == today_str:
                self.bot.send_message(m.chat.id, "✅ Hôm nay bạn đã điểm danh rồi.", reply_to_message_id=m.message_id)
                return
            with self.lock:
                p = self.users.get(str(m.from_user.id))
                if p:
                    p.last_checkin_date_vn = today_str
                    p.points += CHECKIN_REWARD_POINTS
                    p.updated_at = time.time()
                    bal = p.points
                else:
                    bal = CHECKIN_REWARD_POINTS
                self.stats.checkins_total += 1
                self.save_users_locked()
                self.save_stats_locked()
            self.bot.send_message(m.chat.id, f"🎉 Điểm danh thành công! <b>+{CHECKIN_REWARD_POINTS} điểm</b> (Tổng: <b>{bal}</b>).", reply_to_message_id=m.message_id)

        @self.bot.message_handler(commands=["fl"])
        def cmd_fl(m: Message) -> None:
            if self.maint_gate(m, "fl"):
                return
            parts = (m.text or "").split()
            target = normalize_username(parts[1]) if len(parts) >= 2 else ""
            if not self.require_verified(m.chat.id, m.from_user, action="fl", target=target, reply_to_message_id=m.message_id):
                return
            if not self.is_admin(m.from_user.id) and not self.allowed_chat(m.chat, m.from_user.id):
                uid_ = m.from_user.id
                if m.chat.type == "private":
                    txt = self._t(
                        uid_,
                        "💎 Nhắn riêng với bot chỉ dành cho <b>VIP</b>. Thành viên thường hãy dùng <code>/fl</code> trong nhóm được cấp phép, hoặc <code>/buyvip</code>.",
                        "💎 Private chat with the bot is for <b>VIP</b> only. Free members: use <code>/fl</code> in an approved group, or <code>/buyvip</code>.",
                    )
                else:
                    txt = self._t(
                        uid_,
                        "❌ Nhóm này chưa được Admin cấp phép dùng <code>/fl</code>. (VIP có thể nhắn riêng với bot.)",
                        "❌ This group is not approved for <code>/fl</code>. (VIP can chat with the bot privately.)",
                    )
                self.bot.send_message(m.chat.id, txt, reply_to_message_id=m.message_id)
                return
            if len(parts) < 2 or not is_valid_tiktok_username(target):
                self.bot.send_message(m.chat.id, "<b>Usage: /fl username</b>", reply_to_message_id=m.message_id)
                return
            charged = 0
            if not self.is_vip_user(m.from_user.id):
                prof = self.ensure_user(m.from_user)
                if prof.points < FL_POINT_COST:
                    self.bot.send_message(m.chat.id, "❌ Không đủ điểm! Dùng <code>/share</code>, <code>/checkin</code> hoặc <code>/buyvip</code>.", reply_to_message_id=m.message_id)
                    return
                self.add_points(m.from_user.id, -FL_POINT_COST, reason=f"fl_{target}")
                charged = FL_POINT_COST
            self.pool.submit(self.process_fl, m, target, charged)

        @self.bot.message_handler(commands=["auto"])
        def cmd_auto(m: Message) -> None:
            if self.maint_gate(m, "auto"):
                return
            parts = (m.text or "").split()
            target = normalize_username(parts[1]) if len(parts) >= 2 else ""
            if not self.require_verified(m.chat.id, m.from_user, action="auto", target=target, reply_to_message_id=m.message_id):
                return
            u = m.from_user
            if not self.is_vip_user(u.id):
                self.bot.send_message(m.chat.id, "💎 <b>/auto chỉ dành cho VIP & Admin!</b> Dùng <code>/buyvip</code>.", reply_to_message_id=m.message_id)
                return
            if not self._auto_group_ok(u.id):
                self.bot.send_message(m.chat.id, "<b>Only members of the authorized group can use /auto.</b>", reply_to_message_id=m.message_id)
                return
            if len(parts) < 2 or not is_valid_tiktok_username(target):
                self.bot.send_message(m.chat.id, "<b>Usage: /auto username</b>", reply_to_message_id=m.message_id)
                return
            self._start_job(m, target, "auto", 0)

        @self.bot.message_handler(commands=["folocd"])
        def cmd_folocd(m: Message) -> None:
            if self.maint_gate(m, "folocd"):
                return
            parts = (m.text or "").split()
            target = normalize_username(parts[1]) if len(parts) >= 2 else ""
            goal_raw = parts[2].replace(".", "").replace(",", "") if len(parts) >= 3 else ""
            hint = f"{target} {goal_raw}".strip()
            if not self.require_verified(m.chat.id, m.from_user, action="folocd", target=hint, reply_to_message_id=m.message_id):
                return
            u = m.from_user
            if not self.is_vip_user(u.id):
                self.bot.send_message(m.chat.id, "💎 <b>/folocd chỉ dành cho VIP & Admin!</b> Dùng <code>/buyvip</code>.", reply_to_message_id=m.message_id)
                return
            if not self._auto_group_ok(u.id):
                self.bot.send_message(m.chat.id, "<b>Only members of the authorized group can use /folocd.</b>", reply_to_message_id=m.message_id)
                return
            if len(parts) < 3 or not is_valid_tiktok_username(target) or not goal_raw.isdigit() or int(goal_raw) <= 0:
                self.bot.send_message(
                    m.chat.id,
                    "🎯 <b>Cú pháp:</b> <code>/folocd username số_folo</code>\n"
                    "Ví dụ: <code>/folocd tiktokid 500</code> — buff đủ 500 follow thì tự dừng.",
                    reply_to_message_id=m.message_id,
                )
                return
            goal = int(goal_raw)
            if goal > FOLOCD_MAX_GOAL:
                self.bot.send_message(m.chat.id, f"❌ Tối đa <b>{FOLOCD_MAX_GOAL}</b> folo mỗi lệnh.", reply_to_message_id=m.message_id)
                return
            self._start_job(m, target, "fixed", goal)

        @self.bot.message_handler(commands=["stop"])
        def cmd_stop(m: Message) -> None:
            # Không yêu cầu xác minh nhóm: dừng auto của chính mình luôn được phép.
            # Quyền dừng được kiểm tra theo chủ kênh (owner_id) hoặc Admin.
            self.ensure_user(m.from_user)
            uid = m.from_user.id
            parts = (m.text or "").split()
            if len(parts) < 2:
                self.send_stop_panel(m.chat.id, uid, reply_to=m.message_id)
                return
            arg = normalize_username(parts[1])
            if arg.lower() == "all":
                n = self.stop_all_jobs(uid, own_only=True)
                if n:
                    self.bot.send_message(
                        m.chat.id,
                        self._t(uid, f"⏹ Đã dừng <b>{n}</b> kênh auto của bạn.", f"⏹ Stopped <b>{n}</b> of your auto targets."),
                        reply_to_message_id=m.message_id,
                    )
                else:
                    self.bot.send_message(
                        m.chat.id,
                        self._t(uid, "ℹ️ Bạn không có kênh nào đang treo.", "ℹ️ You have no active targets."),
                        reply_to_message_id=m.message_id,
                    )
                return
            is_video_arg = ":" in arg or arg.lower().startswith("http")
            if not (is_video_arg or is_valid_tiktok_username(arg)):
                self.bot.send_message(m.chat.id, "<b>Usage: /stop username</b> | <b>/stop link_video</b> | <b>/stop all</b>", reply_to_message_id=m.message_id)
                return
            shown = arg if is_video_arg else f"@{arg}"
            res = self.stop_auto_job(uid, arg)
            if res == "ok":
                text = self._t(uid, f"⏹ Đã dừng auto buff cho <code>{esc(shown)}</code>.", f"⏹ Stopped auto buff for <code>{esc(shown)}</code>.")
            elif res == "forbidden":
                text = self._t(uid, "❌ Bạn không phải chủ của kênh này nên không thể dừng.", "❌ You are not the owner of this target.")
            else:
                text = self._t(uid, f"ℹ️ Không có <code>{esc(shown)}</code> đang treo auto.", f"ℹ️ <code>{esc(shown)}</code> is not an active auto target.")
            self.bot.send_message(m.chat.id, text, reply_to_message_id=m.message_id)

        for _svc_kind in ENGAGE_SERVICES:
            self._register_engage_handlers(_svc_kind)

        @self.bot.message_handler(commands=["tb", "TB"])
        def cmd_tb(m: Message) -> None:
            if not self.is_admin(m.from_user.id):
                return
            parts = (m.text or "").split(None, 1)
            content = parts[1].strip() if len(parts) == 2 else ""
            if not content:
                self.bot.reply_to(m, "📢 <b>Cú pháp:</b> <code>/TB nội dung thông báo</code>\nBot sẽ gửi tới <b>tất cả</b> người dùng.")
                return
            self.pool.submit(self._broadcast, m.chat.id, m.from_user.id, content)

        @self.bot.message_handler(commands=["setupbaotri"])
        def cmd_setupbaotri(m: Message) -> None:
            if not self.is_admin(m.from_user.id):
                return
            text, kb = self._maint_panel()
            self.bot.send_message(m.chat.id, text, reply_markup=kb)

        @self.bot.callback_query_handler(func=lambda c: bool(c.data and c.data.startswith("mt_toggle:")))
        def cb_mt_toggle(c: CallbackQuery) -> None:
            if not self.is_admin(c.from_user.id):
                self.bot.answer_callback_query(c.id, text="Chỉ Admin!", show_alert=True)
                return
            key = c.data.split(":", 1)[1]
            with self.lock:
                if key == "__on":
                    self.maint = set(FEATURES)
                    note = "🛠 Đã đặt bảo trì tất cả"
                elif key == "__off":
                    self.maint = set()
                    note = "✅ Đã mở tất cả tính năng"
                elif key in FEATURES:
                    if key in self.maint:
                        self.maint.discard(key)
                        note = f"✅ {FEATURES[key]['vi']}: hoạt động"
                    else:
                        self.maint.add(key)
                        note = f"🛠 {FEATURES[key]['vi']}: bảo trì"
                else:
                    note = ""
                self.save_maint_locked()
            self.audit.log_event(c.from_user.id, "maintenance", f"{key} -> {sorted(self.maint)}")
            self.bot.answer_callback_query(c.id, text=note[:200])
            text, kb = self._maint_panel()
            try:
                self.bot.edit_message_text(text, c.message.chat.id, c.message.message_id, reply_markup=kb)
            except ApiTelegramException:
                pass

        @self.bot.message_handler(commands=["vuotlink"])
        def cmd_vuotlink(m: Message) -> None:
            if self.maint_gate(m, "vuotlink"):
                return
            if not self.require_verified(m.chat.id, m.from_user, action="vuotlink", reply_to_message_id=m.message_id):
                return
            self.ensure_user(m.from_user)
            self.pool.submit(self._do_vuotlink, m.chat.id, m.chat.type, m.from_user, m.message_id)

        @self.bot.message_handler(commands=["getkey"])
        def cmd_getkey(m: Message) -> None:
            if self.maint_gate(m, "vuotlink"):
                return
            if not self.require_verified(m.chat.id, m.from_user, action="getkey", reply_to_message_id=m.message_id):
                return
            self.ensure_user(m.from_user)
            self._do_getkey(m.chat.id, m.chat.type, m.from_user, m.message_id)

        @self.bot.callback_query_handler(func=lambda c: c.data in ("open_vuotlink", "open_getkey"))
        def cb_open_vuotlink(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            uid = c.from_user.id
            if self.maint_blocks("vuotlink", uid):
                self.bot.send_message(c.message.chat.id, self._maint_text(uid, "vuotlink"))
                return
            if c.data == "open_vuotlink":
                self.pool.submit(self._do_vuotlink, c.message.chat.id, c.message.chat.type, c.from_user, None)
            else:
                self._do_getkey(c.message.chat.id, c.message.chat.type, c.from_user, None)

        @self.bot.message_handler(commands=["code", "nhapcode"])
        def cmd_code(m: Message) -> None:
            if self.maint_gate(m, "code"):
                return
            parts = (m.text or "").split(None, 1)
            arg = parts[1].strip() if len(parts) == 2 else ""
            if not self.require_verified(m.chat.id, m.from_user, action="code", target=arg, reply_to_message_id=m.message_id):
                return
            self.ensure_user(m.from_user)
            if not arg:
                self._ask_code(m.chat.id, m.from_user.id, m.message_id)
                return
            self._reply_redeem(m.chat.id, m.from_user.id, m.message_id, arg)

        @self.bot.callback_query_handler(func=lambda c: c.data == "open_code")
        def cb_open_code(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            if self.maint_blocks("code", c.from_user.id):
                self.bot.send_message(c.message.chat.id, self._maint_text(c.from_user.id, "code"))
                return
            self._ask_code(c.message.chat.id, c.from_user.id)

        @self.bot.message_handler(commands=["newcode"])
        def cmd_newcode(m: Message) -> None:
            if not self.is_admin(m.from_user.id):
                return
            toks = (m.text or "").split()[1:]
            kw = ("diem", "điểm", "point", "points", "pts", "pt")
            usage = (
                "🎁 <b>Tạo mã quà tặng</b>\n"
                "• VIP: <code>/newcode MAQUA 7</code> → tặng 7 ngày VIP\n"
                "• Điểm: <code>/newcode MAQUA diem 20</code> → tặng 20 điểm\n"
                "• Cho nhiều người dùng: thêm <code>x5</code> (mặc định 1 người), ví dụ <code>/newcode MAQUA 7 x5</code>"
            )
            if len(toks) < 2 or toks[0].lower() in kw:
                self.bot.reply_to(m, usage)
                return
            code = self._norm_code(toks[0])
            rest = toks[1:]
            pts_mode = any(t.lower() in kw for t in rest)
            uses, nums = 1, []
            for t in rest:
                tl = t.lower()
                if re.fullmatch(r"x\d{1,4}", tl):
                    uses = max(1, int(tl[1:]))
                elif tl.isdigit():
                    nums.append(int(tl))
            if not (3 <= len(code) <= 32) or not nums or nums[0] <= 0:
                self.bot.reply_to(m, usage)
                return
            value = nums[0]
            if (pts_mode and value > 1_000_000) or (not pts_mode and value > 3650):
                self.bot.reply_to(m, "❌ Giá trị quá lớn (VIP tối đa 3650 ngày, điểm tối đa 1.000.000).")
                return
            with self.lock:
                if code in self.codes:
                    exists = True
                else:
                    exists = False
                    self.codes[code] = {
                        "type": "points" if pts_mode else "vip",
                        "value": value,
                        "max_uses": uses,
                        "used_by": [],
                        "created_by": m.from_user.id,
                        "created_at": time.time(),
                    }
                    self.save_codes_locked()
            if exists:
                self.bot.reply_to(m, f"❌ Mã <code>{esc(code)}</code> đã tồn tại. Dùng <code>/delcode {esc(code)}</code> để xóa trước.")
                return
            self.audit.log_event(m.from_user.id, "newcode", f"code={code} type={'points' if pts_mode else 'vip'} value={value} uses={uses}")
            what = f"<b>+{value} điểm</b>" if pts_mode else f"<b>{value} ngày VIP</b>"
            self.bot.reply_to(m, f"✅ Đã tạo mã <code>{esc(code)}</code>\n🎁 Quà: {what}\n👥 Số người dùng tối đa: <b>{uses}</b>\nNgười dùng nhập bằng <code>/code {esc(code)}</code>")

        @self.bot.message_handler(commands=["delcode"])
        def cmd_delcode(m: Message) -> None:
            if not self.is_admin(m.from_user.id):
                return
            parts = (m.text or "").split()
            code = self._norm_code(parts[1]) if len(parts) >= 2 else ""
            with self.lock:
                ok = bool(code) and self.codes.pop(code, None) is not None
                if ok:
                    self.save_codes_locked()
            self.bot.reply_to(m, f"🗑 Đã xóa mã <code>{esc(code)}</code>." if ok else "ℹ️ Không tìm thấy mã. Cú pháp: <code>/delcode MAQUA</code>")

        @self.bot.message_handler(commands=["listcode"])
        def cmd_listcode(m: Message) -> None:
            if not self.is_admin(m.from_user.id):
                return
            with self.lock:
                items = list(self.codes.items())
            if not items:
                self.bot.reply_to(m, "ℹ️ Chưa có mã quà tặng nào. Tạo bằng <code>/newcode MAQUA 7</code>")
                return
            lines = ["🎁 <b>DANH SÁCH MÃ QUÀ TẶNG</b>", "━━━━━━━━━━━━━━━━━━━━"]
            for code, r in items[:40]:
                gift = f"{r['value']} điểm" if r["type"] == "points" else f"{r['value']} ngày VIP"
                lines.append(f"• <code>{esc(code)}</code> — {gift} — {len(r.get('used_by', []))}/{r.get('max_uses', 1)} đã dùng")
            if len(items) > 40:
                lines.append(f"… và {len(items) - 40} mã khác")
            self.bot.reply_to(m, "\n".join(lines))

        @self.bot.message_handler(commands=["allowchat", "denychat"])
        def cmd_allowchat(m: Message) -> None:
            if not self.is_admin(m.from_user.id):
                return
            if m.chat.type not in ("group", "supergroup"):
                self.bot.reply_to(m, "ℹ️ Hãy gõ lệnh này <b>trong nhóm</b> bạn muốn cấp phép.")
                return
            cmd = (m.text or "").split()[0].split("@")[0].lower()
            title = esc(m.chat.title or m.chat.id)
            with self.lock:
                if cmd == "/allowchat":
                    self.allowed_chat_ids.add(m.chat.id)
                else:
                    self.allowed_chat_ids.discard(m.chat.id)
                self.save_allowed_chats_locked()
            if cmd == "/allowchat":
                self.bot.reply_to(
                    m,
                    f"✅ Đã cấp phép nhóm <b>{title}</b>\n"
                    "• Member thường: dùng <code>/fl</code> ngay tại nhóm này\n"
                    "• VIP: được nhắn riêng với bot • Admin: dùng mọi nơi\n"
                    "• Bot sẽ chào mừng thành viên mới vào nhóm 🎉",
                )
            else:
                self.bot.reply_to(m, f"🗑 Đã gỡ quyền dùng <code>/fl</code> của nhóm <b>{title}</b>.")

        @self.bot.message_handler(commands=["nhom1", "nhom2"])
        def cmd_nhom(m: Message) -> None:
            if not self.is_admin(m.from_user.id):
                return
            if m.chat.type not in ("group", "supergroup"):
                self.bot.reply_to(m, "ℹ️ Hãy gõ lệnh này <b>trong nhóm</b> muốn đặt làm Nhóm 1 / Nhóm 2.")
                return
            cmd = (m.text or "").split()[0].split("@")[0].lower()
            key = "group1" if cmd == "/nhom1" else "group2"
            label = GROUP_1_NAME if key == "group1" else GROUP_2_NAME
            link = self._make_group_link(m.chat)
            with self.lock:
                self.group_ids[key] = m.chat.id
                self.group_ids[key + "_url"] = link
                self.save_group_ids_locked()
            self.audit.log_event(m.from_user.id, "set_group", f"{key}={m.chat.id}")
            note = (
                f"🔗 Link mời: <code>{esc(link)}</code>"
                if link
                else "⚠️ Bot chưa tạo được link mời (cần quyền <b>Mời người dùng</b>). Cấp quyền rồi gõ lại lệnh để nút Tham gia hiện."
            )
            self.bot.reply_to(
                m,
                f"✅ Đã đặt nhóm <b>{esc(m.chat.title or m.chat.id)}</b> làm <b>{label}</b> "
                f"(ID <code>{m.chat.id}</code>).\nNhóm cũ không còn được kiểm tra.\n{note}",
            )

        @self.bot.message_handler(content_types=["new_chat_members"])
        def on_new_members(m: Message) -> None:
            if not self.is_welcome_group(m.chat):
                return
            members = [u for u in (m.new_chat_members or []) if not getattr(u, "is_bot", False)]
            if not members:
                return
            now = time.time()
            with self.lock:
                if now - self._welcome_last.get(m.chat.id, 0.0) < 10:
                    return
                self._welcome_last[m.chat.id] = now
            names = ", ".join(self.user_tag(u) for u in members[:5])
            if len(members) > 5:
                names += f" +{len(members) - 5}"
            kb = InlineKeyboardMarkup(row_width=1)
            kb.add(InlineKeyboardButton("🤖 Mở bot", url=f"https://t.me/{self.get_bot_username()}?start=welcome"))
            try:
                self.bot.send_message(
                    m.chat.id,
                    "🎉 <b>CHÀO MỪNG THÀNH VIÊN MỚI!</b>\n"
                    "━━━━━━━━━━━━━━━━━━━━\n"
                    f"👋 Xin chào {names}\n"
                    f"✨ Chào mừng bạn đến với <b>{esc(m.chat.title or 'nhóm')}</b>!\n\n"
                    "🤖 <b>Bot buff follow TikTok</b>\n"
                    "├ 👤 <code>/fl username</code> — Buff thủ công\n"
                    "├ 💎 VIP: <code>/auto</code>, <code>/folocd</code> + nhắn riêng với bot\n"
                    "└ 🎁 <code>/checkin</code> • <code>/share</code> — Nhận điểm miễn phí\n"
                    "━━━━━━━━━━━━━━━━━━━━\n"
                    "👇 Bấm nút bên dưới để mở bot",
                    reply_markup=kb,
                )
            except Exception as exc:
                logger.warning("Gửi chào mừng lỗi: %s", exc)

        @self.bot.message_handler(content_types=["photo"])
        def on_photo(m: Message) -> None:
            uid = m.from_user.id
            photo_id = m.photo[-1].file_id

            # 1) Admin đang setup ảnh QR ngân hàng
            with self.lock:
                st = self.admin_setup_state.get(uid)
            if self.is_admin(uid) and st and st.get("step") == "wait_qr":
                with self.lock:
                    cur = PaymentSetup.from_dict(self.payment_setup.to_dict())
                    cur.qr_file_id = photo_id
                    cur.updated_by = uid
                    cur.updated_at = time.time()
                    self.payment_setup = cur
                    self.save_payment_setup_locked()
                    self.admin_setup_state.pop(uid, None)
                self.bot.reply_to(
                    m,
                    "✅ <b>Đã lưu ảnh QR ngân hàng thành công!</b>\n"
                    "Khi người dùng bấm mua VIP, bot sẽ gửi riêng ảnh QR này và tự nhắn mã chuyển khoản 6 ký tự.",
                )
                return

            # 2) Người dùng đang gửi ảnh báo lỗi (/report)
            with self.lock:
                rst = self.user_report_state.get(uid)
            if rst and rst.get("step") == "wait_report":
                with self.lock:
                    self.user_report_state.pop(uid, None)
                cap = (m.caption or "").strip() or "(Ảnh báo lỗi không kèm chữ)"
                self._dispatch_bug_report(m, cap, photo_file_id=photo_id)
                return

            # 3) Người dùng đang gửi ảnh bill mua VIP
            with self.lock:
                bst = self.user_bill_state.get(uid)
            if bst and bst.get("step") == "wait_bill":
                order_code = str(bst.get("order_code", ""))
                plan_key = str(bst.get("plan_key", "week"))
                with self.lock:
                    self.user_bill_state.pop(uid, None)
                self.pool.submit(self._submit_bill_to_admin, m, order_code, plan_key, photo_id)

        @self.bot.message_handler(func=lambda m: bool(m.text and not m.text.startswith("/")), content_types=["text"])
        def on_text(m: Message) -> None:
            uid = m.from_user.id
            txt = (m.text or "").strip()
            if self._try_redeem_key(m, txt):
                return
            if self._try_code_wait(m, txt):
                return

            # 1) Người dùng đang chờ nhập nội dung /report
            with self.lock:
                rst = self.user_report_state.get(uid)
            if rst and rst.get("step") == "wait_report":
                with self.lock:
                    self.user_report_state.pop(uid, None)
                self._dispatch_bug_report(m, txt)
                return

            # 2) Admin đang setup hệ thống
            if not self.is_admin(uid):
                return
            with self.lock:
                st = dict(self.admin_setup_state.get(uid) or {})
            step = st.get("step", "")
            if step == "wait_memo":
                with self.lock:
                    cur = PaymentSetup.from_dict(self.payment_setup.to_dict())
                    qr_fid = st.get("qr_file_id") or cur.qr_file_id
                    cur.qr_file_id = qr_fid
                    cur.memo = txt
                    cur.updated_by = uid
                    cur.updated_at = time.time()
                    self.payment_setup = cur
                    self.save_payment_setup_locked()
                    self.admin_setup_state.pop(uid, None)
                self.bot.reply_to(m, f"✅ Đã lưu ghi chú CK mặc định: <code>{esc(txt[:120])}</code>")
            elif step == "wait_bank_info":
                parts = [p.strip() for p in txt.split("|")]
                bank_name = parts[0] if len(parts) > 0 else ""
                acc_no = parts[1] if len(parts) > 1 else ""
                acc_holder = parts[2] if len(parts) > 2 else ""
                with self.lock:
                    cur = PaymentSetup.from_dict(self.payment_setup.to_dict())
                    cur.bank_name = bank_name
                    cur.account_no = acc_no
                    cur.account_holder = acc_holder
                    cur.updated_by = uid
                    cur.updated_at = time.time()
                    self.payment_setup = cur
                    self.save_payment_setup_locked()
                    self.admin_setup_state.pop(uid, None)
                self.bot.reply_to(m, f"✅ Đã lưu thông tin Bank: <code>{esc(bank_name)} | {esc(acc_no)} | {esc(acc_holder)}</code>")
            elif step in ("wait_group1", "wait_group2"):
                gkey = "group1" if step == "wait_group1" else "group2"
                cid = parse_chat_id(txt)
                if cid is None:
                    self.bot.reply_to(m, "❌ Chat ID không hợp lệ. Ví dụ: <code>-1001234567890</code>")
                    return
                with self.lock:
                    self.group_ids[gkey] = cid
                    self.save_group_ids_locked()
                    self.admin_setup_state.pop(uid, None)
                self.bot.reply_to(m, f"✅ Đã lưu <b>{gkey}</b> = <code>{esc(cid)}</code>")

        @self.bot.callback_query_handler(func=lambda c: c.data == "check_join")
        def cb_check_join(c: CallbackQuery) -> None:
            with self.lock:
                self.stats.verify_clicks += 1
                self.save_stats_locked()
            uid, chat_id, msg_id = c.from_user.id, c.message.chat.id, c.message.message_id
            if not self.is_admin(uid):
                missing = self.get_blocking_groups(uid)
                if missing:
                    names = ", ".join(n for n, _c, _u, _r in missing)
                    self.bot.answer_callback_query(
                        c.id,
                        text=f"Bạn chưa tham gia: {names}. Hãy bấm nút Tham gia rồi xác minh lại."[:200],
                        show_alert=True,
                    )
                    try:
                        self.bot.edit_message_reply_markup(chat_id, msg_id, reply_markup=self.join_markup(missing))
                    except ApiTelegramException:
                        pass
                    return
            with self.lock:
                self.verified_users[str(uid)] = {"verified_all": True, "updated_at": time.time()}
                self.save_verified_users_locked()
            self.bot.answer_callback_query(c.id, text="✅ Xác minh thành công!")
            try:
                self.bot.edit_message_text(
                    self.build_menu_text(c.from_user, frame_idx=1),
                    chat_id,
                    msg_id,
                    reply_markup=self.verified_menu_markup(),
                )
            except ApiTelegramException:
                pass
            pending = self._pop_pending_action(chat_id, uid)
            if pending:
                act, tgt = pending.get("action", ""), pending.get("target", "")
                if act == "buyvip":
                    self.send_buyvip_menu(chat_id)
                elif act in REPLAY_ACTIONS:
                    hint = f"/{act} {tgt}".strip()
                    self.bot.send_message(chat_id, f"✅ Đã xác minh. Gõ lại lệnh: <code>{esc(hint)}</code>")

        @self.bot.callback_query_handler(func=lambda c: bool(c.data and c.data.startswith("stop_auto:")))
        def cb_stop_auto(c: CallbackQuery) -> None:
            uid = c.from_user.id
            target = c.data.split(":", 1)[1]
            with self.lock:
                _k = self._find_job_key_locked(normalize_username(target))
                _j = self.auto_jobs.get(_k) if _k else None
                is_status_msg = bool(_j and _j.msg_id == c.message.message_id and _j.chat_id == c.message.chat.id)
            res = self.stop_auto_job(uid, target)
            if res == "forbidden":
                self.bot.answer_callback_query(
                    c.id,
                    text=self._t(uid, "Bạn không phải chủ kênh này.", "You are not the owner of this target."),
                    show_alert=True,
                )
                return
            if res == "ok":
                msg = self._t(uid, f"⏹ Đã dừng auto {job_label(_j.kind if _j else 'fl', target)}", f"⏹ Stopped auto {job_label(_j.kind if _j else 'fl', target)}")
            else:
                msg = self._t(uid, "Kênh này không còn treo auto.", "This target is no longer active.")
            self.bot.answer_callback_query(c.id, text=msg[:200])
            if is_status_msg and res == "ok":
                return  # tin đếm ngược đã được chuyển sang trạng thái "ĐÃ DỪNG"
            try:
                self.bot.edit_message_reply_markup(
                    c.message.chat.id,
                    c.message.message_id,
                    reply_markup=self.stop_markup(uid, own_only=True),
                )
            except ApiTelegramException:
                pass

        @self.bot.callback_query_handler(func=lambda c: bool(c.data and c.data.startswith("stop_all:")))
        def cb_stop_all(c: CallbackQuery) -> None:
            uid = c.from_user.id
            scope = c.data.split(":", 1)[1]
            # Chỉ Admin mới được dùng phạm vi "all" (toàn hệ thống).
            own_only = not (scope == "all" and self.is_admin(uid))
            n = self.stop_all_jobs(uid, own_only=own_only)
            self.bot.answer_callback_query(
                c.id,
                text=self._t(uid, f"⏹ Đã dừng {n} kênh.", f"⏹ Stopped {n} target(s)."),
            )
            try:
                self.bot.edit_message_reply_markup(
                    c.message.chat.id,
                    c.message.message_id,
                    reply_markup=self.stop_markup(uid, own_only=own_only),
                )
            except ApiTelegramException:
                pass

        @self.bot.callback_query_handler(func=lambda c: c.data == "open_stop")
        def cb_open_stop(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            self.send_stop_panel(c.message.chat.id, c.from_user.id)

        @self.bot.callback_query_handler(func=lambda c: c.data == "menu_fx")
        def cb_menu_fx(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id, text="✨ Hiệu ứng!")
            chat_id, msg_id = c.message.chat.id, c.message.message_id
            frames = MENU_IDLE_FRAMES_PRIVATE if chat_id > 0 else MENU_IDLE_FRAMES_GROUP
            self.pool.submit(self._idle_animation, chat_id, msg_id, c.from_user, frames, int(time.time()) % len(MENU_ICONS))

        @self.bot.callback_query_handler(func=lambda c: bool(c.data and c.data.startswith("svc_help:")))
        def cb_svc_help(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            kind = c.data.split(":", 1)[1]
            if kind not in ENGAGE_SERVICES:
                return
            uid = c.from_user.id
            svc = ENGAGE_SERVICES[kind]
            if self.maint_blocks(kind, uid):
                self.bot.send_message(c.message.chat.id, self._maint_text(uid, kind))
                return
            self.bot.send_message(
                c.message.chat.id,
                self._t(
                    uid,
                    f"{svc['icon']} <b>BUFF {svc['name_vi'].upper()}</b>\n"
                    f"• Thủ công: <code>/{svc['cmd']} link_video</code>\n"
                    f"• Auto 15 phút (VIP): <code>/{svc['auto_cmd']} link_video</code>\n"
                    f"• Dừng: <code>/stop</code>\nVí dụ: <code>/{svc['cmd']} https://vt.tiktok.com/xxxx/</code>",
                    f"{svc['icon']} <b>BUFF {svc['name_en'].upper()}</b>\n"
                    f"• Manual: <code>/{svc['cmd']} video_link</code>\n"
                    f"• Auto 15 min (VIP): <code>/{svc['auto_cmd']} video_link</code>\n"
                    f"• Stop: <code>/stop</code>\nExample: <code>/{svc['cmd']} https://vt.tiktok.com/xxxx/</code>",
                ),
            )

        @self.bot.callback_query_handler(func=lambda c: c.data == "open_auto_help")
        def cb_open_auto_help(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            uid = c.from_user.id
            self.bot.send_message(
                c.message.chat.id,
                self._t(
                    uid,
                    "🤖 <b>AUTO BUFF</b> (VIP & Admin)\n"
                    "Gõ <code>/auto username</code> — bot buff mỗi 15 phút, có đồng hồ đếm ngược tới đợt kế tiếp.\n"
                    "Dừng bằng <code>/stop username</code> hoặc bấm nút ⏹ trên tin nhắn đếm ngược.",
                    "🤖 <b>AUTO BUFF</b> (VIP & Admin)\n"
                    "Type <code>/auto username</code> — buffs every 15 min with a live countdown.\n"
                    "Stop with <code>/stop username</code> or the ⏹ button on the countdown message.",
                ),
            )

        @self.bot.callback_query_handler(func=lambda c: c.data == "open_folocd_help")
        def cb_open_folocd_help(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            uid = c.from_user.id
            self.bot.send_message(
                c.message.chat.id,
                self._t(
                    uid,
                    "🎯 <b>FOLO CỐ ĐỊNH</b> (VIP & Admin)\n"
                    "Gõ <code>/folocd username 500</code> — bot buff tới khi cộng đủ 500 follow rồi tự dừng.\n"
                    "Theo dõi tiến độ ngay trên tin nhắn đếm ngược.",
                    "🎯 <b>FIXED FOLLOW</b> (VIP & Admin)\n"
                    "Type <code>/folocd username 500</code> — buffs until 500 followers are added, then stops.\n"
                    "Track progress on the countdown message.",
                ),
            )

        @self.bot.callback_query_handler(func=lambda c: c.data == "open_buyvip")
        def cb_open_buyvip(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            self.send_buyvip_menu(c.message.chat.id)

        @self.bot.callback_query_handler(func=lambda c: c.data == "open_share")
        def cb_open_share(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            prof = self.ensure_user(c.from_user)
            link = f"https://t.me/{self.get_bot_username()}?start={prof.ref_code}"
            self.bot.send_message(c.message.chat.id, f"🔗 Link chia sẻ: <code>{esc(link)}</code> (+{SHARE_REWARD_POINTS} điểm)")

        @self.bot.callback_query_handler(func=lambda c: c.data == "do_checkin")
        def cb_do_checkin(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            self.bot.send_message(c.message.chat.id, "Gõ <code>/checkin</code> để nhận thưởng lúc 12:00 trưa.")

        @self.bot.callback_query_handler(func=lambda c: c.data == "open_profile")
        def cb_open_profile(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            prof = self.ensure_user(c.from_user)
            self.bot.send_message(c.message.chat.id, f"👤 Điểm: <b>{prof.points}</b> • Mã: <code>{esc(prof.ref_code)}</code>")

        @self.bot.callback_query_handler(func=lambda c: c.data == "open_activity")
        def cb_open_activity(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            self.bot.send_message(
                c.message.chat.id,
                self.build_activity_text(c.from_user),
                reply_markup=self.stop_markup(c.from_user.id, own_only=True),
            )

        @self.bot.callback_query_handler(func=lambda c: c.data == "open_lang")
        def cb_open_lang(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            cur = self.get_user_lang(c.from_user.id)
            cur_label = "🇬🇧 English" if cur == "en" else "🇻🇳 Tiếng Việt"
            self.bot.send_message(
                c.message.chat.id,
                f"🌐 <b>Chọn ngôn ngữ / Choose Language</b>\nHiện tại / Current: <b>{cur_label}</b>",
                reply_markup=self.language_markup(),
            )

        @self.bot.callback_query_handler(func=lambda c: bool(c.data and c.data.startswith("set_lang:")))
        def cb_set_lang(c: CallbackQuery) -> None:
            chosen = c.data.split(":", 1)[1]
            lang = self.set_user_lang(c.from_user.id, chosen)
            if lang == "en":
                self.bot.answer_callback_query(c.id, text="🇬🇧 Language set to English!")
                try:
                    self.bot.edit_message_text(
                        "🇬🇧 <b>Language updated to English!</b>\nType <code>/menu</code> or <code>/hoatdong</code> to continue.",
                        c.message.chat.id,
                        c.message.message_id,
                    )
                except ApiTelegramException:
                    pass
            else:
                self.bot.answer_callback_query(c.id, text="🇻🇳 Đã chọn Tiếng Việt!")
                try:
                    self.bot.edit_message_text(
                        "🇻🇳 <b>Đã chuyển ngôn ngữ về Tiếng Việt (bản gốc)!</b>\nGõ <code>/menu</code> hoặc <code>/hoatdong</code> để tiếp tục.",
                        c.message.chat.id,
                        c.message.message_id,
                    )
                except ApiTelegramException:
                    pass

        @self.bot.callback_query_handler(func=lambda c: c.data == "open_report")
        def cb_open_report(c: CallbackQuery) -> None:
            self.bot.answer_callback_query(c.id)
            with self.lock:
                self.user_report_state[c.from_user.id] = {"step": "wait_report"}
            self.bot.send_message(
                c.message.chat.id,
                "🐞 Hãy nhắn nội dung lỗi (hoặc gửi kèm ảnh) lên khung chat này, bot sẽ chuyển thẳng cho Admin!",
            )

        @self.bot.callback_query_handler(func=lambda c: bool(c.data and c.data.startswith("setup_")))
        def cb_setup_panel(c: CallbackQuery) -> None:
            if not self.is_admin(c.from_user.id):
                self.bot.answer_callback_query(c.id, text="Chỉ Admin mới dùng được.", show_alert=True)
                return
            action = c.data or ""
            uid = c.from_user.id
            if action == "setup_refresh":
                text, kb = self.build_setup_panel()
                self.bot.answer_callback_query(c.id, text="Đã làm mới")
                try:
                    self.bot.edit_message_text(text, c.message.chat.id, c.message.message_id, reply_markup=kb)
                except ApiTelegramException:
                    pass
                return
            if action == "setup_qr":
                with self.lock:
                    self.admin_setup_state[uid] = {"step": "wait_qr"}
                self.bot.answer_callback_query(c.id)
                self.bot.send_message(c.message.chat.id, "📸 Gửi <b>ảnh mã QR ngân hàng</b> lên đây (bot chỉ lưu ảnh, không kèm chữ lỗi).")
                return
            if action == "setup_memo":
                with self.lock:
                    cur_qr = self.payment_setup.qr_file_id
                    self.admin_setup_state[uid] = {"step": "wait_memo", "qr_file_id": cur_qr}
                self.bot.answer_callback_query(c.id)
                self.bot.send_message(c.message.chat.id, "📝 Nhập <b>ghi chú CK mặc định</b> (tùy chọn). Mỗi đơn vẫn tự sinh mã 6 ký tự riêng.")
                return
            if action == "setup_bank_info":
                with self.lock:
                    self.admin_setup_state[uid] = {"step": "wait_bank_info"}
                self.bot.answer_callback_query(c.id)
                self.bot.send_message(c.message.chat.id, "🏦 Nhập theo định dạng: <code>NGAN_HANG | SO_TAI_KHOAN | CHU_TK</code>")
                return
            if action == "setup_clear_qr":
                with self.lock:
                    self.payment_setup.qr_file_id = ""
                    self.payment_setup.updated_by = uid
                    self.payment_setup.updated_at = time.time()
                    self.save_payment_setup_locked()
                text, kb = self.build_setup_panel()
                self.bot.answer_callback_query(c.id, text="Đã xóa QR")
                try:
                    self.bot.edit_message_text(text, c.message.chat.id, c.message.message_id, reply_markup=kb)
                except ApiTelegramException:
                    pass
                return
            if action in ("setup_g1", "setup_g2"):
                step = "wait_group1" if action == "setup_g1" else "wait_group2"
                with self.lock:
                    self.admin_setup_state[uid] = {"step": step}
                self.bot.answer_callback_query(c.id)
                self.bot.send_message(c.message.chat.id, "👥 Nhập <b>Chat ID nhóm</b> (ví dụ: <code>-1001234567890</code>).")
                return
            if action == "setup_bills":
                with self.lock:
                    pending = [b for b in self.bills.values() if b.status == "pending"]
                self.bot.answer_callback_query(c.id)
                if not pending:
                    self.bot.send_message(c.message.chat.id, "✅ Không có bill nào đang chờ duyệt.")
                    return
                lines = [
                    f"• <code>{b.bill_id}</code> | Mã: <code>{esc(b.order_code)}</code> | ID <code>{b.user_id}</code> | {esc(b.plan_title)}"
                    for b in pending[:15]
                ]
                self.bot.send_message(c.message.chat.id, "🧾 <b>BILL CHỜ DUYỆT</b>\n" + "\n".join(lines))

        @self.bot.callback_query_handler(func=lambda c: bool(c.data and c.data.startswith("vip_plan:")))
        def cb_vip_plan(c: CallbackQuery) -> None:
            plan_key = c.data.split(":", 1)[1]
            plan = VIP_PLANS.get(plan_key, VIP_PLANS["week"])
            with self.lock:
                setup = PaymentSetup.from_dict(self.payment_setup.to_dict())
            if not setup.is_configured():
                self.bot.answer_callback_query(c.id, text="Chưa cấu hình QR!", show_alert=True)
                self.bot.send_message(c.message.chat.id, "⚠️ Admin chưa cấu hình QR (<code>/setup</code>).")
                return

            order = self._create_vip_order(c.from_user.id, plan_key)
            with self.lock:
                self.user_bill_state[c.from_user.id] = {
                    "step": "wait_bill",
                    "plan_key": plan_key,
                    "order_code": order.order_code,
                }
            self.bot.answer_callback_query(c.id, text=f"Mã CK: {order.order_code}")

            # 1) GỬI RIÊNG ẢNH QR (không kèm caption HTML -> KHÔNG BAO GIỜ lỗi Bad Request)
            try:
                self.bot.send_photo(c.message.chat.id, setup.qr_file_id)
            except ApiTelegramException as exc:
                logger.warning("Gửi QR lỗi: %s", exc)
                self.bot.send_message(c.message.chat.id, f"⚠️ Không gửi được ảnh QR ({esc(exc)}). Vui lòng báo Admin dùng <code>/setup</code>.")
                return

            # 2) TỰ NHẮN THÔNG TIN & MÃ CHUYỂN KHOẢN 6 KÝ TỰ RIÊNG
            bank_lines: List[str] = []
            if setup.bank_name:
                bank_lines.append(f"🏦 <b>Ngân hàng:</b> <code>{esc(setup.bank_name)}</code>")
            if setup.account_no:
                bank_lines.append(f"💳 <b>Số tài khoản:</b> <code>{esc(setup.account_no)}</code>")
            if setup.account_holder:
                bank_lines.append(f"👤 <b>Chủ tài khoản:</b> <code>{esc(setup.account_holder)}</code>")
            bank_block = ("\n".join(bank_lines) + "\n") if bank_lines else ""

            msg_text = (
                f"💎 <b>{esc(plan['title'])}</b> — <code>{esc(plan['price_text'])}</code>\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"{bank_block}"
                f"🔑 <b>Nội dung chuyển khoản (Mã 6 ký tự riêng):</b>\n"
                f"<code>{esc(order.order_code)}</code>\n"
                f"━━━━━━━━━━━━━━━━━━━━\n"
                f"📸 Sau khi chuyển khoản, gửi <b>ảnh bill ngân hàng</b> có đúng mã <code>{esc(order.order_code)}</code> ngay tại đây để bot kiểm tra và gửi Admin duyệt!"
            )
            self.bot.send_message(c.message.chat.id, msg_text)

        @self.bot.callback_query_handler(func=lambda c: bool(c.data and (c.data.startswith("bill_ok:") or c.data.startswith("bill_no:"))))
        def cb_bill_review(c: CallbackQuery) -> None:
            if not self.is_admin(c.from_user.id):
                self.bot.answer_callback_query(c.id, text="Chỉ Admin mới được duyệt.", show_alert=True)
                return
            approve = c.data.startswith("bill_ok:")
            bill_id = c.data.split(":", 1)[1]
            with self.lock:
                bill = self.bills.get(bill_id)
                if not bill or bill.status != "pending":
                    self.bot.answer_callback_query(c.id, text="Bill không hợp lệ hoặc đã xử lý.")
                    return
                bill.status = "approved" if approve else "rejected"
                bill.reviewed_by = c.from_user.id
                bill.reviewed_at = time.time()
                ord_obj = self.orders.get(bill.order_code)
                if ord_obj:
                    ord_obj.status = "approved" if approve else "rejected"
                    self.save_orders_locked()
                if approve:
                    self.stats.bills_approved += 1
                else:
                    self.stats.bills_rejected += 1
                self.save_bills_locked()
                self.save_stats_locked()

            if approve:
                exp = self.grant_vip_days(bill.user_id, bill.days, source=f"bill:{bill_id}")
                self.bot.answer_callback_query(c.id, text="✅ Đã duyệt VIP!")
                try:
                    self.bot.edit_message_caption(
                        f"✅ ĐÃ DUYỆT — {bill_id} (Mã: {bill.order_code})",
                        c.message.chat.id,
                        c.message.message_id,
                        parse_mode=None,
                    )
                except ApiTelegramException:
                    pass
                try:
                    self.bot.send_message(
                        bill.user_id,
                        f"🎉 Bill <code>{bill_id}</code> (mã <code>{esc(bill.order_code)}</code>) đã được duyệt!\n"
                        f"VIP <b>{esc(bill.plan_title)}</b> có hiệu lực đến <code>{format_ts_vn(exp)}</code>.",
                    )
                except Exception:
                    pass
            else:
                self.bot.answer_callback_query(c.id, text="❌ Đã từ chối.")
                try:
                    self.bot.edit_message_caption(
                        f"❌ ĐÃ TỪ CHỐI — {bill_id} (Mã: {bill.order_code})",
                        c.message.chat.id,
                        c.message.message_id,
                        parse_mode=None,
                    )
                except ApiTelegramException:
                    pass
                try:
                    self.bot.send_message(
                        bill.user_id,
                        f"❌ Bill <code>{bill_id}</code> (mã <code>{esc(bill.order_code)}</code>) đã bị Admin từ chối.",
                    )
                except Exception:
                    pass

    def run(self) -> None:
        logger.info("Khởi động TikBotPro v4.6 lúc %s", utc_now_str())
        while True:
            try:
                self.bot.infinity_polling(skip_pending=True, timeout=30, long_polling_timeout=30)
            except KeyboardInterrupt:
                break
            except Exception as exc:
                logger.error("Polling lỗi: %s", exc)
                time.sleep(5)


if __name__ == "__main__":
    TikBotPro().run()
