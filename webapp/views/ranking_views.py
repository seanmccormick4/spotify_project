"""
Views for displaying monthly rankings (top songs, artists, albums).
"""

from flask_appbuilder import BaseView, expose, has_access
from webapp import models


class TopSongsView(BaseView):
    """View for displaying top ranked songs from monthly reports."""
    
    route_base = "/top_songs"
    default_view = "list"
    
    @expose("/")
    @has_access
    def list(self):
        """Display top songs with their rankings."""
        from webapp.app import db
        
        # Query to get song rankings with song titles and artist names
        query = db.session.query(
            models.MonthlyReport.month_start,
            models.MonthlyReport.month_end,
            models.MonthlyReport.song_rank,
            models.Song.title.label('song_title'),
            models.Artist.name.label('artist_name'),
            models.MonthlyReport.song_plays,
            models.MonthlyReport.song_minutes
        ).join(
            models.Song,
            models.MonthlyReport.song_id == models.Song.songID
        ).join(
            models.SongArtist,
            models.Song.songID == models.SongArtist.songID
        ).join(
            models.Artist,
            models.SongArtist.artistID == models.Artist.artistID
        ).filter(
            models.MonthlyReport.song_id.isnot(None)
        ).order_by(
            models.MonthlyReport.month_start.desc(),
            models.MonthlyReport.song_rank.asc()
        ).all()
        
        # Group results by month
        monthly_rankings = {}
        for row in query:
            month_key = row.month_start.strftime('%Y-%m')
            if month_key not in monthly_rankings:
                monthly_rankings[month_key] = {
                    'month_start': row.month_start,
                    'month_end': row.month_end,
                    'songs': []
                }
            monthly_rankings[month_key]['songs'].append({
                'rank': row.song_rank,
                'title': row.song_title,
                'artist': row.artist_name,
                'plays': row.song_plays,
                'minutes': row.song_minutes
            })
        
        return self.render_template(
            "top_songs.jinja",
            monthly_rankings=monthly_rankings
        )


class TopArtistsView(BaseView):
    """View for displaying top ranked artists from monthly reports."""
    
    route_base = "/top_artists"
    default_view = "list"
    
    @expose("/")
    @has_access
    def list(self):
        """Display top artists with their rankings."""
        from webapp.app import db
        
        # Query to get artist rankings with artist names
        query = db.session.query(
            models.MonthlyReport.month_start,
            models.MonthlyReport.month_end,
            models.MonthlyReport.artist_rank,
            models.Artist.name.label('artist_name'),
            models.MonthlyReport.artist_plays,
            models.MonthlyReport.artist_minutes
        ).join(
            models.Artist,
            models.MonthlyReport.artist_id == models.Artist.artistID
        ).filter(
            models.MonthlyReport.artist_id.isnot(None)
        ).order_by(
            models.MonthlyReport.month_start.desc(),
            models.MonthlyReport.artist_rank.asc()
        ).all()
        
        # Group results by month
        monthly_rankings = {}
        for row in query:
            month_key = row.month_start.strftime('%Y-%m')
            if month_key not in monthly_rankings:
                monthly_rankings[month_key] = {
                    'month_start': row.month_start,
                    'month_end': row.month_end,
                    'artists': []
                }
            monthly_rankings[month_key]['artists'].append({
                'rank': row.artist_rank,
                'name': row.artist_name,
                'plays': row.artist_plays,
                'minutes': row.artist_minutes
            })
        
        return self.render_template(
            "top_artists.jinja",
            monthly_rankings=monthly_rankings
        )


class TopAlbumsView(BaseView):
    """View for displaying top ranked albums from monthly reports."""
    
    route_base = "/top_albums"
    default_view = "list"
    
    @expose("/")
    @has_access
    def list(self):
        """Display top albums with their rankings."""
        from webapp.app import db
        
        # Query to get album rankings with album titles and artist names
        query = db.session.query(
            models.MonthlyReport.month_start,
            models.MonthlyReport.month_end,
            models.MonthlyReport.album_rank,
            models.Album.title.label('album_title'),
            models.Artist.name.label('artist_name'),
            models.MonthlyReport.album_plays,
            models.MonthlyReport.album_minutes
        ).join(
            models.Album,
            models.MonthlyReport.album_id == models.Album.albumID
        ).join(
            models.AlbumArtist,
            models.Album.albumID == models.AlbumArtist.albumID
        ).join(
            models.Artist,
            models.AlbumArtist.artistID == models.Artist.artistID
        ).filter(
            models.MonthlyReport.album_id.isnot(None)
        ).order_by(
            models.MonthlyReport.month_start.desc(),
            models.MonthlyReport.album_rank.asc()
        ).all()
        
        # Group results by month
        monthly_rankings = {}
        for row in query:
            month_key = row.month_start.strftime('%Y-%m')
            if month_key not in monthly_rankings:
                monthly_rankings[month_key] = {
                    'month_start': row.month_start,
                    'month_end': row.month_end,
                    'albums': []
                }
            monthly_rankings[month_key]['albums'].append({
                'rank': row.album_rank,
                'title': row.album_title,
                'artist': row.artist_name,
                'plays': row.album_plays,
                'minutes': row.album_minutes
            })
        
        return self.render_template(
            "top_albums.jinja",
            monthly_rankings=monthly_rankings
        )