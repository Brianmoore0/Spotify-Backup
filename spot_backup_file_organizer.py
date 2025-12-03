import csv

def organize_playlist_data(input_file_path, output_file_path):
    """
    Organizes playlist data from a text file into a CSV file.

    Args:
        input_file_path (str): The path to the input text file.
        output_file_path (str): The path to the output CSV file.
    """
    with open(input_file_path, 'r', encoding='utf-8') as infile, \
         open(output_file_path, 'w', newline='', encoding='utf-8') as outfile:

        csv_writer = csv.writer(outfile)
        csv_writer.writerow(['Playlist', 'Song Title', 'Artist(s)', 'Album', 'Spotify URI', 'Release Date'])

        current_playlist = None
        for line in infile:
            line = line.strip()
            if not line:
                continue

            if '\t' in line and 'spotify:track:' in line:
                if current_playlist:
                    parts = line.split('\t')
                    if len(parts) == 5:
                        song_title, artists, album, spotify_uri, release_date = parts
                        csv_writer.writerow([current_playlist, song_title, artists, album, spotify_uri, release_date])
            else:
                # Assuming lines without tabs are playlist titles
                current_playlist = line
gilgi
if __name__ == "__main__":
    organize_playlist_data('BM-Python\SpotifyBackup\spot_backup_8_14_25.txt', 'clean_spot_backup_8_14_25.csv')
    print("Successfully created playlists.csv")