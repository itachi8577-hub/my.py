import asyncio
import random
import time
import json
import os
import re
import sys
from datetime import datetime
from pyrogram import Client, filters, enums
from pyrogram.types import Message
from pyrogram.errors import FloodWait

# ============================================================
# 🚀 CONFIGURATION
# ============================================================
API_ID = 24923714
API_HASH = "040929ee690bdb53b36484e017310358"
BOT_TOKEN = "8740442137:AAF2WAdztdbg37LRMiwWjX3DkPCJ3icIz74"
OWNER_ID = 7862394625
BOT_VERSION = "🔥 ULTIMATE PRO MAX v4.0 🔥"

FILES = {
    "raid_lines": "raid_lines.json",
    "shayari": "shayari.json",
    "stickers": "stickers.json",
    "groups": "groups.json",
    "muted_users": "muted_users.json",
    "sudo_users": "sudo_users.json",
    "settings": "settings.json",
    "blacklist": "blacklist.json",
    "filters": "filters.json",
    "greetings": "greetings.json",
}

def ld():
    d = {}
    for k, p in FILES.items():
        if os.path.exists(p):
            try:
                with open(p, "r", encoding="utf-8") as f:
                    d[k] = json.load(f)
            except:
                d[k] = {} if k in ["settings","muted_users","blacklist","filters","greetings"] else []
        else:
            d[k] = {} if k in ["settings","muted_users","blacklist","filters","greetings"] else []
    return d

def sv(d):
    for k, p in FILES.items():
        if k in d:
            try:
                with open(p, "w", encoding="utf-8") as f:
                    json.dump(d[k], f, indent=2, ensure_ascii=False)
            except:
                pass

db = ld()
raid_lines = db.get("raid_lines", [])
shayari = db.get("shayari", {})
stickers = db.get("stickers", [])
groups = db.get("groups", [])
muted = db.get("muted_users", {})
sudo_users = db.get("sudo_users", [])
settings = db.get("settings", {"status":"offline","speed":1.0,"auto_raid":True,"reactions":True})
blacklist = db.get("blacklist", [])

bot_status = settings.get("status","offline")
raid_speed = settings.get("speed",1.0)
reactions_on = settings.get("reactions",True)
active_raids = {}

# ============================================================
# DEFAULT LINES
# ============================================================
if not raid_lines:
    raid_lines = [
        "╔══════════════════════════╗\n   🔥 {u} TERI MAA KI CHUT 🔥\n╚══════════════════════════╝\n\nTERI MAKI CHUT MADARCHODO BOL DE YUTA TERA BAAP HAI\nVARNA TERI KI CHUT KOI RAMDI KI AULAD NHI BACHA PAYEGA\nAAJ SAMJH LE MADRCHOD\n\n💀 {u} RANDI ITACHI PAPA BOL 💀",
        "╔══════════════════════════╗\n   ⚔️ {u} TERA BAAP KAUN ⚔️\n╚══════════════════════════╝\n\nMADARCHODO BAAP SE LADEGA APNE TERI MA KI CHUT KHA JAUNGA\nRAMDI TERI MAA KI CHHUT KA KHAA JAUNGAA MADARCHODO\nTERE BAAP KO GADHE KE LAND SEE CHODUNGA\n\n🔥 BOL {u} APNA BAAP KAUN 🔥",
        "╔══════════════════════════╗\n   👑 {u} RANDI ITACHI PAPA BOL 👑\n╚══════════════════════════╝\n\nRANDI ITACHI PAPA BOL KE THODI AUKAT BANA LE\nPHIR BOT SE CHUDWANA AAKE TERI MAKI CHUT\nTERI MUMMY KI CHUT BSDK TERI MUMMY KO ULTA\nLTKAKR TAANGDUGA AUR USKI CHUT MARUNGA\n\n🔥 {u} AAPNA BAAP BOL VARNA 🔥",
        "╔══════════════════════════╗\n   💀 {u} TERA KHANDAN RANDI 💀\n╚══════════════════════════╝\n\nBAHENKLODO TUMHARI MAA MERI SETTING\nTERI MUMMY RANDI H RANDI BSDK\nTERI MUMMY KI PUSSY M SCOOTER DALDUGA\nRANDI MAA K BACHE TERA KHANDAN HI RANDIYO KA H\n\n🔴 {u} TERI MAA KI CHUT 🔴",
        "╔══════════════════════════╗\n   🔥 {u} APNA BAAP BOL 🔥\n╚══════════════════════════╝\n\nTERI MUMMI KO DEEPTHROAT DEDUGA MADARCHOD K BACHE\nTERA PAPA BHI RANDI KI AULAD H BSDK\nTERI MUMMI KO YOGA SIKHADUGA AUR USKO DIFFERENT\nSTYLES ME CHODUGA TERA PAPA HU MAI TERI MUMMY KA BF\n\n👑 YE HAI TERA BAAP {u} 👑",
        "╔══════════════════════════╗\n   🥵 {u} TERI BEHEN BHI HAMARI 🥵\n╚══════════════════════════╝\n\nTERI BEHEN KI CHUT ME SSD BOOT KAR DUNGA\nTERI BEHEN KA LUND OLX PE BECH DUNGA\nTERI BEHEN KI GAAND ME QR CODE CHIPKA DUNGA\nTERI BEHEN KA BHOSDA NFT ME MINT KAR DUNGA\n\n💀 {u} TERI BEHEN MERI PROPERTY 💀",
        "╔══════════════════════════╗\n   ⚡ {u} TERA PARIVAR MERI JAGIR ⚡\n╚══════════════════════════╝\n\nTERE BAAP KO TORRENT BANAKER SEED KAR DUNGA\nTERE BAAP KE BHOSDE ME FIREWALL LAGA DUNGA\nTERE BAAP KI CHUT ME SSD BOOT KAR DUNGA\nTERE BAAP KA LUND OLX PE BECH DUNGA\n\n🔥 {u} TERA PURA KHANDAN CHUDEGA 🔥",
        "╔══════════════════════════╗\n   💀 {u} TERI MAA KI CHUT ME MERA LUND 💀\n╚══════════════════════════╝\n\n{u} TERI GAAND PHAT GAYI KYA BHAG KYA RHA HAI\nTERI MAA NE MUJHE BOLYA {u} KO GHAS MAT KHILA\n{u} TERI MAA KI CHUT KA KERA HAI TU\nTERI BEHEN KO DEKH KE MERA LUND KHARA HO GYA {u}\n\n🔥 RANDI ITACHI PAPA BOL {u} 🔥",
        "╔══════════════════════════╗\n   🔥 {u} TERI MAA RANDI 🔥\n╚══════════════════════════╝\n\n{u} TU APNI MAA KA DUDH PEENA BAND KAR DE\nTERI BEHEN KI CHUT ME 5 BIHARI EK SAATH {u}\n{u} TERI SHAKAL DEKH KE MERA LUND MURJHA GYA\nTERI MAA KI CHUT ME PARKING LOT {u}\n\n💀 {u} TERA BAAP KAUN 💀",
        "╔══════════════════════════╗\n   ⚔️ {u} TERI BEHEN MERI RANDI ⚔️\n╚══════════════════════════╝\n\n{u} TERI BEHEN TO MERI FAVORITE RANDI HAI\nTERI MAA KI CHUT ME CLOUD STORAGE {u}\nTERI BEHEN KI CHUT ME BLUETOOTH CONNECT {u}\nTERI MAA KI CHUT KA SUBSCRIBER HU MAI\n\n🔥 BOL {u} APNA MALIK KAUN 🔥",
        "╔══════════════════════════╗\n   💀 {u} TERI MAA MERI BANDI 💀\n╚══════════════════════════╝\n\n{u} TERI MAA KO CHOD KE THAK GYA HU\nTERI MAA KI CHUT ME SOLAR PANEL {u}\nTERI BEHEN KA ONLYFANS TOP DONATION MAI HU\nTERI MAA KI CHUT KA ATM {u}\n\n⚡ {u} ITACHI PAPA BOL ⚡",
        "╔══════════════════════════╗\n   🔥 {u} TERI BEHEN KI CHUT 🔥\n╚══════════════════════════╝\n\n{u} TERI BEHEN KO CHODTA HU TO AWAZ AATI HAI\nTERI MAA KI CHUT ME TESLA CHARGER {u}\nTERI BEHEN KI CHUT KA PIN CODE KYA HAI {u}\nTERI MAA KI CHUT ME AIRBNB {u}\n\n👑 {u} APNA BAAP BOL 👑",
    ]
    sv(db)

