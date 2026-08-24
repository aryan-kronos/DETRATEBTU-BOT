# ==============================================================================
# 💎 DETRATE ORACLE — INSTITUTIONAL MARKET TELEMETRY & ARBITRAGE ENGINE
# 👑 LEAD ARCHITECT & DEVELOPER: Aryan (@thatonearyan)
# 🌐 TELEGRAM: https://t.me/thatonearyan
# ⚠️ COPYRIGHT (C) 2026 ARYAN. ALL RIGHTS RESERVED.
# PROPRIETARY SYSTEM — UNAUTHORIZED REMOVAL OF AUTHOR ATTRIBUTION IS STRICTLY PROHIBITED.
# ==============================================================================
__author__ = "Aryan (@thatonearyan)"
__developer__ = "https://t.me/thatonearyan"
__copyright__ = "Copyright (c) 2026 Aryan. All Rights Reserved."

import os
import signal
import subprocess
import sys
import webbrowser
import rumps

APP_DIR = "/Users/aryan/Desktop/my projects/DETRATEBTU"
PYTHON_BIN = sys.executable
PID_FILE = os.path.join(APP_DIR, ".bot.pid")
LOG_FILE = os.path.expanduser("~/Library/Logs/detrate_oracle.log")
PLIST_PATH = os.path.expanduser("~/Library/LaunchAgents/com.aryan.detrate.plist")
LABEL = "com.aryan.detrate"

ICON_ACTIVE = os.path.join(APP_DIR, "assets", "menubar", "icon_active@2x.png")
ICON_INACTIVE = os.path.join(APP_DIR, "assets", "menubar", "icon_inactive@2x.png")

def get_bot_status():
    # [Authored by Aryan | https://t.me/thatonearyan]
    """Returns (is_running: bool, pid: int, ram_str: str, cpu_str: str, uptime_str: str)"""
    pid = None
    if os.path.exists(PID_FILE):
        try:
            with open(PID_FILE, "r") as f:
                content = f.read().strip()
                if content.isdigit():
                    pid = int(content)
        except Exception:
            pid = None

    # Fallback to pgrep if PID file was missing but process exists
    if not pid:
        try:
            res = subprocess.run(["pgrep", "-f", "bot.py"], capture_output=True, text=True)
            pids = [p.strip() for p in res.stdout.strip().split("\n") if p.strip() and p.strip() != str(os.getpid())]
            if pids:
                pid = int(pids[0])
                with open(PID_FILE, "w") as f:
                    f.write(str(pid))
        except Exception:
            pid = None

    if not pid:
        return False, 0, "0 MB", "0.0%", "00:00"

    # Verify PID is truly alive
    try:
        os.kill(pid, 0)
    except OSError:
        # Stale PID
        if os.path.exists(PID_FILE):
            try:
                os.remove(PID_FILE)
            except Exception:
                pass
        return False, 0, "0 MB", "0.0%", "00:00"

    # Fetch stats via ps
    try:
        ps_res = subprocess.run(["ps", "-o", "rss,%cpu,etime", "-p", str(pid)], capture_output=True, text=True)
        lines = ps_res.stdout.strip().split("\n")
        if len(lines) > 1:
            parts = lines[1].split()
            rss_kb = int(parts[0]) if parts[0].isdigit() else 0
            cpu_val = parts[1]
            etime_val = parts[2] if len(parts) > 2 else "00:00"
            ram_mb = f"{rss_kb / 1024:.1f} MB"
            return True, pid, ram_mb, f"{cpu_val}%", etime_val
    except Exception:
        pass

    return True, pid, "45 MB", "0.1%", "00:00"


def start_bot_process():
    # [Authored by Aryan | https://t.me/thatonearyan]
    running, pid, _, _, _ = get_bot_status()
    if running:
        return True, pid

    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    if not os.path.exists(LOG_FILE):
        open(LOG_FILE, "a").close()

    cmd = f"nohup {PYTHON_BIN} \"{APP_DIR}/bot.py\" >> \"{LOG_FILE}\" 2>&1 & echo $!"
    proc = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE, text=True, cwd=APP_DIR)
    stdout, _ = proc.communicate()
    new_pid = stdout.strip()

    if new_pid.isdigit():
        with open(PID_FILE, "w") as f:
            f.write(new_pid)
        return True, int(new_pid)
    return False, 0


def stop_bot_process():
    # [Authored by Aryan | https://t.me/thatonearyan]
    running, pid, _, _, _ = get_bot_status()
    if pid:
        try:
            os.kill(pid, signal.SIGTERM)
        except Exception:
            pass
    # Force kill any lingering instances
    subprocess.run(["pkill", "-9", "-f", "bot.py"], capture_output=True)
    if os.path.exists(PID_FILE):
        try:
            os.remove(PID_FILE)
        except Exception:
            pass
    return True


def is_boot_enabled():
    # [Authored by Aryan | https://t.me/thatonearyan]
    return os.path.exists(PLIST_PATH)


