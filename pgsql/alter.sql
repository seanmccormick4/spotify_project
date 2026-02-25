ALTER TABLE "SongArtist" ADD CONSTRAINT "fk_songartist_song" FOREIGN KEY ("songID") REFERENCES "Song" ("songID");
ALTER TABLE "SongArtist" ADD CONSTRAINT "fk_songartist_artist" FOREIGN KEY ("artistID") REFERENCES "Artist" ("artistID");

ALTER TABLE "AlbumArtist" ADD CONSTRAINT "fk_albumartist_album" FOREIGN KEY ("albumID") REFERENCES "Album" ("albumID");
ALTER TABLE "AlbumArtist" ADD CONSTRAINT "fk_albumartist_artist" FOREIGN KEY ("artistID") REFERENCES "Artist" ("artistID");

ALTER TABLE "SongAlbum" ADD CONSTRAINT "fk_songalbum_song" FOREIGN KEY ("songID") REFERENCES "Song" ("songID");
ALTER TABLE "SongAlbum" ADD CONSTRAINT "fk_songalbum_album" FOREIGN KEY ("albumID") REFERENCES "Album" ("albumID");

ALTER TABLE "ArtistGenre" ADD CONSTRAINT "fk_artistgenre_artist" FOREIGN KEY ("artistID") REFERENCES "Artist" ("artistID");

ALTER TABLE "SongGenre" ADD CONSTRAINT "fk_songgenre_song" FOREIGN KEY ("songID") REFERENCES "Song" ("songID");

ALTER TABLE "PlayLog" ADD CONSTRAINT "fk_playlog_song" FOREIGN KEY ("songID") REFERENCES "Song" ("songID");

-- Removed user-related constraints