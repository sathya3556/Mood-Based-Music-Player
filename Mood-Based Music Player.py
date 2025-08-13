import os
import random
import webbrowser

# 🎶 Configure your music folders here
MUSIC_LIBRARY = {
    "happy": r"C:\Music\Happy",
    "sad": r"C:\Music\Sad",
    "energetic": r"C:\Music\Energetic",
    "chill": r"C:\Music\Chill"
}

def play_random_song(mood):
    folder = MUSIC_LIBRARY.get(mood.lower())
    
    if not folder:
        print("⚠ Mood not found in the library.")
        return
    
    if not os.path.exists(folder):
        print(f"⚠ Folder {folder} does not exist.")
        return
    
    songs = [f for f in os.listdir(folder) if f.endswith(('.mp3', '.wav'))]
    
    if not songs:
        print("⚠ No songs found in this mood folder.")
        return
    
    song = random.choice(songs)
    song_path = os.path.join(folder, song)
    print(f"🎵 Now playing: {song}")
    
    # Opens in default music player
    webbrowser.open(song_path)

def main():
    print("=== 🎧 Mood-Based Music Player ===")
    print(f"Available moods: {', '.join(MUSIC_LIBRARY.keys())}")
    
    while True:
        mood = input("\nEnter your mood (or 'exit' to quit): ")
        if mood.lower() == "exit":
            print("Goodbye! 🎶")
            break
        play_random_song(mood)

if __name__ == "__main__":
    main()
