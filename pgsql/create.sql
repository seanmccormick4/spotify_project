-- Removed User table

CREATE TABLE "Artist" (
  "artistID" int PRIMARY KEY,
  "name" text,
  "origin" text
);

CREATE TABLE "Album" (
  "albumID" int PRIMARY KEY,
  "title" text,
  "release_year" int,
  "album_no" int,
  "label" text
);

CREATE TABLE "Song" (
  "songID" int PRIMARY KEY,
  "title" text,
  "duration" int
);

CREATE TABLE "SongArtist" (
  "songID" int NOT NULL,
  "artistID" int NOT NULL,
  "role" text,
  "credit_order" int,
  PRIMARY KEY ("songID", "artistID"),
  FOREIGN KEY ("songID") REFERENCES "Song"("songID"),
  FOREIGN KEY ("artistID") REFERENCES "Artist"("artistID")
);
CREATE INDEX "idx_SongArtist_song_credit_order" ON "SongArtist" ("songID", "credit_order");

CREATE TABLE "AlbumArtist" (
  "albumID" int NOT NULL,
  "artistID" int NOT NULL,
  "role" text,
  PRIMARY KEY ("albumID", "artistID"),
  FOREIGN KEY ("albumID") REFERENCES "Album"("albumID"),
  FOREIGN KEY ("artistID") REFERENCES "Artist"("artistID")
);

CREATE TABLE "SongAlbum" (
  "songID" int NOT NULL,
  "albumID" int NOT NULL,
  "disc_no" int DEFAULT 1,
  "track_no" int,
  PRIMARY KEY ("songID", "albumID"),
  FOREIGN KEY ("songID") REFERENCES "Song"("songID"),
  FOREIGN KEY ("albumID") REFERENCES "Album"("albumID"),
  UNIQUE ("albumID", "disc_no", "track_no")
);

CREATE TABLE "ArtistGenre" (
  "artistID" int NOT NULL,
  "genre" text NOT NULL,
  PRIMARY KEY ("artistID", "genre"),
  FOREIGN KEY ("artistID") REFERENCES "Artist"("artistID")
);

CREATE TABLE "SongGenre" (
  "songID" int NOT NULL,
  "genre" text NOT NULL,
  PRIMARY KEY ("songID", "genre"),
  FOREIGN KEY ("songID") REFERENCES "Song"("songID")
);

-- PlayLog without userID (now just tracks plays globally)
CREATE TABLE "PlayLog" (
  "songID" int NOT NULL,
  "timestamp" timestamp without time zone NOT NULL,
  "device" text,
  "play_duration" int,
  PRIMARY KEY ("songID", "timestamp"),
  FOREIGN KEY ("songID") REFERENCES "Song"("songID")
);
CREATE INDEX "idx_PlayLog_song_timestamp" ON "PlayLog" ("songID", "timestamp");

-- MonthlyReport without userID (now tracks global stats)
CREATE TABLE "MonthlyReport" (
  "reportID" int PRIMARY KEY,
  "month_start" date,
  "month_end" date,
  -- Top Song
  "song_id" int,
  "song_rank" int,
  "song_plays" int,
  "song_minutes" int,
  -- Top Artist
  "artist_id" int,
  "artist_rank" int,
  "artist_plays" int,
  "artist_minutes" int,
  -- Top Album
  "album_id" int,
  "album_rank" int,
  "album_plays" int,
  "album_minutes" int
);