-- COMMENT ON TABLE "User" IS 'Removed - no longer needed';

COMMENT ON TABLE "Artist" IS 'Musical artist/persona (artistID, name, origin).';

COMMENT ON TABLE "Album" IS 'Release container (albumID, title, release_year, album_no, label).';

COMMENT ON TABLE "Song" IS 'Audio track/recording (songID, title, duration).';

COMMENT ON TABLE "SongArtist" IS 'Mapping of songs to artists with role and credit order (songID, artistID, role, credit_order).';

COMMENT ON TABLE "AlbumArtist" IS 'Mapping of albums to artists with role (albumID, artistID, role).';

COMMENT ON TABLE "SongAlbum" IS 'Places a song on one or many albums; stores disc and track position (songID, albumID, disc_no, track_no).';

COMMENT ON TABLE "ArtistGenre" IS 'Zero or more genres per artist (artistID, genre).';

COMMENT ON TABLE "SongGenre" IS 'Zero or more genres per song (songID, genre).';

COMMENT ON TABLE "PlayLog" IS 'Each play generated for a given song (songID, timestamp, device, play_duration).';

COMMENT ON TABLE "MonthlyReport" IS 'Monthly summary storing top song/artist/album rank, plays and minutes and report period (reportID, month_start, month_end, ...).';