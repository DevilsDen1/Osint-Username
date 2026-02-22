r'''
  _____             _ _     _____             
 |  __ \           (_) |   |  __ \            
 | |  | | _____   ___| |___| |  | | ___ _ __  
 | |  | |/ _ \ \ / / | / __| |  | |/ _ \ '_ \ 
 | |__| |  __/\ V /| | \__ \ |__| |  __/ | | |
 |_____/ \___| \_/ |_|_|___/_____/ \___|_| |_|
                                               
           Build. Break. Fix. | @DevilsDen1
''' # ---------------------------------------------------------
#  Developed by: DevilsDen1 (yanıyo ateşşş💕🥵)
#  Project     : OSINT Username Hunter
#               ▄︻デ══━一
#  Date        : 22.02.2026
#  "Yanıyo like phoenix , Feel like Rodman Dennis." ⚡
# ---------------------------------------------------------

import asyncio
import aiohttp
import re
import sys
import os
from colorama import Fore, Style, init

# Initialize Colorama for Windows compatibility
init(autoreset=True)

ASCII_BANNER = rf"""{Fore.CYAN}
  _____             _ _     _____             
 |  __ \           (_) |   |  __ \            
 | |  | | _____   ___| |___| |  | | ___ _ __  
 | |  | |/ _ \ \ / / | / __| |  | |/ _ \ '_ \ 
 | |__| |  __/\ V /| | \__ \ |__| |  __/ | | |
 |_____/ \___| \_/ |_|_|___/_____/ \___|_| |_|
                                               
           {Fore.RED}Build. Break. Fix. | @DevilsDen1{Fore.CYAN}
{Style.BRIGHT}{Fore.YELLOW}  [!] Phoenix Edition - High Speed OSINT Tool [!]{Fore.RESET}
"""

SITES = {
    "GitHub": {"url": "https://github.com/{}", "error_type": "status"},
    "Instagram": {"url": "https://www.instagram.com/{}/", "error_type": "text", "error_text": "Page Not Found"},
    "Reddit": {"url": "https://www.reddit.com/user/{}", "error_type": "text", "error_text": "page not found"},
    "Twitter": {"url": "https://twitter.com/{}", "error_type": "status"},
    "Pinterest": {"url": "https://www.pinterest.com/{}/", "error_type": "status"},
    "Snapchat": {"url": "https://www.snapchat.com/add/{}", "error_type": "status"},
    "TikTok": {"url": "https://www.tiktok.com/@{}", "error_type": "text", "error_text": "Couldn't find this account"},
    "YouTube": {"url": "https://www.youtube.com/@{}", "error_type": "status"},
    "Twitch": {"url": "https://www.twitch.tv/{}", "error_type": "status"},
    "Spotify": {"url": "https://open.spotify.com/user/{}", "error_type": "status"},
    "Steam": {"url": "https://steamcommunity.com/id/{}", "error_type": "text", "error_text": "The specified profile could not be found"},
    "Linktree": {"url": "https://linktr.ee/{}", "error_type": "status"},
    "Medium": {"url": "https://medium.com/@{}", "error_type": "status"},
    "Behance": {"url": "https://www.behance.net/{}", "error_type": "status"},
    "Dribbble": {"url": "https://dribbble.com/{}", "error_type": "status"},
    "GitLab": {"url": "https://gitlab.com/{}", "error_type": "status"},
    "Bitbucket": {"url": "https://bitbucket.org/{}/", "error_type": "status"},
    "DeviantArt": {"url": "https://www.deviantart.com/{}", "error_type": "status"},
    "Flickr": {"url": "https://www.flickr.com/people/{}", "error_type": "status"},
    "Vimeo": {"url": "https://vimeo.com/{}", "error_type": "status"},
    "SoundCloud": {"url": "https://soundcloud.com/{}", "error_type": "status"},
    "Bandcamp": {"url": "https://{}.bandcamp.com", "error_type": "status"},
    "Patreon": {"url": "https://www.patreon.com/{}", "error_type": "status"},
    "DailyMotion": {"url": "https://www.dailymotion.com/{}", "error_type": "status"},
    "Quora": {"url": "https://www.quora.com/profile/{}", "error_type": "status"},
    "Ask.fm": {"url": "https://ask.fm/{}", "error_type": "status"},
    "Tumblr": {"url": "https://{}.tumblr.com", "error_type": "status"},
    "Wordpress": {"url": "https://{}.wordpress.com", "error_type": "status"},
    "Blogspot": {"url": "https://{}.blogspot.com", "error_type": "status"},
    "ReverbNation": {"url": "https://www.reverbnation.com/{}", "error_type": "status"},
    "Wattpad": {"url": "https://www.wattpad.com/user/{}", "error_type": "status"},
    "Scribd": {"url": "https://www.scribd.com/{}", "error_type": "status"},
    "Issuu": {"url": "https://issuu.com/{}", "error_type": "status"},
    "Etsy": {"url": "https://www.etsy.com/people/{}", "error_type": "status"},
    "TripAdvisor": {"url": "https://www.tripadvisor.com/members/{}", "error_type": "status"},
    "Houzz": {"url": "https://www.houzz.com/user/{}", "error_type": "status"},
    "ProductHunt": {"url": "https://www.producthunt.com/@{}", "error_type": "status"},
    "AngelList": {"url": "https://angel.co/u/{}", "error_type": "status"},
    "Crunchbase": {"url": "https://www.crunchbase.com/person/{}", "error_type": "status"},
    "HackerRank": {"url": "https://www.hackerrank.com/{}", "error_type": "status"},
    "Codecademy": {"url": "https://www.codecademy.com/profiles/{}", "error_type": "status"},
    "Kaggle": {"url": "https://www.kaggle.com/{}", "error_type": "status"},
    "Gumroad": {"url": "https://gumroad.com/{}", "error_type": "status"},
    "BuyMeACoffee": {"url": "https://www.buymeacoffee.com/{}", "error_type": "status"},
    "Chess.com": {"url": "https://www.chess.com/member/{}", "error_type": "status"},
    "Duolingo": {"url": "https://www.duolingo.com/profile/{}", "error_type": "status"},
    "Letterboxd": {"url": "https://letterboxd.com/{}", "error_type": "status"},
    "Last.fm": {"url": "https://www.last.fm/user/{}", "error_type": "status"},
    "Pastebin": {"url": "https://pastebin.com/u/{}", "error_type": "status"},
    "Replit": {"url": "https://replit.com/@{}", "error_type": "status"},
    "Vsco": {"url": "https://vsco.co/{}", "error_type": "status"},
    "Vero": {"url": "https://vero.co/{}", "error_type": "status"}
}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
}

