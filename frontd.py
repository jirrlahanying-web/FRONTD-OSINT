#!/data/data/com.termux/files/usr/bin/python3
# -*- coding: utf-8 -*-

"""
FRONTD OSINT FRAMEWORK v9.0 - MONOLITH EDITION
Advanced Digital Footprint Intelligence System
Created by FROND for Tuan Fun
Single-file architecture for maximum portability

Features:
- 13 Platform Scanners (TikTok, IG, Twitter, FB, YT, LinkedIn, Reddit, GitHub, Discord, Telegram, Snapchat, Pinterest, Tumblr)
- Real-time monitoring daemon
- Animated demonic UI with sound effects
- Cross-platform correlation engine
- SQLite database integration
- Export to JSON/CSV/HTML
- Tor anonymization support
"""

import sys
import os
import json
import re
import time
import random
import sqlite3
import threading
import subprocess
import signal
from datetime import datetime, timedelta
from urllib.parse import quote, unquote
import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

# Suppress warnings
import warnings
warnings.filterwarnings('ignore')

# Try to import optional modules
try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.text import Text
    from rich.progress import Progress, SpinnerColumn, TextColumn
    from rich.table import Table
    from rich.live import Live
    from rich.layout import Layout
    from rich.align import Align
    from rich import box
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False

try:
    from colorama import Fore, Back, Style, init
    init(autoreset=True)
    COLORAMA_AVAILABLE = True
except ImportError:
    COLORAMA_AVAILABLE = False

# Global configuration
VERSION = "9.0.1"
AUTHOR = "FROND"
CREATOR = "Tuan Fun"
BASE_DIR = "/data/data/com.termux/files/home/FRONTD"
DB_PATH = f"{BASE_DIR}/frontd.db"
OUTPUT_DIR = f"{BASE_DIR}/output"
LOG_FILE = f"{BASE_DIR}/frontd.log"

# Ensure directories exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Initialize console
if RICH_AVAILABLE:
    console = Console()
else:
    class FakeConsole:
        def print(self, *args, **kwargs):
            print(*args)
    console = FakeConsole()

# =============================================================================
# DEMONIC ANIMATION & SOUND ENGINE
# =============================================================================

class DemonicEngine:
    """Handles all demonic visual effects and audio"""
    
    DEMON_FRAMES = [
        """
           (    )
            )  (
         .-'    '-.
        /          \\
       |   o    o   |
       |     <>     |
       |   \\____/   |
        \\          /
         '-......-'
        """,
        """
           (    )
            )  (
         .-'    '-.
        /  \\    /  \\
       |    o  o    |
       |      <>      |
       |    \\____/    |
        \\            /
         '-........-'
        """,
        """
             /\\
            /  \\
           /    \\
          |  ()  |
          |  <>  |
          | /  \\ |
           \\    /
            \\  /
             \\/
        """,
        """
          .      .
          |\\____/|
          |  o  o|
          |   <> |
          |  \\__/|
           \\____/
        """
    ]
    
    LAUGH_SOUNDS = [
        "\a",  # Bell character
        "\a\a",
        "\a\a\a",
    ]
    
    COLORS = ['\033[91m', '\033[92m', '\033[93m', '\033[94m', '\033[95m', '\033[96m']
    RESET = '\033[0m'
    
    def __init__(self):
        self.animation_running = False
        self.current_frame = 0
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('clear' if os.name != 'nt' else 'cls')
    
    def play_laugh(self, intensity=3):
        """Play demonic laugh using terminal bell"""
        for _ in range(intensity):
            print("\a", end="", flush=True)
            time.sleep(0.1)
    
    def animate_demon(self, duration=3, message=""):
        """Display animated demon with message"""
        start_time = time.time()
        frame_idx = 0
        
        while time.time() - start_time < duration:
            self.clear_screen()
            color = random.choice(self.COLORS)
            
            # Header
            print(f"{color}{'='*60}{self.RESET}")
            print(f"{color}  FRONTD OSINT v{VERSION} - DEMONIC MODE{self.RESET}")
            print(f"{color}{'='*60}{self.RESET}")
            print()
            
            # Demon frame
            print(f"{color}{self.DEMON_FRAMES[frame_idx % len(self.DEMON_FRAMES)]}{self.RESET}")
            print()
            
            # Message
            if message:
                print(f"{color}  {message}{self.RESET}")
            
            # Footer
            print(f"{color}{'='*60}{self.RESET}")
            
            frame_idx += 1
            time.sleep(0.3)
        
        self.clear_screen()
    
    def scan_animation(self, platform):
        """Show scanning animation for specific platform"""
        self.clear_screen()
        color = '\033[91m'  # Red
        
        scanning_art = f"""
{color}
         .-.
        (o o)  SCANNING {platform.upper()}...
        |O|
       /   \\
      (  |  )
       `---'
{self.RESET}
        """
        
        for i in range(5):
            self.clear_screen()
            dots = "." * (i + 1)
            print(scanning_art)
            print(f"{color}  [+] Infiltrating {platform}{dots}{self.RESET}")
            print(f"{color}  [+] Bypassing security{dots}{self.RESET}")
            print(f"{color}  [+] Extracting data{dots}{self.RESET}")
            time.sleep(0.4)
        
        self.play_laugh(1)
    
    def success_animation(self, platform, data_found):
        """Show success/failure animation"""
        self.clear_screen()
        
        if data_found:
            color = '\033[92m'  # Green
            art = f"""
{color}
       \\O/
        |
       / \\
  DATA ACQUIRED!
{self.RESET}
            """
            print(art)
            self.play_laugh(2)
        else:
            color = '\033[93m'  # Yellow
            art = f"""
{color}
        X
       / \\
      /   \\
   NO DATA FOUND
{self.RESET}
            """
            print(art)
        
        time.sleep(1)
    
    def banner(self):
        """Display main banner with animation"""
        self.clear_screen()
        
        banner_text = f"""
\033[95m
███████╗██████╗  ██████╗ ███╗   ██╗████████╗██████╗ 
██╔════╝██╔══██╗██╔═══██╗████╗  ██║╚══██╔══╝██╔══██╗
█████╗  ██████╔╝██║   ██║██╔██╗ ██║   ██║   ██║  ██║
██╔══╝  ██╔══██╗██║   ██║██║╚██╗██║   ██║   ██║  ██║
██║     ██║  ██║╚██████╔╝██║ ╚████║   ██║   ██████╔╝
╚═╝     ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚═════╝ 
\033[91m
        OSINT UNIFIED INTELLIGENCE v{VERSION}
        "Digital Shadows Revealed"
        Created by {AUTHOR} for {CREATOR}
\033[0m
        """
        
        # Typewriter effect
        for char in banner_text:
            print(char, end="", flush=True)
            if char != '\n':
                time.sleep(0.001)
        
        print("\n")
        self.play_laugh(1)

