"""Initialize the Flask application, database session, and appbuilder object."""

from flask import Flask
from flask_appbuilder import AppBuilder
from flask_appbuilder.utils.legacy import get_sqla_class

from flask_appbuilder import IndexView

class MyIndexView(IndexView):
    index_template = 'index.jinja'


app = Flask(__name__)
app.config.from_object("webapp.config")

# Add upload folder configuration
import os
app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  

db = get_sqla_class()()
appbuilder = AppBuilder(indexview=MyIndexView, base_template='mybase.jinja')

with app.app_context():
    db.init_app(app)
    appbuilder.init_app(app, db.session) 

    from webapp.views.action_views import UploadView
    from webapp.views.analytics_views import GenreDistributionView
    from webapp.views.database_views import (
        SongsWithAlbumsModelView, 
        SongsWithArtistsModelView, 
        AlbumsWithArtistsModelView)
    from webapp.views.table_views import (
        AlbumModelView, 
        ArtistModelView, 
        SongModelView,
        PlaylogModelView, 
        MonthlyReportModelView)
    from webapp.views.ranking_views import (
        TopAlbumsView, 
        TopArtistsView, 
        TopSongsView
    )
    from webapp.views.page_views import AboutView


with app.app_context():
    # --- UPLOAD VIEW ---
    appbuilder.add_view(UploadView, "Upload Data", icon="fa-upload", category="Actions")
    
    # --- TABLES MENU ---
    appbuilder.add_view(AlbumModelView, "Albums", icon="fa-compact-disc", category="Tables")
    appbuilder.add_view(ArtistModelView, "Artists", icon="fa-microphone", category="Tables")
    # Removed AppUserModelView
    appbuilder.add_view(SongModelView, "Songs", icon="fa-music", category="Tables")
    appbuilder.add_view(PlaylogModelView, "Play Logs", icon="fa-list", category="Tables")
    appbuilder.add_view(MonthlyReportModelView, "Monthly Reports", icon="fa-calendar", category="Tables")

    # --- VIEWS MENU ---
    appbuilder.add_view(SongsWithArtistsModelView, "Songs With Artists", icon="fa-users", category="Views")
    appbuilder.add_view(AlbumsWithArtistsModelView, "Albums With Artists", icon="fa-users", category="Views")
    appbuilder.add_view(SongsWithAlbumsModelView, "Songs With Albums", icon="fa-users", category="Views")

    # --- ABOUT PAGE ---
    appbuilder.add_view_no_menu(AboutView())

    # --- RANKINGS MENU ---
    appbuilder.add_view(TopSongsView, "Top Songs", icon="fa-star", category="Rankings")
    appbuilder.add_view(TopArtistsView, "Top Artists", icon="fa-star", category="Rankings")
    appbuilder.add_view(TopAlbumsView, "Top Albums", icon="fa-star", category="Rankings")

    # --- ANALYTICS MENU ---
    appbuilder.add_view(GenreDistributionView, "Genre Distribution", icon="fa-chart-pie", category="Analytics")