import time

# Replace these lines with the actual lyrics if you have permission
lyrics = [
    "Line 1 of the song...",
    "Line 2 of the song...",
    "Line 3 of the song...",
    "Line 4 of the song...",
    "Line 5 of the song...",
    # Add more lines as needed
]

def play_song(lyrics, delay=2):
    print("🎵 Now playing: 'Kaun Tujhe Yun Pyaar Karega' 🎵\n")
    for line in lyrics:
        print(line)
        time.sleep(delay)
    print("\n🎶 End of song 🎶")

play_song(lyrics)