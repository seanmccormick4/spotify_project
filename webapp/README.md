Monthly Wrapped Web Application



Overview

This project is the first stage of the Monthly Wrapped web application. It was built using Flask-AppBuilder (FAB) and provides an interface for an admin user to view, add, edit, and delete data across all tables in the database. The application also includes several read-only data views for summaries and analytics.

The goal of this assignment was to design the administrative portion of the web interface so that it matches the existing database schema and supports interaction with all the main entities. Each model class in the code corresponds directly to a table or view in the database, allowing for seamless CRUD operations and data inspection.



Configuration

The config.py file defines all the settings needed for the Flask application. It automatically determines whether the app is running on-campus or locally and adjusts the database connection accordingly. The file sets up the SQLAlchemy URI using the team’s assigned credentials, defines a secret key for Flask sessions, and assigns the app name “Monthly Wrapped.”

It also uses database-based authentication (AUTH_TYPE = 1) and applies the “readable.css” theme from Flask-AppBuilder for a clean and modern look. This configuration ensures that each team member can run the app without changing connection details when switching between environments.



Application Initialization

The app.py file initializes the Flask application and links it to the database session and AppBuilder framework. It loads configuration settings from webapp.config, initializes the SQLAlchemy database object, and attaches it to the Flask-AppBuilder instance. Once the app context is created, it automatically imports and registers all of the model views from views.py.

This file is the central point where the application begins. Running the app through this module sets up everything needed to 
start the server and load all available routes.



Database Models

The models.py file defines every table and database view as a SQLAlchemy model class. Each class inherits from flask_appbuilder.Model and includes columns, primary and foreign key constraints, and relationships.

The main tables include Album, Artist, Song, User, PlayLog, Popularity, and MonthlyReport. There are also several association tables, such as AlbumArtist, ArtistGenre, SongAlbum, SongArtist, and SongGenre, which handle many-to-many relationships between core entities.

Each model includes a str() method that provides a readable summary for display within the FAB interface, such as showing the artist name, album title, or user email. Relationships use plural names for clarity (for example, an artist has many artist_genres or song_artists).

At the bottom of the file, the database views are defined. These are read-only models that pull together analytical data:
    AlbumTracklist provides a joined list of songs by album.
    ArtistPlaySummary shows play counts, distinct songs, and activity dates for each artist.
    PlayCountArtistWeek displays weekly play totals.
    SongAlbumInfo summarizes songs with their album and label information.
    SongLeadArtist identifies each song’s lead artist and their origin.

These models make it possible for the web app to display summary statistics and visual reports directly in the admin interface.



Model Views

The views.py file defines the model views that connect each database model to a web interface. These classes extend ModelView and specify the data model, URL base route, visible columns, and how each should appear in the navigation menu.

All primary tables are grouped under the “Tables” category. This includes Albums, Artists, Users, Songs, Play Logs, Popularity, and Monthly Reports. Each of these pages allows the admin to create, edit, and delete records as needed.

The read-only database views are grouped under the “Views” category. These include Album Tracklists, Artist Play Summaries, Song Album Info, and Song Lead Artists. Each of these pages provides analytical summaries and cannot be edited.

The menu is created using appbuilder.add_view() calls at the end of the file, giving each view an icon and label for easier navigation within the FAB interface.