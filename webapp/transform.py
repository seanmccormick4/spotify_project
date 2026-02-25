"""
Transform Spotify export data into our database schema.
This version operates without user accounts - all data is global.
"""

import json
import pandas as pd
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Dict, Tuple
from webapp.models import Artist, Song, PlayLog, MonthlyReport
from datetime import datetime, timedelta


class SpotifyDataTransformer:
    """
    Transforms Spotify JSON export data into our normalized database schema.
    
    This version clears ALL play logs before importing, ensuring no duplicate plays.
    All data is stored globally without user association.
    """
    
    def __init__(self, db_session: Session):
        self.db = db_session
        
    def process_upload(self, json_file_paths: List[str]) -> Dict:
        """
        Main pipeline to process Spotify export files.
        
        WARNING: This will clear the PlayLog table before importing new data!
        """
        print("Processing Spotify data...")
        
        # Step 1: Parse all JSON files
        print("Step 1: Parsing JSON files...")
        streaming_df = self.parse_streaming_history(json_file_paths)
        print(f"  Found {len(streaming_df)} play records")
        
        # Step 2: Clear existing data
        print("\nStep 2: Clearing existing data...")
        deleted_count = self.clear_play_logs()
        deleted_genres = self.clear_song_genres()
        deleted_monthly_reports = self.clear_monthly_reports()
        deleted_song_albums = self.clear_song_albums()
        deleted_song_artists = self.clear_song_artists()
        deleted_album_artists = self.clear_album_artists()
        deleted_songs = self.clear_songs()
        deleted_albums = self.clear_albums()
        deleted_artists = self.clear_artists()
        print(f"  ✓ Deleted {deleted_count} existing play log records")
        print(f"  ✓ Deleted {deleted_genres} existing song genre records")
        print(f"  ✓ Deleted {deleted_monthly_reports} existing monthly report records")
        print(f"  ✓ Deleted {deleted_song_albums} existing song-album relationship records")
        print(f"  ✓ Deleted {deleted_album_artists} existing album-artist relationship records")
        print(f"  ✓ Deleted {deleted_albums} existing album records")
        print(f"  ✓ Deleted {deleted_song_artists} existing song-artist relationship records")
        print(f"  ✓ Deleted {deleted_songs} existing song records")
        print(f"  ✓ Deleted {deleted_artists} existing artist records")
        
        print("\nStep 3: Extracting unique entities...")
        unique_tracks = self.extract_unique_tracks(streaming_df)
        print(f"  Found {len(unique_tracks)} unique tracks")
        
        # Step 4: Process artists FIRST
        print("\nStep 4: Processing artists...")
        artist_mapping = self.process_artists(unique_tracks)
        print(f"  Processed {len(artist_mapping)} artists")
        
        # Step 5: Process albums SECOND (needs artists)
        print("\nStep 5: Processing albums...")
        album_mapping = self.process_albums(unique_tracks, artist_mapping)
        print(f"  Processed {len(album_mapping)} albums")
        
        # Step 6: Process songs THIRD (needs both artists and albums)
        print("\nStep 6: Processing songs...")
        song_mapping = self.process_songs(unique_tracks, artist_mapping, album_mapping)
        print(f"  Processed {len(song_mapping)} songs")
        
        # Step 7: Insert play logs
        print("\nStep 7: Creating play logs...")
        plays_inserted = self.insert_play_logs(streaming_df, song_mapping)
        print(f"  Inserted {plays_inserted} play records")

        # Step 8: Add entities to tables
        print("\nStep 8: Adding artists to the table...")
        self.add_artists_to_table(artist_mapping)
        print("  ✓ Artists added to the table")

        print("\nStep 9: Adding albums to the table...")
        self.add_albums_to_table(album_mapping)
        print("  ✓ Albums added to the table")

        print("\nStep 10: Adding songs to the table...")
        self.add_songs_to_table(song_mapping)
        print("  ✓ Songs added to the table")

        # Step 11: Generate monthly report
        print("\nStep 11: Generating monthly report...")
        self.generate_monthly_report()
        print("  ✓ Monthly report generated")

        # Step 12: Populate song genres
        print("\nStep 12: Populating song genres...")
        self.populate_song_genres()
        print("  ✓ Song genres populated")
        
        print("\n✓ Processing complete!")
        
        return {
            'total_plays': len(streaming_df),
            'unique_artists': len(artist_mapping),
            'unique_albums': len(album_mapping),
            'unique_songs': len(song_mapping),
            'plays_inserted': plays_inserted,
            'plays_deleted': deleted_count
        }

    def clear_song_genres(self) -> int:
        """Clear ALL existing song genre records."""
        from webapp.models import SongGenre
        count = self.db.query(SongGenre).count()
        self.db.query(SongGenre).delete()
        self.db.commit()
        return count
    
    def clear_monthly_reports(self) -> int:
        """Clear ALL existing monthly report records."""
        count = self.db.query(MonthlyReport).count()
        self.db.query(MonthlyReport).delete()
        self.db.commit()
        return count

    def clear_play_logs(self) -> int:
        """Clear ALL existing play log records."""
        count = self.db.query(PlayLog).count()
        self.db.query(PlayLog).delete()
        self.db.commit()
        return count
    
    def clear_songs(self) -> int:
        """Clear ALL existing song records."""
        count = self.db.query(Song).count()
        self.db.query(Song).delete()
        self.db.commit()
        return count
    
    def clear_artists(self) -> int:
        """Clear ALL existing artist records."""
        count = self.db.query(Artist).count()
        self.db.query(Artist).delete()
        self.db.commit()
        return count
    
    def clear_albums(self) -> int:
        """Clear ALL existing album records."""
        from webapp.models import Album
        count = self.db.query(Album).count()
        self.db.query(Album).delete()
        self.db.commit()
        return count
    
    def clear_album_artists(self) -> int:
        """Clear ALL existing album-artist relationship records."""
        from webapp.models import AlbumArtist
        count = self.db.query(AlbumArtist).count()
        self.db.query(AlbumArtist).delete()
        self.db.commit()
        return count
    
    def clear_song_albums(self) -> int:
        """Clear ALL existing song-album relationship records."""
        from webapp.models import SongAlbum
        count = self.db.query(SongAlbum).count()
        self.db.query(SongAlbum).delete()
        self.db.commit()
        return count
    
    def clear_song_artists(self) -> int:
        """Clear ALL existing song-artist relationship records."""
        from webapp.models import SongArtist
        count = self.db.query(SongArtist).count()
        self.db.query(SongArtist).delete()
        self.db.commit()
        return count
    
    def parse_streaming_history(self, file_paths: List[str]) -> pd.DataFrame:
        """Parse Spotify JSON files into a pandas DataFrame."""
        all_streams = []
        
        for file_path in file_paths:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    all_streams.extend(data)
            except Exception as e:
                print(f"  Warning: Could not parse {file_path}: {e}")
                continue
        
        if not all_streams:
            raise ValueError("No valid streaming data found in uploaded files")
        
        df = pd.DataFrame(all_streams)
        
        # Standardize column names
        column_mapping = {
            'ts': 'played_at',
            'endTime': 'played_at',
            'master_metadata_album_artist_name': 'artist_name',
            'artistName': 'artist_name',
            'master_metadata_track_name': 'track_name',
            'trackName': 'track_name',
            'ms_played': 'ms_played',
            'msPlayed': 'ms_played',
            'master_metadata_album_album_name': 'album_name'
        }
        
        for old_name, new_name in column_mapping.items():
            if old_name in df.columns:
                df = df.rename(columns={old_name: new_name})
        
        # Ensure required columns exist
        required_cols = ['played_at', 'artist_name', 'track_name', 'ms_played']
        missing = [col for col in required_cols if col not in df.columns]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")
        
        # Clean up data
        df['played_at'] = pd.to_datetime(df['played_at'])
        df['ms_played'] = pd.to_numeric(df['ms_played'], errors='coerce')
        df = df.dropna(subset=['artist_name', 'track_name'])
        
        # Filter out non-music content
        if 'episode_name' in df.columns:
            df = df[df['episode_name'].isna()]
        if 'audiobook_title' in df.columns:
            df = df[df['audiobook_title'].isna()]
        
        return df
    
    def extract_unique_tracks(self, streaming_df: pd.DataFrame) -> List[Dict]:
        """Extract unique (track, artist, album) combinations."""
        cols_to_use = ['track_name', 'artist_name']
        if 'album_name' in streaming_df.columns:
            cols_to_use.append('album_name')
        
        unique = streaming_df[cols_to_use].drop_duplicates()
        
        tracks = []
        for _, row in unique.iterrows():
            track_dict = {
                'track_name': row['track_name'].strip(),
                'artist_name': row['artist_name'].strip()
            }
            if 'album_name' in row and pd.notna(row['album_name']):
                track_dict['album_name'] = row['album_name'].strip()
            tracks.append(track_dict)
        
        return tracks
    
    def process_artists(self, unique_tracks: List[Dict]) -> Dict[str, int]:
        """Insert new artists and return mapping of artist_name -> artistID."""
        artist_mapping = {}
        unique_artists = list(set(track['artist_name'] for track in unique_tracks))
        
        max_id = self.db.query(func.max(Artist.artistID)).scalar() or 0
        next_id = max_id + 1
        
        for artist_name in unique_artists:
            existing = self.db.query(Artist).filter(
                func.lower(Artist.name) == func.lower(artist_name)
            ).first()
            
            if existing:
                artist_mapping[artist_name] = existing.artistID
            else:
                new_artist = Artist(
                    artistID=next_id,
                    name=artist_name,
                    origin="Unknown"
                )
                self.db.add(new_artist)
                artist_mapping[artist_name] = next_id
                next_id += 1
        
        self.db.commit()
        return artist_mapping
    
    def add_artists_to_table(self, artist_mapping: Dict[str, int]) -> None:
        """Add artists from the mapping to the artist table."""
        for artist_name, artist_id in artist_mapping.items():
            existing = self.db.query(Artist).filter(
                Artist.artistID == artist_id
            ).first()
            
            if not existing:
                artist = Artist(
                    artistID=artist_id,
                    name=artist_name,
                    origin="Unknown"
                )
                self.db.add(artist)
        
        self.db.commit()
    
    def process_songs(self, unique_tracks: List[Dict], 
                   artist_mapping: Dict[str, int],
                   album_mapping: Dict[Tuple[str, str], int]) -> Dict[Tuple[str, str], int]:
        """Insert new songs and create relationships."""
        from webapp.models import Song, SongArtist, SongAlbum
        
        song_mapping = {}
        max_id = self.db.query(func.max(Song.songID)).scalar() or 0
        next_id = max_id + 1
        
        for track in unique_tracks:
            track_name = track['track_name']
            artist_name = track['artist_name']
            album_name = track.get('album_name')
            key = (track_name, artist_name)
            
            artist_id = artist_mapping[artist_name]
            existing = self.db.query(Song).join(SongArtist).filter(
                func.lower(Song.title) == func.lower(track_name),
                SongArtist.artistID == artist_id
            ).first()
            
            if existing:
                song_mapping[key] = existing.songID
                
                if album_name:
                    album_key = (album_name.strip(), artist_name)
                    album_id = album_mapping.get(album_key)
                    
                    if album_id:
                        existing_song_album = self.db.query(SongAlbum).filter(
                            SongAlbum.songID == existing.songID,
                            SongAlbum.albumID == album_id
                        ).first()
                        
                        if not existing_song_album:
                            song_album = SongAlbum(
                                songID=existing.songID,
                                albumID=album_id
                            )
                            self.db.add(song_album)
            else:
                new_song = Song(
                    songID=next_id,
                    title=track_name,
                    duration=None
                )
                self.db.add(new_song)
                self.db.flush()
                
                song_artist = SongArtist(
                    songID=next_id,
                    artistID=artist_id,
                    role="Primary Artist",
                    credit_order=1
                )
                self.db.add(song_artist)
                
                if album_name:
                    album_key = (album_name.strip(), artist_name)
                    album_id = album_mapping.get(album_key)
                    
                    if album_id:
                        song_album = SongAlbum(
                            songID=next_id,
                            albumID=album_id
                        )
                        self.db.add(song_album)
                
                song_mapping[key] = next_id
                next_id += 1
        
        self.db.commit()
        return song_mapping
    
    def add_songs_to_table(self, song_mapping: Dict[Tuple[str, str], int]) -> None:
        """Add songs from the mapping to the song table."""
        for (track_name, _), song_id in song_mapping.items():
            existing = self.db.query(Song).filter(
                Song.songID == song_id
            ).first()
            
            if not existing:
                song = Song(
                    songID=song_id,
                    title=track_name,
                    duration=None
                )
                self.db.add(song)
        self.db.commit()
    
    def process_albums(self, unique_tracks: List[Dict], 
                       artist_mapping: Dict[str, int]) -> Dict[Tuple[str, str], int]:
        """Insert new albums and create relationships."""        
        from webapp.models import Album, AlbumArtist
        
        album_mapping = {}
        max_id = self.db.query(func.max(Album.albumID)).scalar() or 0
        next_id = max_id + 1
        
        for track in unique_tracks:
            album_name = track.get('album_name')
            artist_name = track['artist_name']
            
            if not album_name:
                continue
            
            key = (album_name.strip(), artist_name.strip())
            artist_id = artist_mapping[artist_name]
            
            existing = self.db.query(Album).join(AlbumArtist).filter(
                func.lower(Album.title) == func.lower(album_name),
                AlbumArtist.artistID == artist_id
            ).first()
            
            if existing:
                album_mapping[key] = existing.albumID
            else:
                new_album = Album(
                    albumID=next_id,
                    title=album_name.strip(),
                    release_year=None
                )
                self.db.add(new_album)
                self.db.flush()
                
                album_artist = AlbumArtist(
                    albumID=next_id,
                    artistID=artist_id,
                    role="Primary Artist"
                )
                self.db.add(album_artist)
                
                album_mapping[key] = next_id
                next_id += 1
        
        self.db.commit()
        return album_mapping
    
    def add_albums_to_table(self, album_mapping: Dict[Tuple[str, str], int]) -> None:
        """Add albums from the mapping to the album table."""
        from webapp.models import Album
        
        for (album_name, _), album_id in album_mapping.items():
            existing = self.db.query(Album).filter(
                Album.albumID == album_id
            ).first()
            
            if not existing:
                album = Album(
                    albumID=album_id,
                    title=album_name,
                    release_year=None
                )
                self.db.add(album)
        self.db.commit()

    def insert_play_logs(self, streaming_df: pd.DataFrame,
                          song_mapping: Dict[Tuple[str, str], int]) -> int:
        """Insert play log records (no user association)."""
        plays_inserted = 0
        
        for _, row in streaming_df.iterrows():
            # Skip very short plays (likely skips)
            if row['ms_played'] < 30000:
                continue
            
            key = (row['track_name'].strip(), row['artist_name'].strip())
            song_id = song_mapping.get(key)
            
            if not song_id:
                continue
            
            # Check if this play already exists
            existing_play = self.db.query(PlayLog).filter(
                PlayLog.songID == song_id,
                PlayLog.timestamp == row['played_at']
            ).first()
            
            if existing_play:
                continue
            
            device = row.get('platform', 'Unknown')
            if pd.notna(device):
                device = device.capitalize()
            else:
                device = 'Unknown'
            
            play_log = PlayLog(
                songID=song_id,
                timestamp=row['played_at'],
                device=device,
                play_duration=int(row['ms_played'] / 1000)
            )
            self.db.add(play_log)
            plays_inserted += 1
        
        self.db.commit()
        return plays_inserted
    
    def generate_monthly_report(self) -> None:
        """Generate global monthly reports based on play logs."""
        from webapp.models import SongArtist, SongAlbum
        
        plays = self.db.query(PlayLog).all()
        
        if not plays:
            return
        
        # Group plays by month
        monthly_data = {}
        for play in plays:
            month_key = play.timestamp.strftime('%Y-%m')
            if month_key not in monthly_data:
                monthly_data[month_key] = []
            monthly_data[month_key].append(play)
        
        # Generate reports for each month
        for month_key, month_plays in monthly_data.items():
            year, month = map(int, month_key.split('-'))
            month_start = datetime(year, month, 1)
            if month == 12:
                month_end = datetime(year + 1, 1, 1) - timedelta(days=1)
            else:
                month_end = datetime(year, month + 1, 1) - timedelta(days=1)
            
            # Aggregate by song, artist, and album
            song_stats = {}
            artist_stats = {}
            album_stats = {}
            
            for play in month_plays:
                song_id = play.songID
                
                if song_id not in song_stats:
                    song_stats[song_id] = {'plays': 0, 'duration': 0}
                song_stats[song_id]['plays'] += 1
                song_stats[song_id]['duration'] += play.play_duration
                
                song_artist = self.db.query(SongArtist).filter(
                    SongArtist.songID == song_id
                ).first()
                
                if song_artist:
                    artist_id = song_artist.artistID
                    if artist_id not in artist_stats:
                        artist_stats[artist_id] = {'plays': 0, 'duration': 0}
                    artist_stats[artist_id]['plays'] += 1
                    artist_stats[artist_id]['duration'] += play.play_duration
                
                song_album = self.db.query(SongAlbum).filter(
                    SongAlbum.songID == song_id
                ).first()
                
                if song_album:
                    album_id = song_album.albumID
                    if album_id not in album_stats:
                        album_stats[album_id] = {'plays': 0, 'duration': 0}
                    album_stats[album_id]['plays'] += 1
                    album_stats[album_id]['duration'] += play.play_duration
            
            # Get top 5 for each category
            top_songs = sorted(song_stats.items(), 
                             key=lambda x: x[1]['plays'], 
                             reverse=True)[:5]
            
            top_artists = sorted(artist_stats.items(), 
                               key=lambda x: x[1]['plays'], 
                               reverse=True)[:5]
            
            top_albums = sorted(album_stats.items(), 
                              key=lambda x: x[1]['plays'], 
                              reverse=True)[:5]
            
            max_entries = max(len(top_songs), len(top_artists), len(top_albums))
            
            for i in range(max_entries):
                max_report_id = self.db.query(func.max(MonthlyReport.reportID)).scalar() or 0
                next_report_id = max_report_id + 1
                
                # Song data
                song_id = None
                song_rank = None
                song_plays = None
                song_minutes = None
                if i < len(top_songs):
                    song_id, song_data = top_songs[i]
                    song_rank = i + 1
                    song_plays = song_data['plays']
                    song_minutes = int(song_data['duration'] / 60)
                
                # Artist data
                artist_id = None
                artist_rank = None
                artist_plays = None
                artist_minutes = None
                if i < len(top_artists):
                    artist_id, artist_data = top_artists[i]
                    artist_rank = i + 1
                    artist_plays = artist_data['plays']
                    artist_minutes = int(artist_data['duration'] / 60)
                
                # Album data
                album_id = None
                album_rank = None
                album_plays = None
                album_minutes = None
                if i < len(top_albums):
                    album_id, album_data = top_albums[i]
                    album_rank = i + 1
                    album_plays = album_data['plays']
                    album_minutes = int(album_data['duration'] / 60)
                
                report = MonthlyReport(
                    reportID=next_report_id,
                    month_start=month_start,
                    month_end=month_end,
                    song_id=song_id,
                    song_rank=song_rank,
                    song_plays=song_plays,
                    song_minutes=song_minutes,
                    artist_id=artist_id,
                    artist_rank=artist_rank,
                    artist_plays=artist_plays,
                    artist_minutes=artist_minutes,
                    album_id=album_id,
                    album_rank=album_rank,
                    album_plays=album_plays,
                    album_minutes=album_minutes
                )
                self.db.add(report)
        
        self.db.commit()

    def populate_song_genres(self) -> None:
        """Populate the SongGenre table with random genre data."""
        from webapp.models import SongGenre
        import random
        
        genres = [
            'Pop', 'Rock', 'Hip Hop', 'R&B', 'Electronic', 
            'Country', 'Jazz', 'Classical', 'Indie', 'Alternative',
            'Folk', 'Blues', 'Reggae', 'Metal', 'Punk',
            'Soul', 'Funk', 'Dance', 'Latin', 'K-Pop'
        ]
        
        songs = self.db.query(Song).all()
        
        for song in songs:
            existing_genres = self.db.query(SongGenre).filter(
                SongGenre.songID == song.songID
            ).count()
            
            if existing_genres > 0:
                continue
            
            num_genres = random.randint(1, 3)
            selected_genres = random.sample(genres, num_genres)
            
            for genre in selected_genres:
                song_genre = SongGenre(
                    songID=song.songID,
                    genre=genre
                )
                self.db.add(song_genre)
        
        self.db.commit()

    @staticmethod
    def validate_spotify_file(file_path: str) -> bool:
        """Validate that a file is a valid Spotify export JSON."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
            if not isinstance(data, list) or len(data) == 0:
                return False
            
            first_item = data[0]
            new_format_fields = ['ts', 'master_metadata_album_artist_name', 
                                'master_metadata_track_name', 'ms_played']
            old_format_fields = ['endTime', 'artistName', 'trackName', 'msPlayed']
            
            has_new_format = all(field in first_item for field in new_format_fields)
            has_old_format = all(field in first_item for field in old_format_fields)
            
            return has_new_format or has_old_format
            
        except Exception:
            return False