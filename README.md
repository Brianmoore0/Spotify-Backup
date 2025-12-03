# Spotify Backup

A Python utility to backup your Spotify playlists and liked songs to text or JSON files. Includes a file organizer to convert exported data to CSV format for easier analysis.

## Features

- Export all your Spotify playlists
- Export your liked songs
- Export your liked albums
- Multiple output formats (TXT, JSON, CSV)
- Secure OAuth 2.0 authentication with PKCE
- No client secret required
- Automatic pagination handling for large playlists
- Retry logic for reliable API requests

## Files

- `spotify-backup.py` - Main backup utility that exports playlists and liked songs
- `spot_backup_file_organizer.py` - Helper script to convert TXT exports to clean CSV format

## Requirements

- Python 3.6+
- No external dependencies (uses only Python standard library)
- Spotify account

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/Spotify-Backup.git
cd Spotify-Backup
```

2. Make the script executable (optional, Unix/Linux/Mac):
```bash
chmod +x spotify-backup.py
```

## Usage

### Basic Usage

Export your playlists to a text file:
```bash
python spotify-backup.py playlists.txt
```

If you run the script without arguments, it will prompt you for a filename:
```bash
python spotify-backup.py
```

### Command Line Options

```bash
python spotify-backup.py [OPTIONS] [FILE]
```

**Arguments:**
- `FILE` - Output filename (optional, will prompt if not provided)

**Options:**
- `--token OAUTH_TOKEN` - Use a pre-existing Spotify OAuth token (requires `playlist-read-private` permission)
- `--dump {liked,playlists,liked,playlists,playlists,liked}` - Choose what to export (default: playlists)
  - `playlists` - Export only playlists
  - `liked` - Export only liked songs and albums
  - `playlists,liked` or `liked,playlists` - Export both
- `--format {json,txt}` - Output format (default: txt)

### Examples

Export playlists to JSON:
```bash
python spotify-backup.py --format json playlists.json
```

Export liked songs only:
```bash
python spotify-backup.py --dump liked liked-songs.txt
```

Export both playlists and liked songs:
```bash
python spotify-backup.py --dump playlists,liked complete-backup.txt
```

Use a pre-existing OAuth token:
```bash
python spotify-backup.py --token YOUR_TOKEN_HERE playlists.txt
```

### Converting to CSV

After exporting to TXT format, you can convert the file to CSV for easier analysis:

1. Edit `spot_backup_file_organizer.py` to update the file paths (lines 34-35)
2. Run the organizer:
```bash
python spot_backup_file_organizer.py
```

The CSV output will have columns: Playlist, Song Title, Artist(s), Album, Spotify URI, Release Date

## Authentication

The script uses OAuth 2.0 with PKCE (Proof Key for Code Exchange) for secure authentication:

1. When you run the script, it will open a browser window
2. Log in to your Spotify account
3. Authorize the application
4. The browser will automatically close and the export will begin

The authorization server runs locally on `http://127.0.0.1:43019` and only accepts the redirect from Spotify's authorization flow.

## Output Formats

### TXT Format

Tab-separated values with the following structure:
```
Playlists:

Playlist Name
Song Title    Artist(s)    Album    Spotify URI    Release Date

Liked Albums:

Album Name    Artist(s)    -    Spotify URI    Release Date
```

### JSON Format

Structured JSON with complete playlist and album data:
```json
{
  "playlists": [...],
  "albums": [...]
}
```

### CSV Format (after conversion)

Clean CSV format with headers:
```
Playlist,Song Title,Artist(s),Album,Spotify URI,Release Date
```

## Technical Details

- Uses Spotify Web API v1
- Implements automatic pagination for playlists with more than 100 tracks
- Retry mechanism (3 attempts) for failed API requests
- Progress logging for large exports
- Handles null/deleted tracks gracefully

## Privacy & Security

- Your credentials are never stored
- OAuth token is only kept in memory during script execution
- Local server only runs during authentication and shuts down immediately after
- No data is sent anywhere except to Spotify's official API

## Troubleshooting

**Browser doesn't open automatically:**
Click the URL displayed in the terminal output.

**"No authorization code" error:**
Make sure you're clicking "Agree" on the Spotify authorization page.

**Script hangs while loading:**
Check your internet connection. The script will retry failed requests automatically.

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.