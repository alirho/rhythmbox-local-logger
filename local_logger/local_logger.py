import os
from gi.repository import GObject, RB, Peas
from datetime import datetime

class LocalLoggerPlugin(GObject.Object, Peas.Activatable):
    object = GObject.property(type=GObject.Object)

    def do_activate(self):
        shell = self.object
        self.player = shell.props.shell_player
        self.handler_id = self.player.connect("playing-song-changed", self.on_playing_song_changed)
        self.log_file = os.path.expanduser("~/music_history.csv")
        
        if not os.path.exists(self.log_file):
            with open(self.log_file, "w", encoding="utf-8") as f:
                f.write("Timestamp,Artist,Title,Album,Year,Track,Rating\n")

    def do_deactivate(self):
        if self.handler_id:
            self.player.disconnect(self.handler_id)

    def on_playing_song_changed(self, player, entry):
        if entry is None:
            return
        
        # استخراج داده‌ها
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        artist = entry.get_string(RB.RhythmDBPropType.ARTIST)
        title = entry.get_string(RB.RhythmDBPropType.TITLE)
        album = entry.get_string(RB.RhythmDBPropType.ALBUM)
        
        # مقادیر عددی (Year, Track, Rating)
        # امتیاز در Rhythmbox معمولاً بین 0 تا 5 است
        year = entry.get_ulong(RB.RhythmDBPropType.YEAR)
        track = entry.get_ulong(RB.RhythmDBPropType.TRACK_NUMBER)
        rating = entry.get_double(RB.RhythmDBPropType.RATING)

        # تبدیل مقادیر صفر یا خالی به فرمت مناسب برای CSV
        year_str = str(year) if year > 0 else ""
        track_str = str(track) if track > 0 else ""
        rating_str = str(int(rating)) # تبدیل به عدد صحیح برای نمایش ستاره‌ها (0-5)

        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(f'"{now}","{artist}","{title}","{album}","{year_str}","{track_str}","{rating_str}"\n')
        except Exception as e:
            print(f"Local Logger Error: {e}")