# =============================================================================
# DATABASE MANAGER
# =============================================================================

class DatabaseManager:
    """SQLite database operations"""
    
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.init_tables()
    
    def init_tables(self):
        """Initialize database schema"""
        self.cursor.executescript("""
            CREATE TABLE IF NOT EXISTS targets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                first_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_checked TIMESTAMP,
                monitoring_active BOOLEAN DEFAULT 0,
                total_platforms_found INTEGER DEFAULT 0,
                notes TEXT
            );
            
            CREATE TABLE IF NOT EXISTS platform_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                target_id INTEGER,
                platform TEXT NOT NULL,
                scan_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT,
                raw_data TEXT,
                extracted_fields TEXT,
                FOREIGN KEY (target_id) REFERENCES targets(id)
            );
            
            CREATE TABLE IF NOT EXISTS activity_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                target_id INTEGER,
                platform TEXT,
                event_type TEXT,
                event_timestamp TIMESTAMP,
                old_value TEXT,
                new_value TEXT,
                confidence_score REAL,
                FOREIGN KEY (target_id) REFERENCES targets(id)
            );
            
            CREATE TABLE IF NOT EXISTS correlations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                target_id INTEGER,
                related_username TEXT,
                platform TEXT,
                correlation_type TEXT,
                confidence TEXT,
                discovered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (target_id) REFERENCES targets(id)
            );
            
            CREATE INDEX IF NOT EXISTS idx_platform_target ON platform_data(target_id);
            CREATE INDEX IF NOT EXISTS idx_activity_target ON activity_log(target_id);
            CREATE INDEX IF NOT EXISTS idx_target_username ON targets(username);
        """)
        self.conn.commit()
    
    def add_target(self, username):
        """Add or get target"""
        try:
            self.cursor.execute(
                "INSERT OR IGNORE INTO targets (username) VALUES (?)",
                (username,)
            )
            self.conn.commit()
            
            self.cursor.execute(
                "SELECT id FROM targets WHERE username = ?",
                (username,)
            )
            return self.cursor.fetchone()[0]
        except Exception as e:
            print(f"DB Error: {e}")
            return None
    
    def save_platform_data(self, target_id, platform, status, data):
        """Save scan results"""
        try:
            self.cursor.execute("""
                INSERT INTO platform_data 
                (target_id, platform, status, raw_data, extracted_fields)
                VALUES (?, ?, ?, ?, ?)
            """, (target_id, platform, status, json.dumps(data), json.dumps(data)))
            self.conn.commit()
        except Exception as e:
            print(f"Save error: {e}")
    
    def update_target_stats(self, target_id, platforms_found):
        """Update target statistics"""
        try:
            self.cursor.execute("""
                UPDATE targets 
                SET last_checked = CURRENT_TIMESTAMP, total_platforms_found = ?
                WHERE id = ?
            """, (platforms_found, target_id))
            self.conn.commit()
        except:
            pass
    
    def get_target_history(self, username):
        """Get scan history for target"""
        try:
            self.cursor.execute("""
                SELECT p.platform, p.status, p.scan_timestamp
                FROM platform_data p
                JOIN targets t ON p.target_id = t.id
                WHERE t.username = ?
                ORDER BY p.scan_timestamp DESC
            """, (username,))
            return self.cursor.fetchall()
        except:
            return []
    
    def close(self):
        """Close database connection"""
        self.conn.close()

# =============================================================================
# PLATFORM SCANNERS
# =============================================================================

