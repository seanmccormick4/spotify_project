CREATE VIEW songs_with_artists AS
SELECT
  s."songID",
  s."title" AS song_title,
  a."name" AS artist_name
FROM "Song" s
JOIN "SongArtist" sa ON s."songID" = sa."songID"
JOIN "Artist" a ON sa."artistID" = a."artistID";

CREATE VIEW albums_with_artists AS
SELECT
  al."albumID",
  al."title" AS album_title,
  a."name" AS artist_name
FROM "Album" al
JOIN "SongAlbum" sa ON al."albumID" = sa."albumID"
JOIN "SongArtist" sa2 ON sa."songID" = sa2."songID"
JOIN "Artist" a ON sa2."artistID" = a."artistID";

CREATE VIEW songs_with_albums AS
SELECT
  s."songID",
  s."title" AS song_title,
  al."albumID",
  al."title" AS album_title
FROM "Song" s
JOIN "SongAlbum" sa ON s."songID" = sa."songID"
JOIN "Album" al ON sa."albumID" = al."albumID";

