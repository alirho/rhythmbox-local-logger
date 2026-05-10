import os
import csv
import json
from gi.repository import GObject, RB, Peas
from datetime import datetime

class LocalLoggerPlugin(GObject.Object, Peas.Activatable):
    object = GObject.property(type=GObject.Object)

    def do_activate(self):
        shell = self.object
        self.player = shell.props.shell_player
        
        # بارگذاری تنظیمات
        self.load_config()
        
        self.handler_id = self.player.connect("playing-song-changed", self.on_playing_song_changed)
        self.elapsed_id = self.player.connect("elapsed-changed", self.on_elapsed_changed)
        
        self.current_entry = None
        self.has_logged_current = False

    def load_config(self):
        # پیدا کردن مسیر پوشه افزونه برای خواندن فایل JSON
        plugin_dir = os.path.dirname(os.path.realpath(__file__))
        config_path = os.path.join(plugin_dir, "config.json")
        
        # مقادیر پیش‌فرض
        self.config = {
            "log_file_path": "~/music_history.csv",
            "playback_threshold_percent": 50
        }

        if os.path.exists(config_path):
            try:
                with open(config_path, "r") as f:
                    user_config = json.load(f)
                    self.config.update(user_config)
            except Exception as e:
                print(f"Local Logger: Error loading config, using defaults. {e}")

        # اعتبارسنجی مقادیر تنظیمات
        threshold = self.config.get("playback_threshold_percent", 50)
        if not isinstance(threshold, (int, float)) or threshold < 0 or threshold > 100:
            print(f"Local Logger: Invalid threshold value ({threshold}), using default (50).")
            self.config["playback_threshold_percent"] = 50

        # آماده‌سازی مسیر فایل لاگ
        self.log_file = os.path.expanduser(self.config["log_file_path"])

        # بررسی: log_file_path نباید یک دایرکتوری باشد
        if os.path.isdir(self.log_file):
            print(f"Local Logger: '{self.log_file}' is a directory, using default log file.")
            self.log_file = os.path.expanduser("~/music_history.csv")

        # ساخت دایرکتوری فایل لاگ اگر وجود ندارد
        log_dir = os.path.dirname(self.log_file)
        if log_dir:
            os.makedirs(log_dir, exist_ok=True)

    def do_deactivate(self):
        if hasattr(self, "player"):
            if hasattr(self, "handler_id"):
                self.player.disconnect(self.handler_id)
            if hasattr(self, "elapsed_id"):
                self.player.disconnect(self.elapsed_id)

    def on_playing_song_changed(self, player, entry):
        self.current_entry = entry
        self.has_logged_current = False

    def on_elapsed_changed(self, player, elapsed):
        if not self.current_entry or self.has_logged_current:
            return

        duration = self.current_entry.get_ulong(RB.RhythmDBPropType.DURATION)
        
        # استفاده از درصد تنظیم شده در فایل JSON
        threshold = (self.config["playback_threshold_percent"] / 100)
        
        if duration > 0 and elapsed >= (duration * threshold):
            self.log_song(self.current_entry)
            self.has_logged_current = True

    def log_song(self, entry):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        artist = entry.get_string(RB.RhythmDBPropType.ARTIST) or ""
        title = entry.get_string(RB.RhythmDBPropType.TITLE) or ""
        album = entry.get_string(RB.RhythmDBPropType.ALBUM) or ""
        year = entry.get_ulong(RB.RhythmDBPropType.YEAR) or 0
        track = entry.get_ulong(RB.RhythmDBPropType.TRACK_NUMBER) or 0
        rating = entry.get_double(RB.RhythmDBPropType.RATING) or 0.0

        header = ["Timestamp", "Artist", "Title", "Album", "Year", "Track", "Rating"]

        try:
            file_exists = os.path.exists(self.log_file)
            with open(self.log_file, "a", encoding="utf-8", newline="") as f:
                writer = csv.writer(f, quoting=csv.QUOTE_ALL)
                if not file_exists:
                    writer.writerow(header)
                writer.writerow([now, artist, title, album, year, track, round(rating)])
        except Exception as e:
            print(f"Local Logger Error: {e}")