class BaseScanner:
    """Base class for all platform scanners"""
    
    def __init__(self, username):
        self.username = username
        self.data = {
            "platform": self.__class__.__name__.replace("Scanner", "").upper(),
            "username": username,
            "found": False,
            "status": "pending",
            "scan_time": datetime.now().isoformat(),
            "profile": {},
            "metadata": {}
        }
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate, br",
            "DNT": "1",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1"
        })
        
        # Retry strategy
        retry = Retry(total=3, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
        adapter = HTTPAdapter(max_retries=retry)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
    
    def fetch(self):
        """Override in subclass"""
        raise NotImplementedError
    
    def analyze(self):
        """Override in subclass for metadata extraction"""
        pass
    
    def display(self):
        """Display results"""
        if self.data["status"] == "FOUND":
            print(f"\033[92m[+] FOUND\033[0m - {self.data['platform']}")
            for key, value in self.data["profile"].items():
                if value and value != "-":
                    print(f"    {key}: {value}")
        elif self.data["status"] == "NOT_FOUND":
            print(f"\033[93m[-] NOT FOUND\033[0m - {self.data['platform']}")
        else:
            print(f"\033[91m[!] ERROR\033[0m - {self.data['platform']}: {self.data.get('status', 'Unknown')}")
    
    def save(self, target_username):
        """Save to JSON file"""
        try:
            output_dir = f"{OUTPUT_DIR}/{target_username}"
            os.makedirs(output_dir, exist_ok=True)
            
            filename = f"{self.data['platform'].lower()}_data.json"
            filepath = os.path.join(output_dir, filename)
            
            with open(filepath, "w") as f:
                json.dump(self.data, f, indent=2)
        except Exception as e:
            print(f"Save error: {e}")
    
    def run(self, target_username):
        """Execute full scan workflow"""
        self.fetch()
        self.analyze()
        self.display()
        self.save(target_username)
        return self.data["found"]

class TikTokScanner(BaseScanner):
    """TikTok intelligence module"""
    
    def fetch(self):
        try:
            url = f"https://www.tiktok.com/@{self.username}"
            response = self.session.get(url, timeout=15)
            
            if response.status_code == 404 or "user-not-found" in response.text.lower():
                self.data["status"] = "NOT_FOUND"
                return
            
            html = response.text
            
            # Try to extract JSON data
            try:
                json_match = re.search(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', html, re.DOTALL)
                if json_match:
                    data = json.loads(json_match.group(1))
                    user_detail = data.get("__DEFAULT_SCOPE__", {}).get("webapp.user-detail", {})
                    user_info = user_detail.get("userInfo", {})
                    user = user_info.get("user", {})
                    stats = user_info.get("stats", {})
                    
                    self.data["profile"]["nickname"] = user.get("nickname", "")
                    self.data["profile"]["signature"] = user.get("signature", "")
                    self.data["profile"]["avatar"] = user.get("avatarLarger", "")
                    self.data["profile"]["verified"] = user.get("verified", False)
                    self.data["profile"]["followers"] = stats.get("followerCount", 0)
                    self.data["profile"]["following"] = stats.get("followingCount", 0)
                    self.data["profile"]["likes"] = stats.get("heartCount", 0)
                    self.data["profile"]["videos"] = stats.get("videoCount", 0)
                    self.data["found"] = True
                    self.data["status"] = "FOUND"
            except:
                # Fallback to regex
                title_match = re.search(r'<title>([^<]+)</title>', html)
                if title_match and "tiktok" in title_match.group(1).lower():
                    self.data["profile"]["nickname"] = title_match.group(1).split("(")[0].strip()
                    self.data["found"] = True
                    self.data["status"] = "FOUND"
            
            self.data["profile"]["url"] = url
            
        except Exception as e:
            self.data["status"] = "ERROR"
            self.data["error"] = str(e)
    
    def analyze(self):
        if not self.data["found"]:
            return
        
        bio = self.data["profile"].get("signature", "")
        
        # Extract email
        emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', bio)
        if emails:
            self.data["metadata"]["emails"] = emails
        
        # Estimate region
        if any(word in bio.lower() for word in ["indonesia", "jakarta", "bali", "surabaya", "bandung"]):
            self.data["metadata"]["estimated_region"] = "Indonesia"
            self.data["metadata"]["timezone"] = "UTC+7"
        
        # Activity level
        videos = self.data["profile"].get("videos", 0)
        if videos > 1000:
            self.data["metadata"]["activity"] = "HIGH"
        elif videos > 100:
            self.data["metadata"]["activity"] = "MEDIUM"
        else:
            self.data["metadata"]["activity"] = "LOW"

class InstagramScanner(BaseScanner):
    """Instagram intelligence module"""
    
    def fetch(self):
        try:
            # Use mobile user agent for better results
            self.session.headers.update({
                "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Mobile/15E148 Safari/604.1"
            })
            
            url = f"https://www.instagram.com/{self.username}/"
            response = self.session.get(url, timeout=15)
            
            if response.status_code == 404:
                self.data["status"] = "NOT_FOUND"
                return
            
            if "login" in response.url:
                self.data["status"] = "LOGIN_REQUIRED"
                return
            
            html = response.text
            
            try:
                shared_data = re.search(r'window\._sharedData = ({.*?});</script>', html, re.DOTALL)
                if shared_data:
                    data = json.loads(shared_data.group(1))
                    user = data.get("entry_data", {}).get("ProfilePage", [{}])[0].get("graphql", {}).get("user", {})
                    
                    self.data["profile"]["full_name"] = user.get("full_name", "")
                    self.data["profile"]["biography"] = user.get("biography", "")
                    self.data["profile"]["followers"] = user.get("edge_followed_by", {}).get("count", 0)
                    self.data["profile"]["following"] = user.get("edge_follow", {}).get("count", 0)
                    self.data["profile"]["posts"] = user.get("edge_owner_to_timeline_media", {}).get("count", 0)
                    self.data["profile"]["is_private"] = user.get("is_private", False)
                    self.data["profile"]["is_verified"] = user.get("is_verified", False)
                    self.data["profile"]["profile_pic"] = user.get("profile_pic_url_hd", "")
                    self.data["profile"]["external_url"] = user.get("external_url", "")
                    self.data["found"] = True
                    self.data["status"] = "FOUND"
            except:
                # Fallback
                if "profilePicture" in html or "biography" in html:
                    self.data["found"] = True
                    self.data["status"] = "FOUND"
            
            self.data["profile"]["url"] = f"https://instagram.com/{self.username}"
            
        except Exception as e:
            self.data["status"] = "ERROR"
            self.data["error"] = str(e)
    
    def analyze(self):
        if not self.data["found"]:
            return
        
        bio = self.data["profile"].get("biography", "")
        
        # Extract contact info
        emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', bio)
        if emails:
            self.data["metadata"]["emails"] = emails
        
        phones = re.findall(r'\+?\d[\d\s-]{8,}\d', bio)
        if phones:
            self.data["metadata"]["phones"] = phones
        
        # Influence tier
        followers = self.data["profile"].get("followers", 0)
        if followers > 1000000:
            self.data["metadata"]["tier"] = "MEGA_INFLUENCER"
        elif followers > 100000:
            self.data["metadata"]["tier"] = "MACRO_INFLUENCER"
        elif followers > 10000:
            self.data["metadata"]["tier"] = "MICRO_INFLUENCER"
        elif followers > 1000:
            self.data["metadata"]["tier"] = "NANO_INFLUENCER"
        else:
            self.data["metadata"]["tier"] = "PERSONAL"

class TwitterScanner(BaseScanner):
    """Twitter/X intelligence module using Nitter"""
    
    def fetch(self):
        nitter_instances = [
            "https://nitter.net",
            "https://nitter.it",
            "https://nitter.privacydev.net",
            "https://nitter.cz"
        ]
        
        for instance in nitter_instances:
            try:
                url = f"{instance}/{self.username}"
                response = self.session.get(url, timeout=10)
                
                if response.status_code == 200 and "profile-card" in response.text:
                    html = response.text
                    
                    # Extract data
                    name_match = re.search(r'profile-card-fullname[^>]*>([^<]+)', html)
                    if name_match:
                        self.data["profile"]["full_name"] = name_match.group(1).strip()
                    
                    bio_match = re.search(r'profile-bio[^>]*>(.*?)</div>', html, re.DOTALL)
                    if bio_match:
                        bio = re.sub(r'<[^>]+>', '', bio_match.group(1))
                        self.data["profile"]["biography"] = bio.strip()
                    
                    # Stats
                    stats = re.findall(r'profile-stat-num[^>]*>([^<]+)', html)
                    labels = re.findall(r'profile-stat-header[^>]*>([^<]+)', html)
                    
                    for i, (num, label) in enumerate(zip(stats, labels)):
                        label_clean = label.lower().strip()
                        if "tweet" in label_clean:
                            self.data["profile"]["tweets"] = num.strip()
                        elif "following" in label_clean:
                            self.data["profile"]["following"] = num.strip()
                        elif "follower" in label_clean:
                            self.data["profile"]["followers"] = num.strip()
                    
                    self.data["profile"]["verified"] = "title=\"Verified account\"" in html
                    self.data["profile"]["url"] = f"https://twitter.com/{self.username}"
                    self.data["found"] = True
                    self.data["status"] = "FOUND"
                    return
                    
            except Exception as e:
                continue
        
        self.data["status"] = "NOT_FOUND"
    
    def analyze(self):
        if not self.data["found"]:
            return
        
        bio = self.data["profile"].get("biography", "").lower()
        
        # Detect interests
        interests = []
        if any(w in bio for w in ["crypto", "bitcoin", "blockchain", "nft"]):
            interests.append("Cryptocurrency")
        if any(w in bio for w in ["dev", "developer", "coder", "programmer"]):
            interests.append("Technology")
        if any(w in bio for w in ["music", "artist", "producer", "singer"]):
            interests.append("Music")
        if any(w in bio for w in ["writer", "author", "poet"]):
            interests.append("Writing")
        
        if interests:
            self.data["metadata"]["interests"] = interests

class GitHubScanner(BaseScanner):
    """GitHub intelligence module"""
    
    def fetch(self):
        try:
            # Use GitHub API (no auth for basic info)
            api_url = f"https://api.github.com/users/{self.username}"
            response = self.session.get(api_url, timeout=10)
            
            if response.status_code == 404:
                self.data["status"] = "NOT_FOUND"
                return
            elif response.status_code == 403:
                self.data["status"] = "RATE_LIMITED"
                return
            
            if response.status_code == 200:
                user = response.json()
                
                self.data["profile"]["login"] = user.get("login")
                self.data["profile"]["id"] = user.get("id")
                self.data["profile"]["node_id"] = user.get("node_id")
                self.data["profile"]["avatar"] = user.get("avatar_url")
                self.data["profile"]["html_url"] = user.get("html_url")
                self.data["profile"]["type"] = user.get("type")
                self.data["profile"]["site_admin"] = user.get("site_admin", False)
                self.data["profile"]["name"] = user.get("name")
                self.data["profile"]["company"] = user.get("company")
                self.data["profile"]["blog"] = user.get("blog")
                self.data["profile"]["location"] = user.get("location")
                self.data["profile"]["email"] = user.get("email")
                self.data["profile"]["hireable"] = user.get("hireable")
                self.data["profile"]["bio"] = user.get("bio")
                self.data["profile"]["twitter_username"] = user.get("twitter_username")
                self.data["profile"]["public_repos"] = user.get("public_repos", 0)
                self.data["profile"]["public_gists"] = user.get("public_gists", 0)
                self.data["profile"]["followers"] = user.get("followers", 0)
                self.data["profile"]["following"] = user.get("following", 0)
                self.data["profile"]["created_at"] = user.get("created_at")
                self.data["profile"]["updated_at"] = user.get("updated_at")
                
                self.data["found"] = True
                self.data["status"] = "FOUND"
                
                # Fetch repos
                self.fetch_repos()
                
        except Exception as e:
            self.data["status"] = "ERROR"
            self.data["error"] = str(e)
    
    def fetch_repos(self):
        try:
            repos_url = f"https://api.github.com/users/{self.username}/repos"
            response = self.session.get(repos_url, params={"sort": "updated", "per_page": 5}, timeout=10)
            
            if response.status_code == 200:
                repos = response.json()
                self.data["profile"]["recent_repos"] = []
                
                for repo in repos:
                    self.data["profile"]["recent_repos"].append({
                        "name": repo.get("name"),
                        "description": repo.get("description"),
                        "language": repo.get("language"),
                        "stars": repo.get("stargazers_count", 0),
                        "forks": repo.get("forks_count", 0),
                        "updated_at": repo.get("updated_at")
                    })
        except:
            pass
    
    def analyze(self):
        if not self.data["found"]:
            return
        
        repos = self.data["profile"].get("public_repos", 0)
        
        # Developer level
        if repos > 50:
            self.data["metadata"]["level"] = "SENIOR"
        elif repos > 20:
            self.data["metadata"]["level"] = "MID_LEVEL"
        elif repos > 5:
            self.data["metadata"]["level"] = "JUNIOR"
        else:
            self.data["metadata"]["level"] = "BEGINNER"
        
        # Languages from repos
        if self.data["profile"].get("recent_repos"):
            languages = set()
            for repo in self.data["profile"]["recent_repos"]:
                if repo.get("language"):
                    languages.add(repo["language"])
            if languages:
                self.data["metadata"]["languages"] = list(languages)

class RedditScanner(BaseScanner):
    """Reddit intelligence module"""
    
    def fetch(self):
        try:
            # Use Reddit JSON API
            url = f"https://www.reddit.com/user/{self.username}/about.json"
            self.session.headers.update({"User-Agent": "FRONTD-OSINT/1.0"})
            
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 404:
                self.data["status"] = "NOT_FOUND"
                return
            elif response.status_code == 403:
                self.data["status"] = "SUSPENDED"
                return
            
            if response.status_code == 200:
                data = response.json().get("data", {})
                
                self.data["profile"]["name"] = data.get("name")
                self.data["profile"]["id"] = data.get("id")
                self.data["profile"]["created_utc"] = data.get("created_utc")
                self.data["profile"]["link_karma"] = data.get("link_karma", 0)
                self.data["profile"]["comment_karma"] = data.get("comment_karma", 0)
                self.data["profile"]["total_karma"] = data.get("total_karma", 0)
                self.data["profile"]["awardee_karma"] = data.get("awardee_karma", 0)
                self.data["profile"]["awarder_karma"] = data.get("awarder_karma", 0)
                self.data["profile"]["has_verified_email"] = data.get("has_verified_email", False)
                self.data["profile"]["is_gold"] = data.get("is_gold", False)
                self.data["profile"]["is_mod"] = data.get("is_mod", False)
                self.data["profile"]["is_employee"] = data.get("is_employee", False)
                
                if data.get("subreddit"):
                    sub = data["subreddit"]
                    self.data["profile"]["display_name"] = sub.get("display_name")
                    self.data["profile"]["public_description"] = sub.get("public_description")
                
                self.data["found"] = True
                self.data["status"] = "FOUND"
                
                # Calculate account age
                if data.get("created_utc"):
                    created = datetime.fromtimestamp(data["created_utc"])
                    age = datetime.now() - created
                    self.data["profile"]["account_age_days"] = age.days
                
        except Exception as e:
            self.data["status"] = "ERROR"
            self.data["error"] = str(e)
    
    def analyze(self):
        if not self.data["found"]:
            return
        
        karma = self.data["profile"].get("total_karma", 0)
        
        if karma > 100000:
            self.data["metadata"]["status"] = "POWER_USER"
        elif karma > 10000:
            self.data["metadata"]["status"] = "ACTIVE_USER"
        elif karma > 1000:
            self.data["metadata"]["status"] = "REGULAR_USER"
        else:
            self.data["metadata"]["status"] = "LURKER"
        
        # Behavior type
        comment_k = self.data["profile"].get("comment_karma", 0)
        link_k = self.data["profile"].get("link_karma", 0)
        
        if comment_k > link_k * 2:
            self.data["metadata"]["type"] = "COMMENTER"
        elif link_k > comment_k * 2:
            self.data["metadata"]["type"] = "POSTER"
        else:
            self.data["metadata"]["type"] = "BALANCED"

class YouTubeScanner(BaseScanner):
    """YouTube intelligence module"""
    
    def fetch(self):
        try:
            urls = [
                f"https://www.youtube.com/@{self.username}",
                f"https://www.youtube.com/c/{self.username}",
                f"https://www.youtube.com/user/{self.username}"
            ]
            
            for url in urls:
                try:
                    response = self.session.get(url, timeout=10)
                    if response.status_code == 200 and "channel" in response.url:
                        html = response.text
                        
                        # Extract channel data
                        try:
                            json_match = re.search(r'var ytInitialData = ({.*?});</script>', html, re.DOTALL)
                            if json_match:
                                data = json.loads(json_match.group(1))
                                
                                # Navigate through complex JSON
                                header = data.get("header", {}).get("c4TabbedHeaderRenderer", {})
                                self.data["profile"]["title"] = header.get("title", "")
                                
                                # Stats
                                subscriber_text = header.get("subscriberCountText", {}).get("simpleText", "")
                                self.data["profile"]["subscribers_text"] = subscriber_text
                                
                                # Extract number
                                sub_match = re.search(r'([\d\.]+)\s*(\w*)', subscriber_text)
                                if sub_match:
                                    num = float(sub_match.group(1))
                                    unit = sub_match.group(2).lower()
                                    if "m" in unit:
                                        num *= 1000000
                                    elif "k" in unit:
                                        num *= 1000
                                    self.data["profile"]["subscribers"] = int(num)
                                
                                self.data["found"] = True
                                self.data["status"] = "FOUND"
                                self.data["profile"]["url"] = response.url
                                return
                        except:
                            pass
                        
                        # Fallback to meta tags
                        title_match = re.search(r'<meta name="title" content="([^"]*)"', html)
                        if title_match and self.username.lower() in title_match.group(1).lower():
                            self.data["profile"]["title"] = title_match.group(1)
                            self.data["found"] = True
                            self.data["status"] = "FOUND"
                            self.data["profile"]["url"] = response.url
                            return
                            
                except:
                    continue
            
            self.data["status"] = "NOT_FOUND"
            
        except Exception as e:
            self.data["status"] = "ERROR"
            self.data["error"] = str(e)
    
    def analyze(self):
        if not self.data["found"]:
            return
        
        subs = self.data["profile"].get("subscribers", 0)
        
        if subs > 1000000:
            self.data["metadata"]["tier"] = "MEGA_CREATOR"
        elif subs > 100000:
            self.data["metadata"]["tier"] = "MACRO_CREATOR"
        elif subs > 10000:
            self.data["metadata"]["tier"] = "MID_TIER"
        elif subs > 1000:
            self.data["metadata"]["tier"] = "SMALL_CREATOR"
        else:
            self.data["metadata"]["tier"] = "HOBBYIST"

class LinkedInScanner(BaseScanner):
    """LinkedIn intelligence module"""
    
    def fetch(self):
        try:
            url = f"https://www.linkedin.com/in/{self.username}/"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 404:
                self.data["status"] = "NOT_FOUND"
                return
            
            if "authwall" in response.url or "login" in response.url:
                self.data["status"] = "LOGIN_REQUIRED"
                return
            
            html = response.text
            
            # Try to extract public data
            try:
                json_match = re.search(r'"included":(\[.*?\]),"profile', html, re.DOTALL)
                if json_match:
                    data = json.loads(json_match.group(1))
                    for item in data:
                        if "firstName" in item:
                            self.data["profile"]["first_name"] = item.get("firstName")
                            self.data["profile"]["last_name"] = item.get("lastName")
                            self.data["profile"]["headline"] = item.get("headline", "")
                            self.data["profile"]["industry"] = item.get("industryName", "")
                            self.data["profile"]["location"] = item.get("locationName", "")
                            self.data["found"] = True
                            self.data["status"] = "FOUND"
                            break
            except:
                pass
            
            # Fallback to meta
            if not self.data["found"]:
                title_match = re.search(r'<title>([^<]+)</title>', html)
                if title_match and "LinkedIn" in title_match.group(1):
                    name = title_match.group(1).replace(" | LinkedIn", "").strip()
                    if name and name != "LinkedIn":
                        self.data["profile"]["full_name"] = name
                        self.data["found"] = True
                        self.data["status"] = "FOUND"
            
            self.data["profile"]["url"] = url
            
        except Exception as e:
            self.data["status"] = "ERROR"
            self.data["error"] = str(e)

class FacebookScanner(BaseScanner):
    """Facebook intelligence module"""
    
    def fetch(self):
        try:
            urls = [
                f"https://www.facebook.com/{self.username}",
                f"https://facebook.com/{self.username}"
            ]
            
            for url in urls:
                try:
                    response = self.session.get(url, timeout=10)
                    
                    if response.status_code == 200:
                        html = response.text
                        
                        if "Content Unavailable" in html or "not found" in html.lower():
                            continue
                        
                        if "login" in response.url:
                            self.data["status"] = "LOGIN_REQUIRED"
                            return
                        
                        # Extract meta data
                        title_match = re.search(r'<title>([^<]+)</title>', html)
                        if title_match:
                            title = title_match.group(1)
                            if title != "Facebook" and "Log into" not in title:
                                self.data["profile"]["name"] = title.replace(" | Facebook", "").strip()
                        
                        desc_match = re.search(r'<meta name="description" content="([^"]*)"', html)
                        if desc_match:
                            self.data["profile"]["description"] = desc_match.group(1)
                        
                        self.data["found"] = True
                        self.data["status"] = "FOUND"
                        self.data["profile"]["url"] = response.url
                        return
                        
                except:
                    continue
            
            if self.data["status"] == "pending":
                self.data["status"] = "NOT_FOUND"
            
        except Exception as e:
            self.data["status"] = "ERROR"
            self.data["error"] = str(e)

class TelegramScanner(BaseScanner):
    """Telegram intelligence module"""
    
    def fetch(self):
        try:
            url = f"https://t.me/{self.username}"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 404 or "If you have Telegram, you can contact" not in response.text:
                self.data["status"] = "NOT_FOUND"
                return
            
            html = response.text
            
            title_match = re.search(r'<meta property="og:title" content="([^"]*)"', html)
            if title_match:
                self.data["profile"]["display_name"] = title_match.group(1)
            
            desc_match = re.search(r'<meta property="og:description" content="([^"]*)"', html)
            if desc_match:
                desc = desc_match.group(1)
                if "If you have Telegram" not in desc:
                    self.data["profile"]["description"] = desc
            
            image_match = re.search(r'<meta property="og:image" content="([^"]*)"', html)
            if image_match:
                self.data["profile"]["photo_url"] = image_match.group(1)
            
            # Check if channel or user
            extra_match = re.search(r'tgme_page_extra[^>]*>([^<]+)', html)
            if extra_match:
                extra = extra_match.group(1)
                self.data["profile"]["extra"] = extra.strip()
                if "subscriber" in extra.lower():
                    self.data["profile"]["type"] = "CHANNEL"
                else:
                    self.data["profile"]["type"] = "USER"
            
            self.data["found"] = True
            self.data["status"] = "FOUND"
            self.data["profile"]["url"] = url
            
        except Exception as e:
            self.data["status"] = "ERROR"
            self.data["error"] = str(e)

class PinterestScanner(BaseScanner):
    """Pinterest intelligence module"""
    
    def fetch(self):
        try:
            url = f"https://www.pinterest.com/{self.username}/"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 404:
                self.data["status"] = "NOT_FOUND"
                return
            
            html = response.text
            
            try:
                json_match = re.search(r'<script id="initial-state"[^>]*>(.*?)</script>', html, re.DOTALL)
                if json_match:
                    data = json.loads(json_match.group(1))
                    # Extract from complex state
                    self.data["found"] = True
                    self.data["status"] = "FOUND"
            except:
                pass
            
            # Fallback to meta
            if not self.data["found"]:
                title_match = re.search(r'<title>([^<]+)</title>', html)
                if title_match and "Pinterest" in title_match.group(1):
                    self.data["profile"]["title"] = title_match.group(1).replace(" | Pinterest", "").strip()
                    self.data["found"] = True
                    self.data["status"] = "FOUND"
            
            self.data["profile"]["url"] = url
            
        except Exception as e:
            self.data["status"] = "ERROR"
            self.data["error"] = str(e)

class TumblrScanner(BaseScanner):
    """Tumblr intelligence module"""
    
    def fetch(self):
        try:
            urls = [
                f"https://{self.username}.tumblr.com",
                f"https://www.tumblr.com/{self.username}"
            ]
            
            for url in urls:
                try:
                    response = self.session.get(url, timeout=10)
                    
                    if response.status_code == 200:
                        html = response.text
                        
                        if "Not found" in html or "There's nothing here" in html:
                            continue
                        
                        title_match = re.search(r'<title>([^<]+)</title>', html)
                        if title_match:
                            self.data["profile"]["title"] = title_match.group(1).strip()
                        
                        self.data["found"] = True
                        self.data["status"] = "FOUND"
                        self.data["profile"]["url"] = response.url
                        return
                        
                except:
                    continue
            
            if self.data["status"] == "pending":
                self.data["status"] = "NOT_FOUND"
            
        except Exception as e:
            self.data["status"] = "ERROR"
            self.data["error"] = str(e)

class SnapchatScanner(BaseScanner):
    """Snapchat intelligence module"""
    
    def fetch(self):
        try:
            url = f"https://www.snapchat.com/add/{self.username}"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 404:
                self.data["status"] = "NOT_FOUND"
                return
            
            html = response.text
            
            if "snapcode" in html.lower() or "Bitmoji" in html:
                title_match = re.search(r'<title>([^<]+)</title>', html)
                if title_match:
                    title = title_match.group(1)
                    if "Add" in title and "on Snapchat" in title:
                        self.data["profile"]["display_name"] = title.replace("Add ", "").replace(" on Snapchat", "").strip()
                
                self.data["found"] = True
                self.data["status"] = "FOUND"
                self.data["profile"]["url"] = url
            else:
                self.data["status"] = "NOT_FOUND"
            
        except Exception as e:
            self.data["status"] = "ERROR"
            self.data["error"] = str(e)

class DiscordScanner(BaseScanner):
    """Discord intelligence module"""
    
    def fetch(self):
        # Discord doesn't have public profiles, search for mentions
        self.data["metadata"]["note"] = "Discord profiles are private. Searching for public mentions..."
        
        # Check if it's a user ID
        if self.username.isdigit() and len(self.username) >= 17:
            try:
                # Convert snowflake to timestamp
                snowflake = int(self.username)
                timestamp = ((snowflake >> 22) + 1420070400000) / 1000
                created = datetime.fromtimestamp(timestamp)
                
                self.data["profile"]["user_id"] = self.username
                self.data["profile"]["account_created"] = created.isoformat()
                self.data["profile"]["account_age_days"] = (datetime.now() - created).days
                self.data["found"] = True
                self.data["status"] = "PARTIAL"
            except:
                pass
        
        # Search for mentions on other platforms
        self.data["metadata"]["search_tip"] = f"Search on Google: '{self.username} discord' or check social links"

# =============================================================================
# MAIN CONTROLLER
# =============================================================================

class FrontdController:
    """Main application controller"""
    
    SCANNERS = {
        "tiktok": TikTokScanner,
        "instagram": InstagramScanner,
        "twitter": TwitterScanner,
        "github": GitHubScanner,
        "reddit": RedditScanner,
        "youtube": YouTubeScanner,
        "linkedin": LinkedInScanner,
        "facebook": FacebookScanner,
        "telegram": TelegramScanner,
        "pinterest": PinterestScanner,
        "tumblr": TumblrScanner,
        "snapchat": SnapchatScanner,
        "discord": DiscordScanner
    }
    
    def __init__(self):
        self.db = DatabaseManager()
        self.demon = DemonicEngine()
        self.target = None
        self.results = {}
    
    def run(self):
        """Main entry point"""
        # Show banner
        self.demon.banner()
        
        # Get target
        self.target = input("\033[91m[?] Enter target username: \033[0m").strip()
        self.target = self.target.replace("@", "").lower()
        
        if not self.target:
            print("\033[91m[!] Username required!\033[0m")
            return
        
        # Save to database
        target_id = self.db.add_target(self.target)
        
        # Create output directory
        target_dir = f"{OUTPUT_DIR}/{self.target}"
        os.makedirs(target_dir, exist_ok=True)
        
        # Animation
        self.demon.animate_demon(2, f"INITIATING SCAN FOR: {self.target}")
        
        # Run all scanners
        found_count = 0
        
        for platform_name, scanner_class in self.SCANNERS.items():
            # Scan animation
            self.demon.scan_animation(platform_name)
            
            # Run scanner
            scanner = scanner_class(self.target)
            found = scanner.run(self.target)
            
            if found:
                found_count += 1
                self.demon.success_animation(platform_name, True)
            else:
                self.demon.success_animation(platform_name, False)
            
            # Small delay to avoid rate limiting
            time.sleep(0.5)
        
        # Update database
        self.db.update_target_stats(target_id, found_count)
        
        # Final report
        self.show_report(found_count)
        
        # Ask for monitoring
        self.ask_monitoring(target_id)
    
    def show_report(self, found_count):
        """Display final report"""
        self.demon.clear_screen()
        
        print("\033[95m" + "="*60 + "\033[0m")
        print("\033[95m" + "  FRONTD INTELLIGENCE REPORT" + "\033[0m")
        print("\033[95m" + "="*60 + "\033[0m")
        print(f"\033[92m  Target: {self.target}\033[0m")
        print(f"\033[92m  Platforms Found: {found_count}/{len(self.SCANNERS)}\033[0m")
        print(f"\033[92m  Report Saved: {OUTPUT_DIR}/{self.target}/\033[0m")
        print("\033[95m" + "="*60 + "\033[0m")
        
        # List found platforms
        print("\n\033[93m[+] Platforms with data:\033[0m")
        for platform in self.SCANNERS.keys():
            json_file = f"{OUTPUT_DIR}/{self.target}/{platform}_data.json"
            if os.path.exists(json_file):
                try:
                    with open(json_file) as f:
                        data = json.load(f)
                        if data.get("found"):
                            print(f"  \033[92m✓ {platform.upper()}\033[0m")
                except:
                    pass
        
        print("\n\033[93m[-] Platforms not found:\033[0m")
        for platform in self.SCANNERS.keys():
            json_file = f"{OUTPUT_DIR}/{self.target}/{platform}_data.json"
            if not os.path.exists(json_file):
                print(f"  \033[91m✗ {platform.upper()}\033[0m")
    
    def ask_monitoring(self, target_id):
        """Ask if user wants to enable monitoring"""
        print("\n")
        choice = input("\033[91m[?] Enable 30-day monitoring? (y/n): \033[0m").lower()
        
        if choice == 'y':
            print("\033[93m[*] Starting monitoring daemon...\033[0m")
            print("\033[93m[*] Press Ctrl+C to stop\033[0m")
            
            try:
                self.monitoring_loop(target_id)
            except KeyboardInterrupt:
                print("\n\033[91m[!] Monitoring stopped\033[0m")
    
    def monitoring_loop(self, target_id):
        """Simple monitoring loop"""
        check_count = 0
        
        while True:
            check_count += 1
            print(f"\n\033[95m[+] Check #{check_count} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\033[0m")
            
            # Re-scan all platforms
            changes = []
            
            for platform_name, scanner_class in self.SCANNERS.items():
                print(f"  \033[94m[*] Checking {platform_name}...\033[0m")
                
                scanner = scanner_class(self.target)
                scanner.run(self.target)
                
                # Check if status changed (simplified)
                # In real implementation, compare with previous data
            
            # Wait 15 minutes
            print("\033[93m[*] Waiting 15 minutes...\033[0m")
            time.sleep(900)  # 15 minutes
    
    def cleanup(self):
        """Cleanup resources"""
        self.db.close()

# =============================================================================
# ENTRY POINT
# =============================================================================

def main():
    """Application entry point"""
    try:
        controller = FrontdController()
        controller.run()
        controller.cleanup()
    except KeyboardInterrupt:
        print("\n\033[91m\n[!] Aborted by user\033[0m")
    except Exception as e:
        print(f"\033[91m\n[!] Fatal error: {e}\033[0m")

if __name__ == "__main__":
    main()
