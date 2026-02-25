from typing import Optional
import datetime

from flask_appbuilder import Model
from sqlalchemy import BigInteger, Column, Date, DateTime, ForeignKeyConstraint, Index, Integer, PrimaryKeyConstraint, Text, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship


# --- TABLES ---

class Album(Model):
    __tablename__ = 'Album'
    __table_args__ = (
        PrimaryKeyConstraint('albumID', name='Album_pkey'),
        {'schema': 'public'},
    )

    albumID: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[Optional[str]] = mapped_column(Text)
    release_year: Mapped[Optional[int]] = mapped_column(Integer)
    album_no: Mapped[Optional[int]] = mapped_column(Integer)
    label: Mapped[Optional[str]] = mapped_column(Text)

    album_artists: Mapped[list['AlbumArtist']] = relationship('AlbumArtist', back_populates='album')
    song_albums: Mapped[list['SongAlbum']] = relationship('SongAlbum', back_populates='album')

    def __str__(self):
        return f"{self.title} ({self.release_year})" if self.release_year else self.title or "Album"


class Artist(Model):
    __tablename__ = 'Artist'
    __table_args__ = (
        PrimaryKeyConstraint('artistID', name='Artist_pkey'),
        {'schema': 'public'},
    )

    artistID: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[Optional[str]] = mapped_column(Text)
    origin: Mapped[Optional[str]] = mapped_column(Text)

    album_artists: Mapped[list['AlbumArtist']] = relationship('AlbumArtist', back_populates='artist')
    artist_genres: Mapped[list['ArtistGenre']] = relationship('ArtistGenre', back_populates='artist')
    popularities: Mapped[list['Popularity']] = relationship('Popularity', back_populates='artist')
    song_artists: Mapped[list['SongArtist']] = relationship('SongArtist', back_populates='artist')

    def __str__(self):
        return self.name or "Artist"


class Song(Model):
    __tablename__ = 'Song'
    __table_args__ = (
        PrimaryKeyConstraint('songID', name='Song_pkey'),
        {'schema': 'public'},
    )

    songID: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[Optional[str]] = mapped_column(Text)
    duration: Mapped[Optional[int]] = mapped_column(Integer)

    play_logs: Mapped[list['PlayLog']] = relationship('PlayLog', back_populates='song')
    song_albums: Mapped[list['SongAlbum']] = relationship('SongAlbum', back_populates='song')
    song_artists: Mapped[list['SongArtist']] = relationship('SongArtist', back_populates='song')
    song_genres: Mapped[list['SongGenre']] = relationship('SongGenre', back_populates='song')

    def __str__(self):
        return self.title or "Song"


# Removed AppUser model


class AlbumArtist(Model):
    __tablename__ = 'AlbumArtist'
    __table_args__ = (
        ForeignKeyConstraint(['albumID'], ['public.Album.albumID'], name='fk_albumartist_album'),
        ForeignKeyConstraint(['artistID'], ['public.Artist.artistID'], name='fk_albumartist_artist'),
        PrimaryKeyConstraint('albumID', 'artistID', name='AlbumArtist_pkey'),
        {'schema': 'public'},
    )

    albumID: Mapped[int] = mapped_column(Integer, primary_key=True)
    artistID: Mapped[int] = mapped_column(Integer, primary_key=True)
    role: Mapped[Optional[str]] = mapped_column(Text)

    album: Mapped['Album'] = relationship('Album', back_populates='album_artists')
    artist: Mapped['Artist'] = relationship('Artist', back_populates='album_artists')

    def __str__(self):
        return f"{self.artist.name if self.artist else self.artistID} - {self.album.title if self.album else self.albumID}"


class ArtistGenre(Model):
    __tablename__ = 'ArtistGenre'
    __table_args__ = (
        ForeignKeyConstraint(['artistID'], ['public.Artist.artistID'], name='fk_artistgenre_artist'),
        PrimaryKeyConstraint('artistID', 'genre', name='ArtistGenre_pkey'),
        {'schema': 'public'},
    )

    artistID: Mapped[int] = mapped_column(Integer, primary_key=True)
    genre: Mapped[str] = mapped_column(Text, primary_key=True)

    artist: Mapped['Artist'] = relationship('Artist', back_populates='artist_genres')

    def __str__(self):
        return f"{self.genre} ({self.artist.name if self.artist else self.artistID})"


class MonthlyReport(Model):
    __tablename__ = 'MonthlyReport'
    __table_args__ = (
        PrimaryKeyConstraint('reportID', name='MonthlyReport_pkey'),
        {'schema': 'public'},
    )

    reportID: Mapped[int] = mapped_column(Integer, primary_key=True)
    month_start: Mapped[Optional[datetime.date]] = mapped_column(Date)
    month_end: Mapped[Optional[datetime.date]] = mapped_column(Date)
    song_id: Mapped[Optional[int]] = mapped_column(Integer)
    song_rank: Mapped[Optional[int]] = mapped_column(Integer)
    song_plays: Mapped[Optional[int]] = mapped_column(Integer)
    song_minutes: Mapped[Optional[int]] = mapped_column(Integer)
    artist_id: Mapped[Optional[int]] = mapped_column(Integer)
    artist_rank: Mapped[Optional[int]] = mapped_column(Integer)
    artist_plays: Mapped[Optional[int]] = mapped_column(Integer)
    artist_minutes: Mapped[Optional[int]] = mapped_column(Integer)
    album_id: Mapped[Optional[int]] = mapped_column(Integer)
    album_rank: Mapped[Optional[int]] = mapped_column(Integer)
    album_plays: Mapped[Optional[int]] = mapped_column(Integer)
    album_minutes: Mapped[Optional[int]] = mapped_column(Integer)

    def __str__(self):
        return f"Report {self.reportID} for {self.month_start.strftime('%B %Y') if self.month_start else 'Unknown'}"