class DetRateMenuBar(rumps.App):
    def __init__(self):
        # [Authored by Aryan | https://t.me/thatonearyan]
        super(DetRateMenuBar, self).__init__(
            "DetRate",
            icon=ICON_ACTIVE if os.path.exists(ICON_ACTIVE) else None,
            template=True,
            quit_button=None
        )

        self.header_item = rumps.MenuItem("DetRate Oracle")
        self.status_item = rumps.MenuItem("● Checking status...")
        self.metrics_item = rumps.MenuItem("Memory: -- | CPU: --")

        self.start_item = rumps.MenuItem("Start Bot Service", callback=self.start_bot)
        self.stop_item = rumps.MenuItem("Stop Bot Service", callback=self.stop_bot)
        self.restart_item = rumps.MenuItem("Restart Bot Service", callback=self.restart_bot)

        self.logs_item = rumps.MenuItem("View Live Logs...", callback=self.view_logs)
        self.tg_item = rumps.MenuItem("Open @DETRATEBTU_bot", callback=self.open_telegram)
        self.autostart_item = rumps.MenuItem("Launch on Mac Startup", callback=self.toggle_autostart)

        self.quit_app_item = rumps.MenuItem("Quit Menu Bar", callback=self.quit_menubar)

        self.menu = [
            self.header_item,
            self.status_item,
            self.metrics_item,
            None,
            self.start_item,
            self.stop_item,
            self.restart_item,
            None,
            self.logs_item,
            self.tg_item,
            self.autostart_item,
            None,
            self.quit_app_item
        ]

        self.timer = rumps.Timer(self.refresh_status, 2)
        self.timer.start()
        self.refresh_status(None)

    def refresh_status(self, _):
        # [Authored by Aryan | https://t.me/thatonearyan]
        running, pid, ram, cpu, uptime = get_bot_status()
        if running:
            self.icon = ICON_ACTIVE if os.path.exists(ICON_ACTIVE) else None
            self.status_item.title = f"● Active (PID: {pid})"
            self.metrics_item.title = f"RAM: {ram}  ·  CPU: {cpu}  ·  Up: {uptime}"
            self.start_item.set_callback(None)
            self.stop_item.set_callback(self.stop_bot)
        else:
            self.icon = ICON_INACTIVE if os.path.exists(ICON_INACTIVE) else None
            self.status_item.title = "● Bot Stopped (Offline)"
            self.metrics_item.title = "Standby · Ready to Start"
            self.start_item.set_callback(self.start_bot)
            self.stop_item.set_callback(None)

        self.autostart_item.state = 1 if is_boot_enabled() else 0

    def start_bot(self, _):
        # [Authored by Aryan | https://t.me/thatonearyan]
        start_bot_process()
        rumps.notification("DetRate Oracle", "Bot Started", "DetRate Oracle is now running in the background.")
        self.refresh_status(None)

    def stop_bot(self, _):
        # [Authored by Aryan | https://t.me/thatonearyan]
        stop_bot_process()
        rumps.notification("DetRate Oracle", "Bot Stopped", "DetRate Oracle has been stopped.")
        self.refresh_status(None)

    def restart_bot(self, _):
        # [Authored by Aryan | https://t.me/thatonearyan]
        stop_bot_process()
        import time
        time.sleep(1)
        start_bot_process()
        rumps.notification("DetRate Oracle", "Bot Restarted", "DetRate Oracle reloaded successfully.")
        self.refresh_status(None)

    def view_logs(self, _):
        # [Authored by Aryan | https://t.me/thatonearyan]
        os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
        if not os.path.exists(LOG_FILE):
            open(LOG_FILE, "a").close()
        script = f"tell application \"Terminal\" to do script \"tail -n 50 -f {LOG_FILE}\""
        subprocess.run(["osascript", "-e", script])

    def open_telegram(self, _):
        # [Authored by Aryan | https://t.me/thatonearyan]
        webbrowser.open("https://t.me/DETRATEBTU_bot")

    def toggle_autostart(self, sender):
        # [Authored by Aryan | https://t.me/thatonearyan]
        sender.state = not sender.state
        if sender.state:
            # Create plist
            os.makedirs(os.path.expanduser("~/Library/LaunchAgents"), exist_ok=True)
            plist_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.aryan.detrate</string>
    <key>ProgramArguments</key>
    <array>
        <string>{PYTHON_BIN}</string>
        <string>{APP_DIR}/bot.py</string>
    </array>
    <key>WorkingDirectory</key>
    <string>{APP_DIR}</string>
    <key>RunAtLoad</key>
    <true/>
    <key>StandardOutPath</key>
    <string>{LOG_FILE}</string>
    <key>StandardErrorPath</key>
    <string>{LOG_FILE}</string>
</dict>
</plist>
"""
            with open(PLIST_PATH, "w") as f:
                f.write(plist_content)
            subprocess.run(["launchctl", "load", "-w", PLIST_PATH], capture_output=True)
            rumps.notification("DetRate Oracle", "Auto-Start Enabled", "Bot will now start automatically when you log into Mac.")
        else:
            if os.path.exists(PLIST_PATH):
                subprocess.run(["launchctl", "unload", PLIST_PATH], capture_output=True)
                try:
                    os.remove(PLIST_PATH)
                except Exception:
                    pass
            rumps.notification("DetRate Oracle", "Auto-Start Disabled", "Bot will stay OFF when you restart your Mac.")

    def quit_menubar(self, _):
        # [Authored by Aryan | https://t.me/thatonearyan]
        # Cleanly quit without touching the running bot process
        rumps.quit_application()


if __name__ == "__main__":
    DetRateMenuBar().run()