# ============================================================
# BOT INIT
# ============================================================
app = Client("ultra_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN, workers=20)

# ============================================================
# HELPERS
# ============================================================
def mu(user):
    n = user.first_name or "Unknown"
    return f"<a href='tg://user?id={user.id}'>{n}</a>"

async def gu(target, msg=None):
    try:
        if isinstance(target, int):
            return await app.get_users(target)
        if target.startswith("@"):
            return await app.get_users(target)
        if target.isdigit():
            return await app.get_users(int(target))
        if msg and msg.reply_to_message and msg.reply_to_message.from_user:
            return msg.reply_to_message.from_user
    except:
        return None
    return None

async def auth(uid):
    return uid == OWNER_ID or uid in sudo_users

async def auto_raid(chat_id, user):
    if not settings.get("auto_raid", True):
        return
    m = mu(user)
    lines = [
        f"╔══════════════════════╗\n   🔥 {m} TERI MAA KI CHUT 🔥\n╚══════════════════════╝\n\nTERI MAKI CHUT MADARCHODO BOT USE KARNE KA AUKAT NAHI HAI TERI\nRANDI ITACHI PAPA BOL KE THODI AUKAT BANA LE\n\n💀 APNA BAAP BOL {m} 💀",
        f"╔══════════════════════╗\n   ⚔️ {m} TERA BAAP KAUN ⚔️\n╚══════════════════════╝\n\nMADARCHODO BAAP SE LADEGA APNE TERI MA KI CHUT KHA JAUNGA\nRAMDI TERI MAA KI CHHUT KA KHAA JAUNGAA MADARCHODO\n\n🔥 BOL {m} APNA BAAP KAUN 🔥",
        f"╔══════════════════════╗\n   👑 {m} RANDI ITACHI PAPA BOL 👑\n╚══════════════════════╝\n\nRANDI ITACHI PAPA BOL KE THODI AUKAT BANA LE\nTERI MAKI CHUT MADARCHODO HIZDA HAI\nTERI MUMMY KO ULTA LTKAKR TAANGDUGA AUR USKI CHUT MARUNGA\n\n🔥 {m} AAPNA BAAP BOL VARNA 🔥",
        f"╔══════════════════════╗\n   💀 {m} TERA KHANDAN RANDI 💀\n╚══════════════════════╝\n\nBAHENKLODO TUMHARI MAA MERI SETTING TERI MUMMY RANDI H\nTERI MUMMY KI PUSSY M SCOOTER DALDUGA\nTERA KHANDAN HI RANDIYO KA H\n\n🔴 {m} TERI MAA KI CHUT 🔴",
        f"╔══════════════════════╗\n   🔥 {m} APNA BAAP BOL 🔥\n╚══════════════════════╝\n\nTERI MUMMI KO DEEPTHROAT DEDUGA MADARCHOD K BACHE\nTERA PAPA BHI RANDI KI AULAD H BSDK\nTERI MUMMI KO DIFFERENT STYLES ME CHODUGA\nTERA PAPA HU MAI TERI MUMMY KA BF\n\n👑 YE HAI TERA BAAP {m} 👑",
        f"╔══════════════════════╗\n   🥵 {m} TERI BEHEN BHI HAMARI 🥵\n╚══════════════════════╝\n\nTERI BEHEN KI CHUT ME SSD BOOT KAR DUNGA\nTERI BEHEN KA LUND OLX PE BECHUNGA\nTERI BEHEN KI GAAND ME QR CODE CHIPKA DUNGA\n{m} TERI PURI FAMILY MERI PROPERTY HAI\n\n💀 {m} TERA BAAP BOL 💀",
    ]
    for line in lines[:6]:
        try:
            await app.send_message(chat_id, line, parse_mode=enums.ParseMode.HTML)
            await asyncio.sleep(raid_speed)
        except:
            pass

async def react(msg, emoji=None):
    if not reactions_on:
        return
    try:
        if emoji:
            await msg.react(emoji)
        else:
            r = ["👍","🔥","💀","😈","👑","⚡","🖕","🥵","💯","😎"]
            await msg.react(random.choice(r))
    except:
        pass

async def ssend(chat_id, text, reply_id=None):
    try:
        return await app.send_message(chat_id, text, reply_to_message_id=reply_id, parse_mode=enums.ParseMode.HTML, disable_web_page_preview=True)
    except FloodWait as e:
        await asyncio.sleep(e.value + 1)
        return await ssend(chat_id, text, reply_id)
    except:
        return None

# ============================================================
# MAIN HANDLER
# ============================================================
@app.on_message(filters.text & filters.group)
async def handler(client: Client, msg: Message):
    global bot_status, raid_speed, raid_lines, sudo_users, active_raids, reactions_on
    
    text = msg.text.strip()
    sender = msg.from_user
    uid = sender.id
    cid = msg.chat.id
    
    # Reaction on any dot message
    if text.startswith(".") and reactions_on:
        tl = text.lower()
        if any(w in tl for w in ["maa","chut","randi","bhosda","lund","gand","behen"]):
            await react(msg, "🔥")
        elif any(w in tl for w in ["baap","papa","itachi"]):
            await react(msg, "👑")
        elif any(w in tl for w in ["kill","mar","death","jaan"]):
            await react(msg, "💀")
        elif any(w in tl for w in ["love","pyaar","baby"]):
            await react(msg, "❤️")
        elif any(w in tl for w in ["hack","raid","attack","war"]):
            await react(msg, "⚔️")
        elif any(w in tl for w in ["hello","hi","hey"]):
            await react(msg, "👋")
        else:
            await react(msg)
    
    if not text.startswith("."):
        return
    
    parts = text.split()
    cmd = parts[0].lower()
    args = parts[1:] if len(parts) > 1 else []
    cmd_args = " ".join(args)
    
    # PUBLIC COMMANDS - NO AUTH NEEDED
    
    if cmd == ".alive":
        if not await auth(uid):
            await auto_raid(cid, sender)
            return
        bot_status = "online"
        settings["status"] = "online"
        sv(db)
        me = client.me
        await msg.reply_text(
            "╔══════════════════════════════════╗\n"
            f"   {BOT_VERSION}\n"
            "╚══════════════════════════════════╝\n\n"
            f"🤖 Bot: @{me.username}\n"
            f"👑 Owner: <code>{OWNER_ID}</code>\n"
            f"🔑 Sudo: <code>{len(sudo_users)}</code>\n"
            f"📦 Groups: <code>{len(groups)}</code>\n"
            f"📜 Raid Lines: <code>{len(raid_lines)}</code>\n"
            f"🔇 Muted: <code>{len(muted)}</code>\n\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"⚡ Pyrogram Framework\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"✅ <b>BOT ONLINE! SAB COMMANDS READY!</b>",
            parse_mode=enums.ParseMode.HTML
        )
        return
    
    if cmd in [".start", "/start", ".menu", ".help"]:
        btn = None
        try:
            btn = InlineKeyboardMarkup([[
                InlineKeyboardButton("👑 OWNER", url=f"tg://user?id={OWNER_ID}"),
                InlineKeyboardButton("➕ ADD GROUP", url=f"https://t.me/{client.me.username}?startgroup=true")
            ],[
                InlineKeyboardButton("📋 COMMANDS", callback_data="cmds"),
                InlineKeyboardButton("📢 BROADCAST", callback_data="bcast_info")
            ]])
        except:
            pass
        
        await msg.reply_text(
            f"╔══════════════════════════════╗\n"
            f"   {BOT_VERSION}\n"
            f"╚══════════════════════════════╝\n\n"
            f"👋 Hello {mu(sender)}!\n\n"
            f"⚡ <b>ULTIMATE TELEGRAM BOT</b>\n"
            f"🔥 Khatarnak features ke saath!\n\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"<b>⚔️ RAID:</b>\n"
            f"<code>.r @user</code> - Raid (reply se bhi)\n"
            f"<code>.s</code> - Stop raid\n"
            f"<code>.mr @u1 @u2</code> - Multi raid\n"
            f"<code>.addline [line]</code> - Line add\n"
            f"<code>.lines</code> - Dekho lines\n"
            f"<code>.delline [no]</code> - Delete line\n\n"
            f"<b>🔇 MUTE:</b>\n"
            f"<code>.mute @user</code> - Mute\n"
            f"<code>.unmute @user</code> - Unmute\n"
            f"<code>.muted</code> - Muted list\n\n"
            f"<b>🔐 SUDO:</b>\n"
            f"<code>.sudo @user</code> - Add/Remove\n"
            f"<code>.sudolist</code> - List\n\n"
            f"<b>📢 BROADCAST:</b>\n"
            f"<code>.bcast [msg]</code> - Sab groups mein\n"
            f"<code>.tagbcast @user [msg]</code> - Tag + send\n"
            f"<code>.chatbox [msg]</code> - Groups mein send\n\n"
            f"<b>🎮 EXTRA:</b>\n"
            f"<code>.alive</code> - Online\n"
            f"<code>.off</code> - Offline\n"
            f"<code>.ping</code> - Ping\n"
            f"<code>.speed</code> - Raid speed\n"
            f"<code>.setspeed 0.5</code> - Set speed\n"
            f"<code>.id</code> - Apni ID\n"
            f"<code>.info @user</code> - Info\n"
            f"<code>.hack @user</code> - Fake hack\n"
            f"<code>.spam 5 msg</code> - Spam\n"
            f"<code>.quote</code> - Quote\n"
            f"<code>.joke</code> - Joke\n"
            f"<code>.calc 2+2</code> - Calc\n"
            f"<code>.shayari add type line</code> - Shayari add\n"
            f"<code>.shayari type @user</code> - Shayari send\n"
            f"<code>.addsticker</code> - Sticker add (reply)\n"
            f"<code>.sticker @user</code> - Sticker send\n"
            f"<code>.gc</code> - Groups list\n"
            f"<code>.reactions on/off</code> - Reactions\n"
            f"<code>.raidmode on/off</code> - Auto raid\n"
            f"<code>.reset</code> - Bot reset\n"
            f"<code>.restart</code> - Restart\n\n"
            f"🛡️ Owner: <code>{OWNER_ID}</code>",
            parse_mode=enums.ParseMode.HTML,
            reply_markup=btn
        )
        return
    
    # AUTH CHECK
    if not await auth(uid):
        await auto_raid(cid, sender)
        return
    
    # OFFLINE CHECK
    if bot_status == "offline":
        await msg.reply_text(
            "╔══════════════════════╗\n"
            "   ❌ BOT OFFLINE ❌\n"
            "╚══════════════════════╝\n\n"
            "➤ Pehle <code>.alive</code> karein!\n"
            "➤ Phir sab commands chalengi!",
            parse_mode=enums.ParseMode.HTML
        )
        return
    
    # ===================== COMMANDS =====================
    
    if cmd == ".off":
        bot_status = "offline"
        settings["status"] = "offline"
        for k in list(active_raids.keys()):
            active_raids[k] = False
        active_raids.clear()
        sv(db)
        await msg.reply_text("╔══════════════════════╗\n   ❌ BOT OFFLINE ❌\n╚══════════════════════╝\n\n🔴 Bot ab offline hai!\n🟢 <code>.alive</code> se wapas online karein!", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".ping":
        s = time.time()
        m = await msg.reply_text("📡 Pinging...")
        e = time.time()
        p = round((e-s)*1000, 2)
        await m.edit_text(f"⚡ Pong! <code>{p}ms</code>", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".speed":
        await msg.reply_text(f"🚀 Raid Speed: <code>{raid_speed}s</code>\n⚡ <code>.setspeed [sec]</code> se change karein", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".setspeed":
        if not args or not args[0].replace('.','',1).isdigit():
            await msg.reply_text("❌ Usage: <code>.setspeed 0.5</code>", parse_mode=enums.ParseMode.HTML)
            return
        raid_speed = float(args[0])
        if raid_speed < 0.1: raid_speed = 0.1
        settings["speed"] = raid_speed
        sv(db)
        await msg.reply_text(f"✅ Speed set to <code>{raid_speed}s</code>!", parse_mode=enums.ParseMode.HTML)
    
    # ===================== RAID =====================
    
    elif cmd == ".r":
        tu = None
        if msg.reply_to_message and msg.reply_to_message.from_user:
            tu = msg.reply_to_message.from_user
        elif args:
            tu = await gu(args[0], msg)
        if not tu:
            await msg.reply_text("❌ Usage: <code>.r @user</code> ya reply karke <code>.r</code>", parse_mode=enums.ParseMode.HTML)
            return
        if tu.id == OWNER_ID or tu.id in sudo_users:
            await msg.reply_text("❌ Owner/sudo ko raid nahi kar sakte!", parse_mode=enums.ParseMode.HTML)
            return
        mention = mu(tu)
        if cid in active_raids and active_raids[cid]:
            await msg.reply_text("❌ Raid already active! Pehle <code>.s</code> karein.", parse_mode=enums.ParseMode.HTML)
            return
        if not raid_lines:
            await msg.reply_text("❌ Koi raid line nahi!", parse_mode=enums.ParseMode.HTML)
            return
        active_raids[cid] = True
        await msg.reply_text(f"╔══════════════════════╗\n   ⚔️ RAID STARTED ⚔️\n╚══════════════════════╝\n\n🎯 Target: {mention}\n⚡ Speed: {raid_speed}s\n\n🔥 <b>RAID CHAL RAHA HAI...</b>", parse_mode=enums.ParseMode.HTML)
        try:
            while active_raids.get(cid, False):
                line = random.choice(raid_lines)
                final = line.replace("{u}", mention)
                try:
                    await app.send_message(cid, final, parse_mode=enums.ParseMode.HTML)
                except FloodWait as e:
                    await asyncio.sleep(e.value + 1)
                except:
                    break
                await asyncio.sleep(raid_speed)
        except:
            pass
        finally:
            active_raids[cid] = False
    
    elif cmd == ".s":
        if cid not in active_raids or not active_raids[cid]:
            await msg.reply_text("❌ Koi raid active nahi!", parse_mode=enums.ParseMode.HTML)
            return
        active_raids[cid] = False
        await msg.reply_text("🛑 <b>RAID STOPPED!</b> ✅", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".mr":
        if len(args) < 2:
            await msg.reply_text("❌ Usage: <code>.mr @u1 @u2 @u3</code>", parse_mode=enums.ParseMode.HTML)
            return
        targets = []
        for a in args:
            u = await gu(a, msg)
            if u and u.id != OWNER_ID and u.id not in sudo_users:
                targets.append(u)
        if not targets:
            await msg.reply_text("❌ Koi valid target nahi!", parse_mode=enums.ParseMode.HTML)
            return
        if cid in active_raids and active_raids[cid]:
            await msg.reply_text("❌ Pehle <code>.s</code> karein!", parse_mode=enums.ParseMode.HTML)
            return
        mentions = [mu(t) for t in targets]
        active_raids[cid] = True
        await msg.reply_text(f"╔══════════════════════╗\n   ⚔️ MULTI RAID ⚔️\n╚══════════════════════╝\n\n🎯 Targets: {', '.join(mentions)}\n⚡ Speed: {raid_speed}s\n\n🔥 <b>SABKI MAA CHODNE LAGTE HAIN!</b>", parse_mode=enums.ParseMode.HTML)
        try:
            while active_raids.get(cid, False):
                line = random.choice(raid_lines)
                tm = random.choice(mentions)
                final = line.replace("{u}", tm)
                try:
                    await app.send_message(cid, final, parse_mode=enums.ParseMode.HTML)
                except FloodWait as e:
                    await asyncio.sleep(e.value + 1)
                except:
                    break
                await asyncio.sleep(raid_speed)
        except:
            pass
        finally:
            active_raids[cid] = False
    
    elif cmd == ".addline":
        if not cmd_args:
            await msg.reply_text("❌ Usage: <code>.addline Teri maa ki chut {u}</code>\n⚠️ <code>{u}</code> use karo!", parse_mode=enums.ParseMode.HTML)
            return
        raid_lines.append(cmd_args)
        sv(db)
        await msg.reply_text(f"✅ Line added! Total: <code>{len(raid_lines)}</code>", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".lines":
        if not raid_lines:
            await msg.reply_text("📜 <b>Total:</b> 0\n\n❌ Koi line nahi!", parse_mode=enums.ParseMode.HTML)
            return
        t = f"📜 <b>Total Lines:</b> {len(raid_lines)}\n\n"
        for i, l in enumerate(raid_lines, 1):
            d = l[:50].replace("\n"," | ") + ("..." if len(l)>50 else "")
            t += f"{i}. {d}\n"
        await msg.reply_text(t[:4000], parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".delline":
        if not args or not args[0].isdigit():
            await msg.reply_text("❌ Usage: <code>.delline 5</code>", parse_mode=enums.ParseMode.HTML)
            return
        idx = int(args[0]) - 1
        if idx < 0 or idx >= len(raid_lines):
            await msg.reply_text("❌ Yeh line exist nahi karti!", parse_mode=enums.ParseMode.HTML)
            return
        raid_lines.pop(idx)
        sv(db)
        await msg.reply_text(f"✅ Line {args[0]} delete! Total: <code>{len(raid_lines)}</code>", parse_mode=enums.ParseMode.HTML)
    
    # ===================== MUTE =====================
    
    elif cmd == ".mute":
        tu = None
        if msg.reply_to_message and msg.reply_to_message.from_user:
            tu = msg.reply_to_message.from_user
        elif args:
            tu = await gu(args[0], msg)
        if not tu:
            await msg.reply_text("❌ Usage: <code>.mute @user</code> ya reply karke", parse_mode=enums.ParseMode.HTML)
            return
        if tu.id == OWNER_ID or tu.id in sudo_users:
            await msg.reply_text("❌ Owner/sudo ko mute nahi kar sakte!", parse_mode=enums.ParseMode.HTML)
            return
        cs = str(cid)
        if cs not in muted: muted[cs] = []
        if tu.id not in muted[cs]:
            muted[cs].append(tu.id)
            sv(db)
            await msg.reply_text(f"╔══════════════════════╗\n   🔇 MUTED 🔇\n╚══════════════════════╝\n\n👤 {mu(tu)}\n🆔 <code>{tu.id}</code>\n❌ Ab msg nahi kar payega!", parse_mode=enums.ParseMode.HTML)
        else:
            await msg.reply_text("❌ Already muted!", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".unmute":
        tu = None
        if msg.reply_to_message and msg.reply_to_message.from_user:
            tu = msg.reply_to_message.from_user
        elif args:
            tu = await gu(args[0], msg)
        if not tu:
            await msg.reply_text("❌ Usage: <code>.unmute @user</code> ya reply karke", parse_mode=enums.ParseMode.HTML)
            return
        cs = str(cid)
        if cs in muted and tu.id in muted[cs]:
            muted[cs].remove(tu.id)
            if not muted[cs]: del muted[cs]
            sv(db)
            await msg.reply_text(f"✅ {mu(tu)} unmuted!", parse_mode=enums.ParseMode.HTML)
        else:
            await msg.reply_text("❌ Yeh user muted nahi hai!", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".muted":
        cs = str(cid)
        if cs not in muted or not muted[cs]:
            await msg.reply_text("✅ Koi muted nahi hai!", parse_mode=enums.ParseMode.HTML)
            return
        t = f"🔇 <b>Muted ({len(muted[cs])}):</b>\n\n"
        for uid2 in muted[cs]:
            try:
                u2 = await app.get_users(uid2)
                t += f"• {mu(u2)} (<code>{uid2}</code>)\n"
            except:
                t += f"• Unknown (<code>{uid2}</code>)\n"
        await msg.reply_text(t, parse_mode=enums.ParseMode.HTML)
    
    # ===================== SUDO =====================
    
    elif cmd == ".sudo":
        if uid != OWNER_ID:
            await msg.reply_text("❌ Sirf owner!", parse_mode=enums.ParseMode.HTML)
            return
        tu = None
        if msg.reply_to_message and msg.reply_to_message.from_user:
            tu = msg.reply_to_message.from_user
        elif args:
            tu = await gu(args[0], msg)
        if not tu:
            await msg.reply_text("❌ Usage: <code>.sudo @user</code> ya reply karke", parse_mode=enums.ParseMode.HTML)
            return
        if tu.id == OWNER_ID:
            await msg.reply_text("❌ Owner khud sudo nahi ho sakta!", parse_mode=enums.ParseMode.HTML)
            return
        mention = mu(tu)
        if tu.id in sudo_users:
            sudo_users.remove(tu.id)
            sv(db)
            await msg.reply_text(f"✅ {mention} sudo se hata diya!", parse_mode=enums.ParseMode.HTML)
        else:
            sudo_users.append(tu.id)
            sv(db)
            await msg.reply_text(f"╔══════════════════════════╗\n   🎉 WELCOME SUDO 🎉\n╚══════════════════════════╝\n\n👤 {mention}\n🆔 <code>{tu.id}</code>\n\n🔥 <b>AAPKO SUDO ACCESS MIL GAYA!</b>\n\n⚡ Ab saari commands use kar sakte ho!\n👑 Owner: <a href='tg://user?id={OWNER_ID}'>Baap</a>\n\n💀 <b>JAO AB JAKE LOGO KI MAA CHODO!</b> 💀", parse_mode=enums.ParseMode.HTML)
            try:
                await app.send_message(tu.id, f"╔══════════════════════════╗\n   🎉 WELCOME SUDO 🎉\n╚══════════════════════════╝\n\n🔥 <b>AAPKO SUDO ACCESS MIL GAYA!</b>\n\n👑 Owner: <a href='tg://user?id={OWNER_ID}'>Baap</a>\n\n🚀 Ab bot ki saari commands use karo!\n<code>.alive</code> se bot online karo!\n\n💀 <b>RANDI ITACHI PAPA BOL!</b> 💀", parse_mode=enums.ParseMode.HTML)
            except:
                pass
    
    elif cmd == ".sudolist":
        if not sudo_users:
            await msg.reply_text("❌ Koi sudo user nahi!", parse_mode=enums.ParseMode.HTML)
            return
        t = f"🔑 <b>Sudo Users ({len(sudo_users)}):</b>\n\n"
        for uid2 in sudo_users:
            try:
                u2 = await app.get_users(uid2)
                t += f"• {mu(u2)} (<code>{uid2}</code>)\n"
            except:
                t += f"• Unknown (<code>{uid2}</code>)\n"
        await msg.reply_text(t, parse_mode=enums.ParseMode.HTML)
    
    # ===================== BROADCAST =====================
    
    elif cmd == ".bcast":
        if not cmd_args:
            await msg.reply_text("❌ Usage: <code>.bcast [message]</code>", parse_mode=enums.ParseMode.HTML)
            return
        success = 0
        status = await msg.reply_text("📢 Broadcasting...", parse_mode=enums.ParseMode.HTML)
        for g in groups:
            try:
                await app.send_message(int(g), f"📢 <b>BROADCAST:</b>\n\n{cmd_args}", parse_mode=enums.ParseMode.HTML)
                success += 1
                await asyncio.sleep(0.2)
            except:
                pass
        await status.edit_text(f"✅ {success}/{len(groups)} groups mein bhej diya!", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".tagbcast":
        if len(args) < 2:
            await msg.reply_text("❌ Usage: <code>.tagbcast @user [msg]</code>", parse_mode=enums.ParseMode.HTML)
            return
        tu = await gu(args[0], msg)
        if not tu:
            await msg.reply_text("❌ User nahi mila!", parse_mode=enums.ParseMode.HTML)
            return
        bmsg = " ".join(args[1:])
        mention = mu(tu)
        success = 0
        status = await msg.reply_text(f"📢 Tag broadcasting to {len(groups)} groups...", parse_mode=enums.ParseMode.HTML)
        for g in groups:
            try:
                await app.send_message(int(g), f"{mention}\n\n📢 {bmsg}", parse_mode=enums.ParseMode.HTML)
                success += 1
                await asyncio.sleep(0.2)
            except:
                pass
        await status.edit_text(f"✅ {success}/{len(groups)} groups!", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".chatbox":
        if not cmd_args:
            await msg.reply_text("❌ Usage: <code>.chatbox @user [msg]</code> ya <code>.chatbox [msg]</code>", parse_mode=enums.ParseMode.HTML)
            return
        if args and args[0].startswith("@"):
            tu = await gu(args[0], msg)
            if not tu:
                await msg.reply_text("❌ User nahi mila!", parse_mode=enums.ParseMode.HTML)
                return
            bmsg = " ".join(args[1:])
            if not bmsg:
                await msg.reply_text("❌ Kuch likho!", parse_mode=enums.ParseMode.HTML)
                return
            mention = mu(tu)
            success = 0
            for g in groups:
                try:
                    await app.send_message(int(g), f"{mention}\n\n📢 {bmsg}", parse_mode=enums.ParseMode.HTML)
                    success += 1
                    await asyncio.sleep(0.2)
                except:
                    pass
            await msg.reply_text(f"✅ {success} groups!", parse_mode=enums.ParseMode.HTML)
        else:
            success = 0
            status = await msg.reply_text("📤 Sending...", parse_mode=enums.ParseMode.HTML)
            for g in groups:
                try:
                    await app.send_message(int(g), f"📢 {cmd_args}", parse_mode=enums.ParseMode.HTML)
                    success += 1
                    await asyncio.sleep(0.2)
                except:
                    pass
            await status.edit_text(f"✅ {success} groups!", parse_mode=enums.ParseMode.HTML)
    
    # ===================== EXTRA =====================
    
    elif cmd == ".id":
        await msg.reply_text(f"👤 Name: {mu(sender)}\n🆔 ID: <code>{uid}</code>\n📛 Username: @{sender.username if sender.username else 'N/A'}\n🤖 Bot: {sender.is_bot}\n💎 Premium: {sender.is_premium}", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".info":
        tu = None
        if msg.reply_to_message and msg.reply_to_message.from_user:
            tu = msg.reply_to_message.from_user
        elif args:
            tu = await gu(args[0], msg)
        if not tu:
            await msg.reply_text("❌ Usage: <code>.info @user</code> ya reply karke", parse_mode=enums.ParseMode.HTML)
            return
        try:
            member = await app.get_chat_member(cid, tu.id)
            status = str(member.status).split(".")[-1] if member.status else "Unknown"
        except:
            status = "Not in group"
        await msg.reply_text(f"👤 {mu(tu)}\n🆔 <code>{tu.id}</code>\n📛 @{tu.username if tu.username else 'N/A'}\n🤖 Bot: {'Yes' if tu.is_bot else 'No'}\n💎 Premium: {'Yes' if getattr(tu,'is_premium',False) else 'No'}\n📊 Status: {status}\n🔑 Sudo: {'Yes' if tu.id in sudo_users else 'No'}\n👑 Owner: {'Yes' if tu.id == OWNER_ID else 'No'}", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".hack":
        tu = None
        if msg.reply_to_message and msg.reply_to_message.from_user:
            tu = msg.reply_to_message.from_user
        elif args:
            tu = await gu(args[0], msg)
        if not tu:
            await msg.reply_text("❌ Usage: <code>.hack @user</code> ya reply karke", parse_mode=enums.ParseMode.HTML)
            return
        mention = mu(tu)
        m = await msg.reply_text(f"🖥️ Hacking {mention}...", parse_mode=enums.ParseMode.HTML)
        stages = [
            "📡 Connecting...",
            "🔓 Bypassing encryption...",
            "📊 Extracting data...",
            f"📱 Phone: +91-{random.randint(7000000000,9999999999)}",
            f"📧 Email: {(tu.first_name or 'user').lower()}@gmail.com",
            f"🔑 Password: {'*'*12}",
            f"📍 Location: {random.choice(['Mumbai','Delhi','Bangalore','Pune'])}",
            "📤 Uploading...",
            "✅ HACK COMPLETE!"
        ]
        for stage in stages:
            await m.edit_text(f"🖥️ {stage}")
            await asyncio.sleep(0.8)
        await m.edit_text(f"╔══════════════════════╗\n   ✅ HACKED ✅\n╚══════════════════════╝\n\n👤 {mention}\n🆔 <code>{tu.id}</code>\n\n😈 <b>Just kidding! Safe hai 🛡️</b>", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".spam":
        if len(args) < 2:
            await msg.reply_text("❌ Usage: <code>.spam 5 Hello</code>", parse_mode=enums.ParseMode.HTML)
            return
        count = int(args[0]) if args[0].isdigit() else 1
        smsg = " ".join(args[1:])
        if count > 100: count = 100
        await msg.reply_text(f"⏳ Spamming <code>{count}</code> times...", parse_mode=enums.ParseMode.HTML)
        for i in range(count):
            try:
                await app.send_message(cid, f"<b>{i+1}/{count}</b>: {smsg}", parse_mode=enums.ParseMode.HTML)
                await asyncio.sleep(0.2)
            except FloodWait as e:
                await asyncio.sleep(e.value + 1)
            except:
                pass
        await msg.reply_text(f"✅ Done! {count} messages!", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".quote":
        quotes = [
            "Zindagi mein do cheezein kabhi mat bhoolna: Apni family aur apne enemies. 😎",
            "Insaan woh nahi hota jo sochta hai, insaan woh hota hai jo karta hai. 🔥",
            "Kamyabi ka raasta asaan nahi hota, lekin mushkilon ke baad jo maza aata hai, woh kisi aur cheez mein nahi. 🏆",
            "Jab tak tumhare saans chal rahe hain, tab tak opportunity hai. Tab tak kuch bhi possible hai. 🚀",
            "Kuch log soch mein rehte hain, kuch log sapne dekhte hain, aur kuch log jaag kar woh karte hain jo sapne dekhne walo ko bhi na aa sake. 👑",
            "Girna allowed hai, bas uthna zaroori hai. Harr baar uth kar khade ho jao. ⚡",
            "Sabse bada dard ye hai ki tumhare paas potential hai lekin discipline nahi. 🎯",
            "Agar duniya tumhe neeche gira deti hai, to mat ro. Bas utho aur duniya ko dikhao ki tum gira nahi the, tum utar ke aaye the. 💀",
            "Woh log jo tumhari kamiyaan ginte hain, unhe kabhi pata nahi chalega ki tumhari kya khubiyaan hain. 👁️",
            "Duniya mein 2 tarah ke log hote hain: Ek jo sapne dekhte hain, aur ek jo sapne sach karte hain. Tu kaunsa hai? 🔥",
        ]
        await msg.reply_text(f"💬 <b>Quote:</b>\n\n<i>{random.choice(quotes)}</i>", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".joke":
        jokes = [
            "Teacher: Beta tumhari shaadi ho gayi? Student: Nahi sir, main abhi 10th mein hoon. Teacher: To phir tumhara baccha school kyun aata hai? 😂",
            "Ek aadmi doctor ke paas gaya: Doctor: Kya problem hai? Aadmi: Mera beta mujhe 'Papa' nahi kehta. Doctor: Kitna bada hai beta? Aadmi: 35 saal ka! 🤣",
            "Biwi: Tum mujhse pyaar karte ho? Patika: Haan. Biwi: Kitna? Patika: Itna ki tumse door rahne ke liye office jaata hoon! 😅",
            "Papa: Beta, exam mein kitne number aaye? Beta: 100 mein se 100. Papa: Wah! Kya baat hai! Beta: Haan papa, 100 mein se 100 number GALAT! 🤣",
            "Girlfriend: Tum mere liye kya karoge? Boyfriend: Main tumhare liye Netflix password bhi share kar dunga! 😱",
            "Boss: Tumhe kaam karte hue 5 saal ho gaye, lekin tum aaj bhi wahi ho. Employee: Haan boss, main aaj bhi wahi hoon. Tum hi to nahi badle! 😎",
            "Patni: Tum mujhse pyaar karte ho? Pati: Haan. Patni: To mujhe khareed do. Pati: Kaunsa brand? Patni: Gucci ka bag. Pati: Mera pyar sachha hai, jhootha nahi! 🏃",
            "Santa: Doctor sahab, meri biwi mujhe samajhti nahi. Doctor: To aap usse samjhao. Santa: Samjhaya, ab woh mujhe aur bhi nahi samajhti! 😂",
            "Teacher: Tum sabse bada number batao. Student: 9. Teacher: Aur usse bada? Student: 6 ulta karke! 🤡",
        ]
        await msg.reply_text(f"😂 <b>Joke:</b>\n\n{random.choice(jokes)}", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".calc":
        if not args:
            await msg.reply_text("❌ Usage: <code>.calc 2+2</code>", parse_mode=enums.ParseMode.HTML)
            return
        expr = "".join(args)
        if not re.match(r'^[\d+\-*/().%\s]+$', expr):
            await msg.reply_text("❌ Sirf numbers aur operators!", parse_mode=enums.ParseMode.HTML)
            return
        try:
            result = eval(expr)
            await msg.reply_text(f"🧮 <code>{expr}</code> = <code>{result}</code>", parse_mode=enums.ParseMode.HTML)
        except Exception as e:
            await msg.reply_text(f"❌ {e}", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".shayari":
        if not args:
            types_list = "\n".join([f"• <code>{t}</code> - {len(v)} lines" for t,v in shayari.items()]) if shayari else "❌ Koi shayari nahi!"
            await msg.reply_text(f"📖 <b>Shayari Types:</b>\n{types_list}\n\nAdd: <code>.shayari add type line</code>\nSend: <code>.shayari type @user</code>", parse_mode=enums.ParseMode.HTML)
            return
        
        if args[0] == "add" and len(args) >= 3:
            stype = args[1].lower()
            sline = " ".join(args[2:])
            if stype not in shayari: shayari[stype] = []
            shayari[stype].append(sline)
            sv(db)
            await msg.reply_text(f"✅ Added to <code>{stype}</code>! Total: {len(shayari[stype])}", parse_mode=enums.ParseMode.HTML)
            return
        
        stype = args[0].lower()
        if stype not in shayari or not shayari[stype]:
            await msg.reply_text(f"❌ <code>{stype}</code> mein koi shayari nahi!", parse_mode=enums.ParseMode.HTML)
            return
        
        if len(args) >= 2 and args[1].startswith("@"):
            tu = await gu(args[1], msg)
            if tu:
                count = int(args[2]) if len(args) >= 3 and args[2].isdigit() else 1
                if count > 10: count = 10
                await msg.reply_text(f"⏳ Bhej raha hoon {count} shayari...", parse_mode=enums.ParseMode.HTML)
                for _ in range(count):
                    line = random.choice(shayari[stype])
                    try:
                        await app.send_message(cid, f"{mu(tu)}\n\n{line}", parse_mode=enums.ParseMode.HTML)
                    except:
                        pass
                    await asyncio.sleep(0.5)
                await msg.reply_text(f"✅ Done!", parse_mode=enums.ParseMode.HTML)
            else:
                await msg.reply_text("❌ User nahi mila!", parse_mode=enums.ParseMode.HTML)
        else:
            line = random.choice(shayari[stype])
            await msg.reply_text(f"📖 <b>{stype}:</b>\n\n{line}", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".addsticker":
        if not msg.reply_to_message or not msg.reply_to_message.sticker:
            await msg.reply_text("❌ Kisi sticker pe reply karo!", parse_mode=enums.ParseMode.HTML)
            return
        sid = msg.reply_to_message.sticker.file_id
        stickers.append(sid)
        sv(db)
        await msg.reply_text(f"✅ Sticker added! Total: {len(stickers)}", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".sticker":
        if not stickers:
            await msg.reply_text("❌ Koi sticker nahi!", parse_mode=enums.ParseMode.HTML)
            return
        if not args:
            await msg.reply_text("❌ Usage: <code>.sticker @user [count]</code>", parse_mode=enums.ParseMode.HTML)
            return
        tu = await gu(args[0], msg)
        if not tu:
            await msg.reply_text("❌ User nahi mila!", parse_mode=enums.ParseMode.HTML)
            return
        count = int(args[1]) if len(args) >= 2 and args[1].isdigit() else 1
        if count > 10: count = 10
        await msg.reply_text(f"⏳ {count} sticker bhej raha hoon...", parse_mode=enums.ParseMode.HTML)
        for _ in range(count):
            try:
                await app.send_sticker(cid, random.choice(stickers))
            except:
                pass
            await asyncio.sleep(0.3)
        await msg.reply_text("✅ Done!", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".gc":
        dialogs = []
        async for d in app.get_dialogs():
            if d.chat.type in [enums.ChatType.GROUP, enums.ChatType.SUPERGROUP]:
                dialogs.append(d)
        t = f"📦 <b>Total Groups:</b> {len(dialogs)}\n\n"
        for i, d in enumerate(dialogs[:30], 1):
            t += f"{i}. {d.chat.title} (<code>{d.chat.id}</code>)\n"
        if len(dialogs) > 30:
            t += f"\n...aur {len(dialogs)-30} groups aur"
        await msg.reply_text(t, parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".reactions":
        if not args or args[0] not in ["on","off"]:
            await msg.reply_text("❌ Usage: <code>.reactions on</code> ya <code>.reactions off</code>", parse_mode=enums.ParseMode.HTML)
            return
        reactions_on = args[0] == "on"
        settings["reactions"] = reactions_on
        sv(db)
        s = "ON 🟢" if reactions_on else "OFF 🔴"
        await msg.reply_text(f"✅ Reactions {s}!", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".raidmode":
        if not args or args[0] not in ["on","off"]:
            await msg.reply_text("❌ Usage: <code>.raidmode on</code> ya <code>.raidmode off</code>", parse_mode=enums.ParseMode.HTML)
            return
        settings["auto_raid"] = args[0] == "on"
        sv(db)
        s = "ON 🟢" if settings["auto_raid"] else "OFF 🔴"
        await msg.reply_text(f"✅ Auto-Raid {s}!", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".reset":
        if uid != OWNER_ID:
            await msg.reply_text("❌ Sirf owner!", parse_mode=enums.ParseMode.HTML)
            return
        await msg.reply_text("⚠️ <b>RESET SHURU...</b>", parse_mode=enums.ParseMode.HTML)
        raid_lines.clear()
        shayari.clear()
        stickers.clear()
        groups.clear()
        muted.clear()
        sudo_users.clear()
        bot_status = "offline"
        raid_speed = 1.0
        settings = {"status":"offline","speed":1.0,"auto_raid":True,"reactions":True}
        active_raids.clear()
        # Reset files
        for p in FILES.values():
            try: os.remove(p)
            except: pass
        # Add default lines
        raid_lines.append("╔══════════════════════╗\n   🔥 {u} TERI MAA KI CHUT 🔥\n╚══════════════════════╝\n\nTERI MAKI CHUT MADARCHODO BOL DE YUTA TERA BAAP HAI\nVARNA TERI KI CHUT KOI RAMDI KI AULAD NHI BACHA PAYEGA\n\n💀 {u} RANDI ITACHI PAPA BOL 💀")
        raid_lines.append("╔══════════════════════╗\n   ⚔️ {u} TERA BAAP KAUN ⚔️\n╚══════════════════════╝\n\nMADARCHODO BAAP SE LADEGA APNE TERI MA KI CHUT KHA JAUNGA\nRAMDI TERI MAA KI CHHUT KA KHAA JAUNGAA MADARCHODO\n\n🔥 BOL {u} APNA BAAP KAUN 🔥")
        sv(db)
        await msg.reply_text("╔══════════════════════╗\n   ✅ RESET COMPLETE ✅\n╚══════════════════════╝\n\n🔄 Sab reset!\n❌ Bot offline\n📌 <code>.alive</code> karo!", parse_mode=enums.ParseMode.HTML)
    
    elif cmd == ".restart":
        if uid != OWNER_ID:
            await msg.reply_text("❌ Sirf owner!", parse_mode=enums.ParseMode.HTML)
            return
        await msg.reply_text("🔄 <b>RESTARTING...</b>", parse_mode=enums.ParseMode.HTML)
        sv(db)
        os.execl(sys.executable, sys.executable, *sys.argv)
    
    # UNKNOWN COMMAND
    else:
        await msg.reply_text(f"╔══════════════════════╗\n   ❌ GALAT COMMAND ❌\n╚══════════════════════╝\n\n<code>{cmd}</code> yeh command exist nahi karti!\n\n✅ Sahi commands ke liye <code>.menu</code> ya <code>.help</code> daalein!\n\n👑 Owner: <a href='tg://user?id={OWNER_ID}'>Baap</a>", parse_mode=enums.ParseMode.HTML)

# ============================================================
# MUTE DELETE
# ============================================================
@app.on_message(filters.group & ~filters.me)
async def mute_del(client: Client, msg: Message):
    if not msg.from_user: return
    uid = msg.from_user.id
    cid = str(msg.chat.id)
    if uid == OWNER_ID or uid in sudo_users: return
    if cid in muted and uid in muted[cid]:
        try: await msg.delete()
        except: pass

# ============================================================
# NEW GROUP
# ============================================================
@app.on_message(filters.group & filters.new_chat_members)
async def new_grp(client: Client, msg: Message):
    me = client.me
    for m in msg.new_chat_members:
        if m.id == me.id:
            cid = str(msg.chat.id)
            if cid not in groups:
                groups.append(cid)
                sv(db)
            await msg.reply_text(
                "╔══════════════════════════════╗\n"
                f"   ✅ BOT ADDED ✅\n"
                "╚══════════════════════════════╝\n\n"
                f"{BOT_VERSION}\n\n"
                f"👑 Owner: @Itachi\n"
                f"📌 <code>.alive</code> se bot online karein\n\n"
                f"⚔️ <b>READY TO RAID!</b>"
            )

# ============================================================
# MAIN
# ============================================================
async def main():
    print(f"🔥 {BOT_VERSION}")
    print(f"👑 Owner: {OWNER_ID}")
    print(f"🔑 Sudo: {len(sudo_users)}")
    print(f"📜 Lines: {len(raid_lines)}")
    print(f"📦 Groups: {len(groups)}")
    
    await app.start()
    me = app.me
    print(f"✅ BOT ONLINE! @{me.username}")
    print(f"🔥 READY TO RAID!")
    
    await asyncio.Event().wait()

if __name__ == "__main__":
    try:
        app.run(main())
    except KeyboardInterrupt:
        print("\n❌ Bot stopped")
    except Exception as e:
        print(f"❌ Fatal: {e}")
        import traceback
        traceback.print_exc()
