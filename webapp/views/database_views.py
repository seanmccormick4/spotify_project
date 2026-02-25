"""
Read-only database views for analytical queries.
"""

from flask_appbuilder import ModelView
from flask_appbuilder.models.sqla.interface import SQLAInterface
from webapp import models


class SongsWithArtistsModelView(ModelView):
    datamodel = SQLAInterface(models.SongsWithArtists)
    route_base = '/songs_with_artists'
    list_title = 'Songs With Artists'
    list_columns = ['songID', 'song_title', 'artist_name']


class AlbumsWithArtistsModelView(ModelView):
    datamodel = SQLAInterface(models.AlbumsWithArtists)
    route_base = '/albums_with_artists'
    list_title = 'Albums With Artists'
    list_columns = ['albumID', 'album_title', 'artist_name']


class SongsWithAlbumsModelView(ModelView):
    datamodel = SQLAInterface(models.SongsWithAlbums)
    route_base = '/songs_with_albums'
    list_title = 'Songs With Albums'
    list_columns = ['songID', 'song_title', 'album_title']