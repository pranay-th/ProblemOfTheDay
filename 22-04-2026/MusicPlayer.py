
class Track:
    def __init__(self,title,artist,duration):
        self.title=title
        self.artist=artist
        minutes,seconds = duration.split(":")
        total_seconds = int(minutes)*60 + int(seconds)
        self.seconds=total_seconds
    
    @property
    def formatted_duration(self):
        mins=self.seconds//60
        secs=self.seconds%60
        return f"{mins}:{secs:02d}"

    def __str__(self):
        return f"{self.title} by {self.artist} [{self.formatted_duration}]"
    

class Playlist:
    def __init__(self,name):
        self.name=name
        self.tracks=[]

    def format_time(self,total_seconds):
        mins = total_seconds // 60
        secs = total_seconds % 60
        return f"{mins}:{secs:02d}"

    def add(self,track):
        if track not in self.tracks:
            self.tracks.append(track)
        else:
            print("Track already present.")
        return
        
    def remove(self,track):
        if track in self.tracks:
            self.tracks.remove(track)
        else:
            print("Track not in playlist.")
        return

    def total_duration(self):
        total_secs=sum(track.seconds for track in self.tracks)
        return self.format_time(total_secs)

    def longest_track(self):
        if not self.tracks:
            print("Playlist is empty.")
            return None
        return max(self.tracks,key=lambda t: t.seconds)
    
    def shortest_track(self):
        if not self.tracks:
            print("Playlist is empty.")
            return None
        return min(self.tracks,key=lambda t:t.seconds)
    
    def average_duration(self):
        if not self.tracks:
            print("Playlist is empty.")
            return "0:00"
        
        total_secs=sum(track.seconds for track in self.tracks)
        avg_secs = total_secs//len(self.tracks)

        return self.format_time(avg_secs)

    def tracks_under(self,seconds):
        title_under=[track.title for track in self.tracks if track.seconds<seconds]
        return title_under
    
    def summary(self):
        print(f"{self.name} | {len(self.tracks)} tracks | Total: {self.total_duration()} | Avg: {self.average_duration()}")

        
    
tracks = [
  Track("Blinding Lights", "The Weeknd",     "3:20"),
  Track("Levitating",      "Dua Lipa",       "3:23"),
  Track("Stay",            "Kid LAROI",      "2:21"),
  Track("Peaches",         "Justin Bieber",  "3:18"),
  Track("Good 4 U",        "Olivia Rodrigo", "2:58"),
]

playlist = Playlist("Evening Vibes")

for t in tracks:
    playlist.add(t)

print(tracks[0])
print(tracks[0].seconds)
print(playlist.total_duration())
print(playlist.longest_track())
print(playlist.shortest_track())
print(playlist.average_duration())
print(playlist.tracks_under(200))
playlist.summary()