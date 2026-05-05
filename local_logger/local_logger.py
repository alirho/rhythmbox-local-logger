import os
from gi.repository import GObject, RB, Peas
from datetime import datetime

class LocalLoggerPlugin(GObject.Object, Peas.Activatable):
    object = GObject.property(type=GObject.Object)

    def do_activate(self):
        shell = self.object
        self.player = shell.props.shell_player
        
        # استفاده از سیگنال تغییر وضعیت پخش (برای تشخیص شروع، توقف و تغییر زمان)
        self.handler_id = self.player.connect("playing-song-changed", self.on_playing_song_changed)
        self.elapsed_id = self.player.connect("elapsed-changed", self.on_elapsed_changed)
        
        self.log_file = os.path.expanduser("~/music_history.csv")
        self.current_entry = None
        self.has_logged_current = False

    def do_deactivate(self):
        self.player.disconnect(self.handler_id)
        self.player.disconnect(self.elapsed_id)

    def on_playing_song_changed(self, player, entry):
        # وقتی آهنگ تغییر می‌کند، وضعیت لاگ را ریست می‌کنیم
        self.current_entry = entry
        self.has_logged_current = False

    def on_elapsed_changed(self, player, elapsed):
        # اگر آهنگ تمام شده یا لاگ شده، کاری انجام نده
        if not self.current_entry or self.has_logged_current:
            return

        # گرفتن طول کل آهنگ (به ثانیه)
        duration = self.current_entry.get_ulong(RB.RhythmDBPropType.DURATION)
        
        # اگر بیش از ۵۰ درصد آهنگ پخش شده باشد
        if duration > 0 and elapsed >= (duration / 2):
            self.log_song(self.current_entry)
            self.has_logged_current = True

    def log_song(self, entry):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        artist = entry.get_string(RB.RhythmDBPropType.ARTIST)
        title = entry.get_string(RB.RhythmDBPropType.TITLE)
        album = entry.get_string(RB.RhythmDBPropType.ALBUM)
        year = entry.get_ulong(RB.RhythmDBPropType.YEAR)
        track = entry.get_ulong(RB.RhythmDBPropType.TRACK_NUMBER)
        rating = entry.get_double(RB.RhythmDBPropType.RATING)

        year_str = str(year) if year > 0 else ""
        track_str = str(track) if track > 0 else ""
        rating_str = str(int(rating))

        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(f'"{now}","{artist}","{title}","{album}","{year_str}","{track_str}","{rating_str}"\n')
        except Exception as e:
            print(f"Local Logger Error: {e}")