async def check_site(session, site_name, site_info, username):
    url = site_info["url"].format(username)
    try:
        async with session.get(url, headers=HEADERS, timeout=10) as response:
            if site_info["error_type"] == "status":
                if response.status == 200:
                    return {"name": site_name, "url": url, "found": True}
                else:
                    return {"name": site_name, "url": url, "found": False}
            elif site_info["error_type"] == "text":
                content = await response.text()
                if response.status == 200 and not re.search(site_info["error_text"], content, re.IGNORECASE):
                    return {"name": site_name, "url": url, "found": True}
                else:
                    return {"name": site_name, "url": url, "found": False}
    except Exception as e:
        return {"name": site_name, "url": url, "found": None, "error": str(e)}

async def main():
    print(ASCII_BANNER)
    
    username = input(f"{Fore.WHITE}Sorgulanacak kullanıcı adını girin: {Fore.CYAN}").strip()
    
    if not username:
        print(f"{Fore.RED}[!] Geçersiz kullanıcı adı.")
        return

    print(f"\n{Fore.YELLOW}[*] Tarama başlatılıyor: {username}...\n")
    
    found_results = []
    
    async with aiohttp.ClientSession() as session:
        tasks = []
        for site_name, site_info in SITES.items():
            tasks.append(check_site(session, site_name, site_info, username))
        
        results = await asyncio.gather(*tasks)
        
        for res in results:
            if res["found"] is True:
                print(f"{Fore.GREEN}[+] BULUNDU: {res['name']} - {res['url']}")
                found_results.append(res['url'])
            elif res["found"] is False:
                print(f"{Fore.RED}[-] Bulunamadı: {res['name']}")
            else:
                print(f"{Fore.YELLOW}[!] Hata: {res['name']} ({res['error']})")
    
    # Save results
    if found_results:
        filename = f"results_{username}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"OSINT Hunter Results for: {username}\n")
            f.write("-" * 30 + "\n")
            for url in found_results:
                f.write(f"{url}\n")
        print(f"\n{Fore.CYAN}[*] Tarama bitti. {len(found_results)} sonuç {filename} dosyasına kaydedildi.")
    else:
        print(f"\n{Fore.RED}[!] Hiçbir hesap bulunamadı.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}[!] Tarama kullanıcı tarafından durduruldu.")
        sys.exit(0)
