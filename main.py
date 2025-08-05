import os
import time
import sys

# Set Windows console to UTF-8 codepage (only on Windows)
if os.name == 'nt':
    os.system('chcp 65001 > nul')

# Song data for Mandodari
song = {
    "title": "මන්දෝදරී",
    "lyrics_file": "songs/mandodari.txt"
}

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_lyrics(lyrics_path):
    clear_screen()
    try:
        with open(lyrics_path, "r", encoding="utf-8") as f:
            for line in f:
                print(line.strip())
                time.sleep(2)  # 2 seconds delay between lines
    except FileNotFoundError:
        print("Error: Lyrics file not found at:", lyrics_path)
    except Exception as e:
        print("Error reading lyrics file:", e)

def main():
    print(f"🎵 Now Playing: {song['title']} 🎵\n")
    display_lyrics(song['lyrics_file'])
    print("\n🎶 Song ended.")

if __name__ == "__main__":
    main()
