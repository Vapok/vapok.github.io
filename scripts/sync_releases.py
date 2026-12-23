#!/usr/bin/env python3
"""
Vapok Gaming — Multi-Game Releases Synchronizer with Live Thunderstore, CurseForge & Discord Metrics
Synchronizes:
- Valheim Releases from /home/vapok/Modding/Releases
- Techtonica Releases from /home/vapok/Modding/Techtonica/Releases
- WoW: Forever Addons from /home/vapok/Modding/WoW Forever
Fetches live metrics from Thunderstore APIs, CurseForge (cfwidget API), and Discord invite.
"""

import os
import sys
import json
import re
import shutil
import urllib.request

SITE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MODS_DIR = os.path.join(SITE_DIR, "_mods")
DATA_DIR = os.path.join(SITE_DIR, "_data")
CHANGELOGS_DIR = os.path.join(SITE_DIR, "_includes", "changelogs")
ASSETS_IMG_DIR = os.path.join(SITE_DIR, "assets", "images", "mods")

os.makedirs(MODS_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(CHANGELOGS_DIR, exist_ok=True)
os.makedirs(ASSETS_IMG_DIR, exist_ok=True)

GAME_CONFIGS = [
    {
        "game": "Valheim",
        "category": "valheim",
        "community": "valheim",
        "releases_dir": "/home/vapok/Modding/Releases",
        "ts_api": "https://thunderstore.io/c/valheim/api/v1/package/"
    },
    {
        "game": "Techtonica",
        "category": "techtonica",
        "community": "techtonica",
        "releases_dir": "/home/vapok/Modding/Techtonica/Releases",
        "ts_api": "https://thunderstore.io/c/techtonica/api/v1/package/"
    }
]

WOW_ADDON_CONFIGS = [
    {
        "slug": "tradechatui",
        "name": "TradeChatUI",
        "game": "WoW: Forever",
        "category": "wow-forever",
        "source_dir": "/home/vapok/Modding/WoW Forever/TradeChatUI",
        "toc_file": "TradeChatUI.toc",
        "curseforge_project_id": "1895406",
        "curseforge_url": "https://www.curseforge.com/wow/addons/tradechatui",
        "website_url": "https://github.com/Vapok/TradeChatUI",
        "description": "Personal Trade chat feed sorting WTS, WTB, and Services posts with character relevance matching, quiet Trade Chat tab, per-player threaded Whispers, and an ad composer for World of Warcraft: Forever.",
        "image": "/assets/images/mods/tradechatui/tradechatui-og.png",
        "telemetry": False,
        "gallery": [
            {
                "image": "/assets/images/mods/tradechatui/gallery/01-selling-tab.png",
                "thumb": "/assets/images/mods/tradechatui/gallery/01-selling-tab.png",
                "title": "Selling Tab (WTS Feed)",
                "desc": "Sorted WTS goods listings with All/Relevant toggle, duplicate collapsing, item icons, and one-click Whisper, Snooze, and Dismiss controls."
            },
            {
                "image": "/assets/images/mods/tradechatui/gallery/02-buying-tab.png",
                "thumb": "/assets/images/mods/tradechatui/gallery/02-buying-tab.png",
                "title": "Buying Tab (WTB Feed)",
                "desc": "Live WTB goods requests and item-linked LF posts with instant search filtering, expiry timers, and character relevance highlighting."
            },
            {
                "image": "/assets/images/mods/tradechatui/gallery/03-services-tab.png",
                "thumb": "/assets/images/mods/tradechatui/gallery/03-services-tab.png",
                "title": "Services Tab (Crafting & Class)",
                "desc": "Crafting and class service offers (LFW/WTS) and requests (LF/WTB) with profession badges, lockbox skill filtering, and snooze controls."
            },
            {
                "image": "/assets/images/mods/tradechatui/gallery/04-advertise-tab.png",
                "thumb": "/assets/images/mods/tradechatui/gallery/04-advertise-tab.png",
                "title": "Advertise Tab & Ad Composer",
                "desc": "Saved ad templates, profession/class/bag Source Browser, live %sl% skill-level preview, repeat timer, and click-to-post campaign controls."
            },
            {
                "image": "/assets/images/mods/tradechatui/gallery/05-trade-chat-tab.png",
                "thumb": "/assets/images/mods/tradechatui/gallery/05-trade-chat-tab.png",
                "title": "Trade Chat Tab",
                "desc": "Dedicated Trade chat window with Trade Only/All toggle, chatter filtering, 255-character compose bar, item linking, and sent-message history."
            },
            {
                "image": "/assets/images/mods/tradechatui/gallery/06-whispers-tab.png",
                "thumb": "/assets/images/mods/tradechatui/gallery/06-whispers-tab.png",
                "title": "Whispers Tab (Threaded Comms)",
                "desc": "Per-player whisper threads with inline Feed context, Invite/Snooze/Close actions, and automatic idle cleanup outside cities."
            }
        ]
    },
    {
        "slug": "community-dkp-forever",
        "name": "CommunityDKP Forever",
        "game": "WoW: Forever",
        "category": "wow-forever",
        "source_dir": "/home/vapok/Modding/WoW Forever/CommunityDKPForever",
        "toc_file": "CommunityDKPForever.toc",
        "curseforge_project_id": "1832318",
        "curseforge_url": "https://www.curseforge.com/wow/addons/community-dkp-forever-premier-raiding-guild-dkp",
        "website_url": "https://github.com/Vapok/CommunityDKPForever",
        "wiki_url": "https://github.com/Vapok/CommunityDKPForever/wiki/Home",
        "description": "Complete guild & Community Teams raid loot management supporting 4 DKP modes (including Zero Sum Roll) and 2 Non-DKP modes (MS > OS +1 and Loot Council), live bidding, raid timer, and audit history for World of Warcraft: Forever.",
        "image": "/assets/images/mods/community-dkp-forever/community-dkp-forever-og.png",
        "telemetry": False,
        "gallery": [
            {
                "image": "/assets/images/mods/community-dkp-forever/gallery/01-roster-window.png",
                "thumb": "/assets/images/mods/community-dkp-forever/gallery/01-roster-window.png",
                "title": "Main DKP Roster Window",
                "desc": "Live Guild & Community Team DKP roster with class filters, raid status, and bidding controls."
            },
            {
                "image": "/assets/images/mods/community-dkp-forever/gallery/02-mode-tabs-guild-community.png",
                "thumb": "/assets/images/mods/community-dkp-forever/gallery/02-mode-tabs-guild-community.png",
                "title": "Guild Mode & Community Teams Tabs",
                "desc": "Run guild raids and cross-guild PUG or Community Teams side by side with isolated rosters and history."
            },
            {
                "image": "/assets/images/mods/community-dkp-forever/gallery/03-officer-bidding.png",
                "thumb": "/assets/images/mods/community-dkp-forever/gallery/03-officer-bidding.png",
                "title": "Officer Bidding Window",
                "desc": "Live auction control panel tracking bids, rolls, tie highlights, and instant item awards."
            },
            {
                "image": "/assets/images/mods/community-dkp-forever/gallery/04-player-bidding.png",
                "thumb": "/assets/images/mods/community-dkp-forever/gallery/04-player-bidding.png",
                "title": "Raider Bid Window",
                "desc": "Clean raider interface for submitting minimum, custom, or roll-based bids during boss loot."
            },
            {
                "image": "/assets/images/mods/community-dkp-forever/gallery/05-community-manage-team.png",
                "thumb": "/assets/images/mods/community-dkp-forever/gallery/05-community-manage-team.png",
                "title": "Community Team Management",
                "desc": "Create teams, share Team Codes, and assign Leader, Co-Leader, and Master Looter roles."
            },
            {
                "image": "/assets/images/mods/community-dkp-forever/gallery/06-adjust-dkp.png",
                "thumb": "/assets/images/mods/community-dkp-forever/gallery/06-adjust-dkp.png",
                "title": "Adjust DKP & Raid Timer",
                "desc": "Boss kill bonuses, automated raid interval timers, manual adjustments, decay, and Zero Sum payouts."
            },
            {
                "image": "/assets/images/mods/community-dkp-forever/gallery/07-loot-history.png",
                "thumb": "/assets/images/mods/community-dkp-forever/gallery/07-loot-history.png",
                "title": "Loot Audit History",
                "desc": "Complete searchable record of every awarded item, winning DKP cost or roll, boss, and zone."
            },
            {
                "image": "/assets/images/mods/community-dkp-forever/gallery/08-dkp-modes.png",
                "thumb": "/assets/images/mods/community-dkp-forever/gallery/08-dkp-modes.png",
                "title": "DKP Modes & Zero Sum Roll",
                "desc": "Configure Minimum Bid, Static Values, Roll-Based Bidding, or Zero-Sum DKP with Roll support."
            }
        ]
    },
    {
        "slug": "questloghelper",
        "name": "QuestLogHelper",
        "game": "WoW: Forever",
        "category": "wow-forever",
        "source_dir": "/home/vapok/Modding/WoW Forever/QuestLogHelper",
        "toc_file": "QuestLogHelper.toc",
        "curseforge_project_id": "1850638",
        "curseforge_url": "https://www.curseforge.com/wow/addons/quest-log-helper-easier-quest-tracking",
        "website_url": "https://github.com/Vapok/QuestLogHelper",
        "description": "Control automatic quest tracking, track or untrack quests in bulk, filter by difficulty/status/dungeon exclusion, and bulk abandon selected quests in World of Warcraft: Forever.",
        "image": "/assets/images/mods/questloghelper/questloghelper-og.png",
        "telemetry": False,
        "gallery": [
            {
                "image": "/assets/images/mods/questloghelper/gallery/01-filter-menu.png",
                "thumb": "/assets/images/mods/questloghelper/gallery/01-filter-menu.png",
                "title": "Quest Filter Menu & Abandon All",
                "desc": "Filter by Completed, Grey, Green, Yellow, Orange, Red, Below Level, and Exclude Dungeons."
            },
            {
                "image": "/assets/images/mods/questloghelper/gallery/02-gear-menu.png",
                "thumb": "/assets/images/mods/questloghelper/gallery/02-gear-menu.png",
                "title": "Quest Log Gear Menu",
                "desc": "Toggle Auto-Track Quests directly from the Quest Log gear menu without touching console commands."
            },
            {
                "image": "/assets/images/mods/questloghelper/gallery/03-tooltip.png",
                "thumb": "/assets/images/mods/questloghelper/gallery/03-tooltip.png",
                "title": "Bulk Tracking Checkboxes & Tooltips",
                "desc": "Zone and All Quests checkboxes with live tracked counts and clear action tooltips."
            },
            {
                "image": "/assets/images/mods/questloghelper/gallery/04-options.png",
                "thumb": "/assets/images/mods/questloghelper/gallery/04-options.png",
                "title": "Addon Options & Filter Mode",
                "desc": "Switch between OR and AND filter logic and manage account-wide auto-tracking settings."
            }
        ]
    }
]

MOD_OVERRIDES = {
    "bepinex_configdrawers": {
        "name": "BepInEx.ConfigDrawers",
        "game": "BepInEx",
        "category": "bepinex",
        "slug": "bepinex-configdrawers",
        "telemetry": False,
        "website_url": "https://github.com/Vapok/BepInEx.ConfigDrawers",
        "nexusmods_url": "https://www.nexusmods.com/valheim/mods/3909",
        "gallery": [
            {
                "image": "/assets/images/mods/bepinex-configdrawers/gallery/05-settings-drawer.png",
                "thumb": "/assets/images/mods/bepinex-configdrawers/gallery/05-settings-drawer.png",
                "title": "Interactive Settings Drawers",
                "desc": "Native setting controls for numeric sliders, dropdowns, vectors, and custom data tables."
            },
            {
                "image": "/assets/images/mods/bepinex-configdrawers/gallery/04-plugin-list.png",
                "thumb": "/assets/images/mods/bepinex-configdrawers/gallery/04-plugin-list.png",
                "title": "Plugin Drawer List",
                "desc": "Real-time list of all loaded BepInEx plugins with active setting counts and instant search filter."
            },
            {
                "image": "/assets/images/mods/bepinex-configdrawers/gallery/06-color-picker.png",
                "thumb": "/assets/images/mods/bepinex-configdrawers/gallery/06-color-picker.png",
                "title": "Color Spectrum Picker",
                "desc": "Real-time color wheel with HSV gradients, hex/RGB inputs, alpha slider, and palette swatches."
            },
            {
                "image": "/assets/images/mods/bepinex-configdrawers/gallery/07-config-file-browser.png",
                "thumb": "/assets/images/mods/bepinex-configdrawers/gallery/07-config-file-browser.png",
                "title": "Config File Browser",
                "desc": "In-game file browser scanning BepInEx config directories with category filters for .cfg, .json, and .yaml."
            },
            {
                "image": "/assets/images/mods/bepinex-configdrawers/gallery/08-config-file-editor.png",
                "thumb": "/assets/images/mods/bepinex-configdrawers/gallery/08-config-file-editor.png",
                "title": "In-Game Code & File Editor",
                "desc": "Full-screen code editor with syntax highlighting, line numbers, two-line metrics gutter, and live JSON/YAML validation."
            },
            {
                "image": "/assets/images/mods/bepinex-configdrawers/gallery/01-docked-left.png",
                "thumb": "/assets/images/mods/bepinex-configdrawers/gallery/01-docked-left.png",
                "title": "Docked Screen Rail (Left)",
                "desc": "Seamless left-edge screen dock that stays accessible without obstructing in-game elements."
            },
            {
                "image": "/assets/images/mods/bepinex-configdrawers/gallery/02-docked-right.png",
                "thumb": "/assets/images/mods/bepinex-configdrawers/gallery/02-docked-right.png",
                "title": "Docked Screen Rail (Right)",
                "desc": "Single-click switch to the right rail to adapt to your custom HUD layout."
            },
            {
                "image": "/assets/images/mods/bepinex-configdrawers/gallery/03-floating-window.png",
                "thumb": "/assets/images/mods/bepinex-configdrawers/gallery/03-floating-window.png",
                "title": "Draggable Floating Window",
                "desc": "Undock into a free-floating, moveable window with adjustable width and opacity."
            }
        ]
    },
    "adventurebackpacks": {
        "nexusmods_url": "https://www.nexusmods.com/valheim/mods/2204",
        "recipes_url": "/mods/adventurebackpacks/recipes/",
        "image": "/assets/images/mods/adventurebackpacks/adventurebackpacks-og.png",
        "custom_banner": """<div style="background: linear-gradient(135deg, rgba(13, 22, 36, 0.85) 0%, rgba(6, 8, 14, 0.95) 100%); border: 1px solid var(--border-strong); box-shadow: var(--border-glow); padding: 1.25rem 1.5rem; margin: 1.75rem 0; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 1rem; border-radius: var(--radius-subtle);">
  <div>
    <div style="font-family: var(--font-mono); font-size: 1.05rem; font-weight: 700; color: var(--ice-blue-bright); margin-bottom: 0.25rem; display: flex; align-items: center; gap: 0.5rem;">
      <span>📖</span> <span>The Book of Knowledge: Backpack Recipes</span>
    </div>
    <div style="font-size: 0.88rem; color: var(--text-main); line-height: 1.5;">
      Seeking the ancient crafting formulas, upgrade tiers, station requirements, and creature drop rates?
    </div>
  </div>
  <a href="{{ '/mods/adventurebackpacks/recipes/' | relative_url }}" class="cyber-btn btn-mint" style="text-decoration: none;">
    [ 📜 OPEN BOOK OF KNOWLEDGE ]
  </a>
</div>

"""
    },
    "randomspawnpointbruh": {
        "nexusmods_url": "https://www.nexusmods.com/valheim/mods/2544"
    },
    "saveyourluckbruh": {
        "nexusmods_url": "https://www.nexusmods.com/valheim/mods/4084",
        "image": "/assets/images/mods/saveyourluckbruh/header.png"
    },
    "wardmebruh": {
        "nexusmods_url": "https://www.nexusmods.com/valheim/mods/4434"
    }
}

def slugify(text):
    return re.sub(r'[\s_]+', '-', re.sub(r'[^\w\s-]', '', text).strip().lower())

def format_count(count):
    c = int(count)
    if c >= 1_000_000:
        val = (c // 100_000) / 10
        return f"{val:.1f}M+"
    if c >= 1_000:
        val = (c // 100) / 10
        return f"{val:.1f}K+"
    return f"{c:,}"


def fetch_thunderstore_metrics(community, api_url):
    metrics = {}
    total = 0
    try:
        req = urllib.request.Request(api_url, headers={"User-Agent": "VapokModdingSync/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            for p in data:
                owner = (p.get("owner") or p.get("namespace") or "").strip()
                if owner.lower() == "vapok":
                    name = p.get("name", "")
                    dl = sum(v.get("downloads", 0) for v in p.get("versions", [])) or p.get("downloads", 0)
                    pkg_url = p.get("package_url") or f"https://thunderstore.io/c/{community}/p/Vapok/{name}/"
                    metrics[name.lower()] = {
                        "downloads": dl,
                        "downloads_formatted": format_count(dl),
                        "thunderstore_url": pkg_url
                    }
                    total += dl
        print(f"[{community.upper()}] Fetched stats for {len(metrics)} Vapok mods (Total: {total:,})")
    except Exception as e:
        print(f"[{community.upper()}] Warning: Could not fetch Thunderstore API ({e}).")
    return metrics, total

def fetch_curseforge_metrics(project_id):
    result = {
        "downloads": 0,
        "downloads_formatted": "",
        "curseforge_url": "",
        "thumbnail": ""
    }
    if not project_id:
        return result
    url = f"https://api.cfwidget.com/{project_id}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "VapokModdingSync/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            dl_obj = data.get("downloads") or {}
            dl = int(dl_obj.get("total", 0) or 0)
            urls_obj = data.get("urls") or {}
            cf_url = urls_obj.get("curseforge") or urls_obj.get("project") or ""
            thumb = data.get("thumbnail") or ""
            result["downloads"] = dl
            result["downloads_formatted"] = format_count(dl) if dl > 0 else ""
            result["curseforge_url"] = cf_url
            result["thumbnail"] = thumb
            print(f"[CURSEFORGE] Project {project_id}: {dl:,} downloads")
    except Exception as e:
        print(f"[CURSEFORGE] Warning: Could not fetch project {project_id} ({e}).")
    return result

def fetch_discord_metrics(invite_code="5YAJkRFBXt"):
    url = f"https://discord.com/api/v9/invites/{invite_code}?with_counts=true"
    result = {
        "member_count": "1.3K+",
        "member_count_raw": 1337,
        "presence_count": 350,
        "invite_url": f"https://discord.gg/{invite_code}"
    }
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            m = data.get("approximate_member_count", 0)
            p = data.get("approximate_presence_count", 0)
            if m > 0:
                result["member_count_raw"] = m
                result["member_count"] = format_count(m)
                result["presence_count"] = p
                print(f"[DISCORD] Fetched stats: {m:,} members ({p:,} online)")
    except Exception as e:
        print(f"[DISCORD] Warning: Could not fetch Discord API ({e}). Using default stats.")
    return result

def enable_kramdown_html_markdown(text):
    def div_repl(m):
        attrs = m.group(1)
        if 'markdown=' not in attrs:
            return f'<div{attrs} markdown="1">'
        return m.group(0)
    return re.sub(r'<div([^>]*?)>', div_repl, text, flags=re.IGNORECASE)

def sync():
    # Clean existing collection docs
    for old_file in os.listdir(MODS_DIR):
        if old_file.endswith(".md"):
            os.remove(os.path.join(MODS_DIR, old_file))

    total_all_downloads = 0
    processed_mods = []

    for game_cfg in GAME_CONFIGS:
        game_name = game_cfg["game"]
        category = game_cfg["category"]
        community = game_cfg["community"]
        releases_dir = game_cfg["releases_dir"]
        ts_api = game_cfg["ts_api"]

        if not os.path.exists(releases_dir):
            print(f"Skipping {game_name}: {releases_dir} does not exist.")
            continue

        ts_metrics, ts_total = fetch_thunderstore_metrics(community, ts_api)
        total_all_downloads += ts_total

        folders = sorted(os.listdir(releases_dir))

        for folder_name in folders:
            # Exclude SpikeHimself, unreleased WIP mods, Hexium mirror builds, or non-Vapok releases
            if folder_name.lower() in ["xportal-vapok", "xportal"] or folder_name.lower().endswith("-hexium"):
                continue

            folder_path = os.path.join(releases_dir, folder_name)
            if not os.path.isdir(folder_path):
                continue

            manifest_path = os.path.join(folder_path, "manifest.json")
            readme_path = os.path.join(folder_path, "README.md")
            changelog_path = os.path.join(folder_path, "CHANGELOG.md")
            icon_path = os.path.join(folder_path, "icon.png")

            manifest = {}
            if os.path.exists(manifest_path):
                try:
                    with open(manifest_path, "r", encoding="utf-8-sig") as f:
                        manifest = json.load(f)
                except Exception as e:
                    print(f"Error reading manifest in {folder_name}: {e}")

            # Extract Clean Name
            raw_name = manifest.get("name")
            if not raw_name:
                # Remove prefix like Vapok- or suffix like -Vapok
                clean_fn = re.sub(r'^Vapok-|-Vapok$', '', folder_name)
                # Remove trailing version digits if any
                clean_fn = re.sub(r'-\d+\.\d+\.\d+.*$', '', clean_fn)
                raw_name = clean_fn

            version = manifest.get("version_number", "1.0.0")
            description = manifest.get("description", "").strip()
            website_url = manifest.get("website_url", f"https://github.com/Vapok/{raw_name}")
            dependencies = manifest.get("dependencies", [])

            override = MOD_OVERRIDES.get(raw_name.lower())
            mod_name = override["name"] if override and "name" in override else raw_name
            mod_game = override["game"] if override and "game" in override else game_name
            mod_category = override["category"] if override and "category" in override else category
            mod_telemetry = override.get("telemetry", True) if override else True
            mod_nexusmods_url = override.get("nexusmods_url", "") if override else ""
            if override and "website_url" in override:
                website_url = override["website_url"]

            if override and "slug" in override:
                slug = override["slug"]
            else:
                slug = slugify(f"{mod_category}-{raw_name}") if mod_category != "valheim" else slugify(raw_name)

            mod_img_dir = os.path.join(ASSETS_IMG_DIR, slug)
            os.makedirs(mod_img_dir, exist_ok=True)

            # Copy Icon
            icon_rel_path = ""
            if os.path.exists(icon_path):
                dest_icon = os.path.join(mod_img_dir, "icon.png")
                shutil.copy2(icon_path, dest_icon)
                icon_rel_path = f"/assets/images/mods/{slug}/icon.png"

            # Read README
            readme_content = ""
            if os.path.exists(readme_path):
                with open(readme_path, "r", encoding="utf-8-sig", errors="replace") as f:
                    readme_content = enable_kramdown_html_markdown(f.read())

            # Read CHANGELOG
            changelog_content = ""
            if os.path.exists(changelog_path):
                with open(changelog_path, "r", encoding="utf-8-sig", errors="replace") as f:
                    changelog_content = enable_kramdown_html_markdown(f.read())

            # Auto-detect Nexus Mods URL if not explicitly overridden
            if not mod_nexusmods_url:
                nexus_match = re.search(r'https://www\.nexusmods\.com/[a-zA-Z0-9_/]+mods/\d+', readme_content)
                if nexus_match:
                    mod_nexusmods_url = nexus_match.group(0)

            # Check metrics
            mod_metrics = ts_metrics.get(raw_name.lower(), {})
            downloads_formatted = mod_metrics.get("downloads_formatted", "")
            ts_url = mod_metrics.get("thunderstore_url", f"https://thunderstore.io/c/{community}/p/Vapok/{raw_name}/")

            # Save changelog in _includes/changelogs and copy to _data/changelogs
            with open(os.path.join(CHANGELOGS_DIR, f"{slug}.md"), "w", encoding="utf-8") as cf:
                cf.write(changelog_content)
            data_changelog_path = os.path.join(DATA_DIR, "changelogs", f"{slug}.md")
            if os.path.exists(os.path.join(DATA_DIR, "changelogs")):
                with open(data_changelog_path, "w", encoding="utf-8") as dcf:
                    dcf.write(changelog_content)

            # Custom banner and extra frontmatter
            recipes_url = override.get("recipes_url", "") if override else ""
            recipes_yaml = f'recipes_url: "{recipes_url}"\n' if recipes_url else ""
            image_url = override.get("image", "") if override else ""
            if not image_url and os.path.exists(os.path.join(mod_img_dir, f"{slug}-og.png")):
                image_url = f"/assets/images/mods/{slug}/{slug}-og.png"
            image_yaml = f'image: "{image_url}"\n' if image_url else ""

            if override and "custom_banner" in override and "## 📦 Backpack Catalogue" in readme_content:
                readme_content = readme_content.replace(
                    "## 📦 Backpack Catalogue",
                    override["custom_banner"] + "## 📦 Backpack Catalogue"
                )

            # Save mod document in _mods/
            mod_file_path = os.path.join(MODS_DIR, f"{slug}.md")
            deps_yaml = "\n".join([f'  - "{d}"' for d in dependencies]) if dependencies else "  []"
            telemetry_yaml = f"telemetry: {str(mod_telemetry).lower()}\n"
            nexus_yaml = f'nexusmods_url: "{mod_nexusmods_url}"\n' if mod_nexusmods_url else ""

            gallery_items = override.get("gallery", []) if override else []
            gallery_yaml = ""
            if gallery_items:
                gallery_yaml = "gallery:\n"
                for gi in gallery_items:
                    gallery_yaml += f"  - image: \"{gi['image']}\"\n"
                    gallery_yaml += f"    thumb: \"{gi['thumb']}\"\n"
                    gallery_yaml += f"    title: {json.dumps(gi['title'])}\n"
                    gallery_yaml += f"    desc: {json.dumps(gi['desc'])}\n"

            frontmatter = f"""---
layout: mod
title: "{mod_name}"
slug: "{slug}"
name: "{mod_name}"
game: "{mod_game}"
category: "{mod_category}"
version: "v{version}"
status: "ACTIVE"
badge_color: "mint"
website_url: "{website_url}"
{nexus_yaml}thunderstore_url: "{ts_url}"
downloads: "{downloads_formatted}"
icon: "{icon_rel_path}"
description: {json.dumps(description)}
dependencies:
{deps_yaml}
has_changelog: {str(bool(changelog_content)).lower()}
{telemetry_yaml}{recipes_yaml}{image_yaml}{gallery_yaml}---

{readme_content}
"""
            with open(mod_file_path, "w", encoding="utf-8") as mf:
                mf.write(frontmatter)

            print(f"  Synced: {mod_name} [{mod_game}] (v{version}) [Downloads: {downloads_formatted or 'N/A'}]")
            mod_entry = {
                "id": slug,
                "slug": slug,
                "name": mod_name,
                "game": mod_game,
                "category": mod_category,
                "version": f"v{version}",
                "status": "ACTIVE",
                "badge_color": "mint",
                "website_url": website_url,
                "nexusmods_url": mod_nexusmods_url,
                "thunderstore_url": ts_url,
                "downloads": downloads_formatted,
                "icon": icon_rel_path,
                "url": f"/mods/{slug}/",
                "description": description,
                "dependencies": dependencies,
                "telemetry": mod_telemetry
            }
            if recipes_url:
                mod_entry["recipes_url"] = recipes_url
            if image_url:
                mod_entry["image"] = image_url
            processed_mods.append(mod_entry)

    # Sync World of Warcraft: Forever addons (CurseForge)
    for wow_cfg in WOW_ADDON_CONFIGS:
        source_dir = wow_cfg["source_dir"]
        if not os.path.exists(source_dir):
            print(f"Skipping {wow_cfg['name']}: {source_dir} does not exist.")
            continue

        slug = wow_cfg["slug"]
        mod_name = wow_cfg["name"]
        mod_game = wow_cfg["game"]
        mod_category = wow_cfg["category"]
        website_url = wow_cfg["website_url"]
        wiki_url = wow_cfg.get("wiki_url", "")
        project_id = wow_cfg["curseforge_project_id"]
        cf_url = wow_cfg["curseforge_url"]
        description = wow_cfg["description"]
        image_url = wow_cfg.get("image", "")
        mod_telemetry = wow_cfg.get("telemetry", False)
        gallery_items = wow_cfg.get("gallery", [])

        # Parse Version from .toc file
        version = "1.0.0"
        toc_path = os.path.join(source_dir, wow_cfg["toc_file"])
        if os.path.exists(toc_path):
            with open(toc_path, "r", encoding="utf-8-sig", errors="replace") as tf:
                toc_text = tf.read()
                m_ver = re.search(r'^##\s*Version:\s*(.+)$', toc_text, re.MULTILINE)
                if m_ver:
                    version = m_ver.group(1).strip()

        # Fetch live CurseForge metrics
        cf_metrics = fetch_curseforge_metrics(project_id)
        cf_dl = cf_metrics.get("downloads", 0)
        total_all_downloads += cf_dl
        downloads_formatted = cf_metrics.get("downloads_formatted", "")
        if cf_metrics.get("curseforge_url"):
            cf_url = cf_metrics["curseforge_url"]

        # Ensure icon.png exists in assets/images/mods/{slug}/
        mod_img_dir = os.path.join(ASSETS_IMG_DIR, slug)
        os.makedirs(mod_img_dir, exist_ok=True)
        dest_icon = os.path.join(mod_img_dir, "icon.png")
        icon_rel_path = f"/assets/images/mods/{slug}/icon.png"
        if not os.path.exists(dest_icon) and cf_metrics.get("thumbnail"):
            try:
                req = urllib.request.Request(cf_metrics["thumbnail"], headers={"User-Agent": "VapokModdingSync/1.0"})
                with urllib.request.urlopen(req, timeout=10) as resp, open(dest_icon, "wb") as out_f:
                    out_f.write(resp.read())
            except Exception as e:
                print(f"  Warning: Could not download icon for {mod_name}: {e}")
        if not os.path.exists(dest_icon):
            icon_rel_path = ""

        # Read README.md
        readme_path = os.path.join(source_dir, "README.md")
        readme_content = ""
        if os.path.exists(readme_path):
            with open(readme_path, "r", encoding="utf-8-sig", errors="replace") as f:
                readme_content = enable_kramdown_html_markdown(f.read())
                readme_content = readme_content.replace("(CHANGELOG.md)", "(#tab-changelog)")

        # Read CHANGELOG.md
        changelog_path = os.path.join(source_dir, "CHANGELOG.md")
        changelog_content = ""
        if os.path.exists(changelog_path):
            with open(changelog_path, "r", encoding="utf-8-sig", errors="replace") as f:
                changelog_content = enable_kramdown_html_markdown(f.read())

        with open(os.path.join(CHANGELOGS_DIR, f"{slug}.md"), "w", encoding="utf-8") as cf:
            cf.write(changelog_content)
        data_changelog_dir = os.path.join(DATA_DIR, "changelogs")
        if os.path.exists(data_changelog_dir):
            with open(os.path.join(data_changelog_dir, f"{slug}.md"), "w", encoding="utf-8") as dcf:
                dcf.write(changelog_content)

        gallery_yaml = ""
        if gallery_items:
            gallery_yaml = "gallery:\n"
            for gi in gallery_items:
                gallery_yaml += f"  - image: \"{gi['image']}\"\n"
                gallery_yaml += f"    thumb: \"{gi['thumb']}\"\n"
                gallery_yaml += f"    title: {json.dumps(gi['title'])}\n"
                gallery_yaml += f"    desc: {json.dumps(gi['desc'])}\n"

        wiki_yaml = f'wiki_url: "{wiki_url}"\n' if wiki_url else ""
        image_yaml = f'image: "{image_url}"\n' if image_url else ""
        telemetry_yaml = f"telemetry: {str(mod_telemetry).lower()}\n"

        frontmatter = f"""---
layout: mod
title: "{mod_name}"
slug: "{slug}"
name: "{mod_name}"
game: "{mod_game}"
category: "{mod_category}"
version: "v{version}"
status: "ACTIVE"
badge_color: "mint"
website_url: "{website_url}"
{wiki_yaml}curseforge_url: "{cf_url}"
curseforge_project_id: "{project_id}"
downloads: "{downloads_formatted}"
downloads_source: "CF"
icon: "{icon_rel_path}"
description: {json.dumps(description)}
dependencies:
  []
has_changelog: {str(bool(changelog_content)).lower()}
{telemetry_yaml}{image_yaml}{gallery_yaml}---

{readme_content}
"""
        mod_file_path = os.path.join(MODS_DIR, f"{slug}.md")
        with open(mod_file_path, "w", encoding="utf-8") as mf:
            mf.write(frontmatter)

        print(f"  Synced: {mod_name} [{mod_game}] (v{version}) [Downloads: {downloads_formatted or 'N/A'}]")
        mod_entry = {
            "id": slug,
            "slug": slug,
            "name": mod_name,
            "game": mod_game,
            "category": mod_category,
            "version": f"v{version}",
            "status": "ACTIVE",
            "badge_color": "mint",
            "website_url": website_url,
            "curseforge_url": cf_url,
            "curseforge_project_id": project_id,
            "downloads": downloads_formatted,
            "downloads_source": "CF",
            "icon": icon_rel_path,
            "url": f"/mods/{slug}/",
            "description": description,
            "dependencies": [],
            "telemetry": mod_telemetry
        }
        if wiki_url:
            mod_entry["wiki_url"] = wiki_url
        if image_url:
            mod_entry["image"] = image_url
        processed_mods.append(mod_entry)

    write_mods_yml(processed_mods)
    stats_data = write_stats_yml(processed_mods, total_all_downloads)

    print(f"\nSuccessfully synced {len(processed_mods)} mods across all games! Total Downloads: {stats_data['total_downloads']} | Discord: {stats_data['discord_members']}")


def write_mods_yml(processed_mods):
    with open(os.path.join(DATA_DIR, "mods.yml"), "w", encoding="utf-8") as dmf:
        for mod in processed_mods:
            dmf.write(f"- id: \"{mod['id']}\"\n")
            dmf.write(f"  slug: \"{mod['slug']}\"\n")
            dmf.write(f"  name: \"{mod['name']}\"\n")
            dmf.write(f"  game: \"{mod['game']}\"\n")
            dmf.write(f"  category: \"{mod['category']}\"\n")
            dmf.write(f"  version: \"{mod['version']}\"\n")
            dmf.write(f"  status: \"{mod.get('status', 'ACTIVE')}\"\n")
            dmf.write(f"  badge_color: \"{mod.get('badge_color', 'mint')}\"\n")
            dmf.write(f"  website_url: \"{mod['website_url']}\"\n")
            if mod.get("wiki_url"):
                dmf.write(f"  wiki_url: \"{mod['wiki_url']}\"\n")
            if mod.get("nexusmods_url"):
                dmf.write(f"  nexusmods_url: \"{mod['nexusmods_url']}\"\n")
            if mod.get("thunderstore_url"):
                dmf.write(f"  thunderstore_url: \"{mod['thunderstore_url']}\"\n")
            if mod.get("curseforge_url"):
                dmf.write(f"  curseforge_url: \"{mod['curseforge_url']}\"\n")
            if mod.get("curseforge_project_id"):
                dmf.write(f"  curseforge_project_id: \"{mod['curseforge_project_id']}\"\n")
            dmf.write(f"  downloads: \"{mod.get('downloads', '')}\"\n")
            if mod.get("downloads_source"):
                dmf.write(f"  downloads_source: \"{mod['downloads_source']}\"\n")
            dmf.write(f"  icon: \"{mod.get('icon', '')}\"\n")
            dmf.write(f"  url: \"{mod['url']}\"\n")
            dmf.write(f"  description: {json.dumps(mod['description'])}\n")
            if mod.get("recipes_url"):
                dmf.write(f"  recipes_url: \"{mod['recipes_url']}\"\n")
            if mod.get("image"):
                dmf.write(f"  image: \"{mod['image']}\"\n")
            if not mod.get("telemetry", True):
                dmf.write("  telemetry: false\n")
            if mod.get('dependencies'):
                dmf.write("  dependencies:\n")
                for dep in mod['dependencies']:
                    dmf.write(f"    - \"{dep}\"\n")
            else:
                dmf.write("  dependencies: []\n")
            dmf.write("\n")


def write_stats_yml(processed_mods, total_all_downloads):
    discord_stats = fetch_discord_metrics("5YAJkRFBXt")

    stats_data = {
        "total_downloads_raw": total_all_downloads,
        "total_downloads": format_count(total_all_downloads) if total_all_downloads > 0 else "1.0M+",
        "active_mods": len(processed_mods),
        "valheim_mods": len([m for m in processed_mods if m.get("category") == "valheim"]),
        "techtonica_mods": len([m for m in processed_mods if m.get("category") == "techtonica"]),
        "bepinex_mods": len([m for m in processed_mods if m.get("category") == "bepinex"]),
        "wow_forever_mods": len([m for m in processed_mods if m.get("category") == "wow-forever"]),
        "discord_members": discord_stats["member_count"],
        "discord_members_raw": discord_stats["member_count_raw"],
        "discord_members_formatted": f"{discord_stats['member_count_raw']:,}",
        "discord_online": discord_stats["presence_count"],
        "discord_invite": discord_stats["invite_url"]
    }

    with open(os.path.join(DATA_DIR, "stats.yml"), "w", encoding="utf-8") as sf:
        for k, v in stats_data.items():
            sf.write(f"{k}: \"{v}\"\n")

    return stats_data

def sync_metrics_only():
    print("Running in metrics-only sync mode (Thunderstore, CurseForge & Discord metrics)...")
    total_all_downloads = 0
    all_ts_metrics = {}

    for game_cfg in GAME_CONFIGS:
        community = game_cfg["community"]
        ts_api = game_cfg["ts_api"]
        metrics, total = fetch_thunderstore_metrics(community, ts_api)
        all_ts_metrics.update(metrics)
        total_all_downloads += total

    mods_file = os.path.join(DATA_DIR, "mods.yml")
    if not os.path.exists(mods_file):
        print(f"Error: {mods_file} does not exist.")
        return

    processed_mods = []
    current_mod = {}
    in_dependencies = False

    with open(mods_file, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if line.startswith("- id:"):
                if current_mod:
                    processed_mods.append(current_mod)
                current_mod = {"dependencies": []}
                in_dependencies = False
                val = re.sub(r'^- id:\s*"?([^"]*)"?.*$', r'\1', stripped)
                current_mod["id"] = val
            elif line.strip().startswith("dependencies:"):
                if "[]" in stripped:
                    current_mod["dependencies"] = []
                    in_dependencies = False
                else:
                    in_dependencies = True
            elif in_dependencies and stripped.startswith("- "):
                dep = re.sub(r'^-\s*"?([^"]*)"?.*$', r'\1', stripped)
                current_mod["dependencies"].append(dep)
            elif ":" in line and (not line.startswith(" ") or (line.startswith("  ") and not line.startswith("    "))):
                in_dependencies = False
                k, v = line.split(":", 1)
                k = k.strip()
                v = v.strip()
                if v.startswith('"') and v.endswith('"'):
                    try:
                        v = json.loads(v)
                    except Exception:
                        v = v.strip('"')
                else:
                    v = v.strip('"')
                if v == "true":
                    current_mod[k] = True
                elif v == "false":
                    current_mod[k] = False
                else:
                    current_mod[k] = v
        if current_mod:
            processed_mods.append(current_mod)

    for mod in processed_mods:
        mod_id = mod.get("id", "")
        mod_name = mod.get("name", "")
        cf_pid = mod.get("curseforge_project_id", "")

        if cf_pid:
            cf_metrics = fetch_curseforge_metrics(cf_pid)
            cf_dl = cf_metrics.get("downloads", 0)
            total_all_downloads += cf_dl
            if cf_metrics.get("downloads_formatted"):
                mod["downloads"] = cf_metrics["downloads_formatted"]
            if cf_metrics.get("curseforge_url"):
                mod["curseforge_url"] = cf_metrics["curseforge_url"]
        else:
            pkg_keys = [
                mod_id.lower(),
                mod_name.lower(),
                mod_id.replace("techtonica-", "").replace("bepinex-", "").lower(),
                mod_name.replace(".", "_").lower()
            ]
            matched_metric = None
            for k in pkg_keys:
                if k in all_ts_metrics:
                    matched_metric = all_ts_metrics[k]
                    break

            if matched_metric:
                dl_formatted = matched_metric.get("downloads_formatted", "")
                if dl_formatted:
                    mod["downloads"] = dl_formatted
                ts_url = matched_metric.get("thunderstore_url")
                if ts_url:
                    mod["thunderstore_url"] = ts_url

        slug = mod.get("slug", mod_id)
        mod_doc_path = os.path.join(MODS_DIR, f"{slug}.md")
        if os.path.exists(mod_doc_path) and mod.get("downloads"):
            with open(mod_doc_path, "r", encoding="utf-8") as mdf:
                content = mdf.read()
            new_content = re.sub(r'downloads:\s*"[^"]*"', f'downloads: "{mod["downloads"]}"', content)
            if new_content != content:
                with open(mod_doc_path, "w", encoding="utf-8") as mdf:
                    mdf.write(new_content)

    write_mods_yml(processed_mods)
    stats_data = write_stats_yml(processed_mods, total_all_downloads)

    print(f"\n[METRICS SYNC] Successfully updated {len(processed_mods)} mods! Total Downloads: {stats_data['total_downloads']} | Discord: {stats_data['discord_members']}")

if __name__ == "__main__":
    if "--metrics-only" in sys.argv:
        sync_metrics_only()
    else:
        has_local_releases = (
            any(os.path.exists(cfg["releases_dir"]) for cfg in GAME_CONFIGS)
            or any(os.path.exists(cfg["source_dir"]) for cfg in WOW_ADDON_CONFIGS)
        )
        if has_local_releases:
            sync()
        else:
            sync_metrics_only()

