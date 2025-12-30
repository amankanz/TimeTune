from bs4 import BeautifulSoup
import requests
import re


# year = input("Which year do you want to travel to?\n"
#              "Type the date in this format YYY-MM-DD: ")
year = "2010-12-30"
# print(year)

billboard_url = "https://www.billboard.com/charts/hot-100/" + year

header = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
}

response = requests.get(url=billboard_url, headers=header)
soup = BeautifulSoup(response.text, "html.parser")
# print(soup.prettify())

# with open("TimeTune.txt", mode="w") as file:
#     file.write(soup.prettify())

songs = [song.get_text().strip() for song in soup.select("li ul li h3")]
# song_artists = [artist.get_text().strip() for artist in soup.select("li ul li span a")]
# song_artists = [
#     " & ".join(a.get_text(strip=True) for a in span.select("a"))
#     for span in soup.select("li ul li span")
#     if span.select("a")
# ]

song_artists = []

# for span in soup.select("li ul li span"):
#     links = span.select("a")
#
#     if links:
#         # Case 1: multiple <a> tags (features, collabs)
#         artist = " & ".join(a.get_text(strip=True) for a in links)
#     else:
#         # Case 2: plain text inside span
#         artist = span.get_text(strip=True)
#
#     if artist:  # remove empty strings
#         song_artists.append(artist)

UNWANTED = {"LW", "PEAK", "WEEKS"}

for span in soup.select("li ul li span"):
    links = span.select("a")

    if links:
        artist = " & ".join(a.get_text(strip=True) for a in links)
    else:
        artist = span.get_text(strip=True)

    # remove numbers
    artist = re.sub(r"\d+", "", artist)

    # remove unwanted words
    artist_words = artist.split()
    artist_words = [w for w in artist_words if w.upper() not in UNWANTED]
    artist = " ".join(artist_words).strip()

    if artist:
        song_artists.append(artist)



print(songs)
print(song_artists)

# with open("TimeTune.txt", mode="w") as file:
#     for song in songs:
#         for artist in song_artists:
#             file.write(f"{songs.index(song)}) {song} by {artist}\n")

# with open("TimeTune.txt", mode="w") as file:
#     for song, artist in zip(songs, song_artists):
#         file.write(f"{songs.index(song)}) {song} by {artist}\n")

with open("TimeTune.txt", mode="w", encoding="utf-8") as file:
    file.write(f"BILLBOARD HOT 100 - {year}\n\n")
    for i, (song, artist) in enumerate(zip(songs, song_artists), start=1):
        file.write(f"{i}. {song} — {artist}\n")