class PlayLog(Model):
    __tablename__ = 'PlayLog'
    __table_args__ = (
        ForeignKeyConstraint(['songID'], ['public.Song.songID'], name='fk_playlog_song'),
        PrimaryKeyConstraint('songID', 'timestamp', name='PlayLog_pkey'),
        {'schema': 'public'},
    )

    songID: Mapped[int] = mapped_column(Integer, primary_key=True)
    timestamp: Mapped[datetime.datetime] = mapped_column(DateTime, primary_key=True)
    device: Mapped[Optional[str]] = mapped_column(Text)
    play_duration: Mapped[Optional[int]] = mapped_column(Integer)

    song: Mapped['Song'] = relationship('Song', back_populates='play_logs')

    def __str__(self):
        return f"Play of {self.song.title if self.song else self.songID} at {self.timestamp}"


class Popularity(Model):
    __tablename__ = 'Popularity'
    __table_args__ = (
        ForeignKeyConstraint(['artistID'], ['public.Artist.artistID'], name='fk_popularity_artist'),
        PrimaryKeyConstraint('artistID', 'week', name='Popularity_pkey'),
        {'schema': 'public'},
    )

    artistID: Mapped[int] = mapped_column(Integer, primary_key=True)
    week: Mapped[datetime.date] = mapped_column(Date, primary_key=True)
    score: Mapped[Optional[int]] = mapped_column(Integer)
    trend: Mapped[Optional[str]] = mapped_column(Text)

    artist: Mapped['Artist'] = relationship('Artist', back_populates='popularities')

    def __str__(self):
        return f"{self.artist.name if self.artist else self.artistID}: {self.score}"


class SongAlbum(Model):
    __tablename__ = 'SongAlbum'
    __table_args__ = (
        ForeignKeyConstraint(['albumID'], ['public.Album.albumID'], name='fk_songalbum_album'),
        ForeignKeyConstraint(['songID'], ['public.Song.songID'], name='fk_songalbum_song'),
        PrimaryKeyConstraint('songID', 'albumID', name='SongAlbum_pkey'),
        {'schema': 'public'},
    )

    songID: Mapped[int] = mapped_column(Integer, primary_key=True)
    albumID: Mapped[int] = mapped_column(Integer, primary_key=True)
    disc_no: Mapped[Optional[int]] = mapped_column(Integer, server_default=text('1'))
    track_no: Mapped[Optional[int]] = mapped_column(Integer)

    album: Mapped['Album'] = relationship('Album', back_populates='song_albums')
    song: Mapped['Song'] = relationship('Song', back_populates='song_albums')

    def __str__(self):
        return f"{self.song.title if self.song else self.songID} on {self.album.title if self.album else self.albumID}"


class SongArtist(Model):
    __tablename__ = 'SongArtist'
    __table_args__ = (
        ForeignKeyConstraint(['artistID'], ['public.Artist.artistID'], name='fk_songartist_artist'),
        ForeignKeyConstraint(['songID'], ['public.Song.songID'], name='fk_songartist_song'),
        PrimaryKeyConstraint('songID', 'artistID', name='SongArtist_pkey'),
        {'schema': 'public'},
    )

    songID: Mapped[int] = mapped_column(Integer, primary_key=True)
    artistID: Mapped[int] = mapped_column(Integer, primary_key=True)
    role: Mapped[Optional[str]] = mapped_column(Text)
    credit_order: Mapped[Optional[int]] = mapped_column(Integer)

    artist: Mapped['Artist'] = relationship('Artist', back_populates='song_artists')
    song: Mapped['Song'] = relationship('Song', back_populates='song_artists')

    def __str__(self):
        return f"{self.song.title if self.song else self.songID} by {self.artist.name if self.artist else self.artistID}"


class SongGenre(Model):
    __tablename__ = 'SongGenre'
    __table_args__ = (
        ForeignKeyConstraint(['songID'], ['public.Song.songID'], name='fk_songgenre_song'),
        PrimaryKeyConstraint('songID', 'genre', name='SongGenre_pkey'),
        {'schema': 'public'},
    )

    songID: Mapped[int] = mapped_column(Integer, primary_key=True)
    genre: Mapped[str] = mapped_column(Text, primary_key=True)

    song: Mapped['Song'] = relationship('Song', back_populates='song_genres')

    def __str__(self):
        return f"{self.genre} ({self.song.title if self.song else self.songID})"


# --- VIEWS ---    
class SongsWithArtists(Model):
    __tablename__ = 'songs_with_artists'
    __table_args__ = {'info': {'is_view': True}, 'schema': 'public'}

    songID = Column(Integer, primary_key=True)
    song_title = Column(Text)
    artist_name = Column(Text)

    def __str__(self):
        return f"{self.song_title} – {self.artist_name}"
    
class AlbumsWithArtists(Model):
    __tablename__ = 'albums_with_artists'
    __table_args__ = {'info': {'is_view': True}, 'schema': 'public'}

    albumID = Column(Integer, primary_key=True)
    album_title = Column(Text)
    artist_name = Column(Text)

    def __str__(self):
        return f"{self.album_title} – {self.artist_name}"
    
class SongsWithAlbums(Model):
    __tablename__ = 'songs_with_albums'
    __table_args__ = {'info': {'is_view': True}, 'schema': 'public'}

    songID = Column(Integer, primary_key=True)
    song_title = Column(Text)
    album_title = Column(Text)

    def __str__(self):
        return f"{self.song_title} – {self.album_title}"