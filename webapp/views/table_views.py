"""
Table views for CRUD operations on main database tables.
"""

from flask_appbuilder import ModelView
from flask_appbuilder.models.sqla.interface import SQLAInterface
from webapp import models


class AlbumModelView(ModelView):
    datamodel = SQLAInterface(models.Album)
    route_base = '/album'
    list_title = 'Albums'
    list_columns = ['albumID', 'title', 'release_year', 'album_no', 'label']
    related_views = []


class ArtistModelView(ModelView):
    datamodel = SQLAInterface(models.Artist)
    route_base = '/artist'
    list_title = 'Artists'
    list_columns = ['artistID', 'name', 'origin']
    related_views = []


# Removed AppUserModelView


class SongModelView(ModelView):
    datamodel = SQLAInterface(models.Song)
    route_base = '/song'
    list_title = 'Songs'
    list_columns = ['songID', 'title', 'duration']
    related_views = []


class PlaylogModelView(ModelView):
    datamodel = SQLAInterface(models.PlayLog)
    route_base = '/playlog'
    list_title = 'Play Logs'
    list_columns = ['songID', 'timestamp', 'device', 'play_duration']
    related_views = []


class MonthlyReportModelView(ModelView):
    datamodel = SQLAInterface(models.MonthlyReport)
    route_base = '/monthlyreport'
    list_title = 'Monthly Reports'
    list_columns = [
        'reportID',
        'month_start',
        'month_end',
        'song_id',
        'song_rank',
        'song_plays',
        'song_minutes',
        'artist_id',
        'artist_rank',
        'artist_plays',
        'artist_minutes',
        'album_id',
        'album_rank',
        'album_plays',
        'album_minutes'
    ]
    related_views = []