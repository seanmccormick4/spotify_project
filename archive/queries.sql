Sean:

--List 10 most recent songs from the user "Sean McCormick"

SELECT Song.title
FROM PlayLog
    JOIN Users ON PlayLog.userID = Users.userID
    JOIN Song ON PlayLog.songID = Song.songID
WHERE Users.name = 'Sean McCormick'
ORDER BY timestamp DESC
LIMIT 10;

--Get how many times ive played my top song

SELECT TopSong.plays
FROM TopSong
    JOIN MonthlyReport ON TopSong.reportID = MonthlyReport.reportID
    JOIN Users ON MonthlyReport.userID = Users.userID
WHERE Users.name = 'Sean McCormick';

Dustin:

-- Show the top 3 genres the user listens to the most
SELECT Genre.name, COUNT(*) AS play_count
FROM PlayLog
    JOIN Users ON PlayLog.userID = Users.userID
    JOIN Song ON PlayLog.songID = Song.songID
    JOIN Genre ON Song.genreID = Genre.genreID
WHERE Users.name = 'Dustin Smith'
GROUP BY Genre.name
ORDER BY play_count DESC
LIMIT 3;

--Get the day with the highest number of plays for the user
SELECT DATE(PlayLog.timestamp) AS play_day, COUNT(*) AS total_plays
FROM PlayLog
    JOIN Users ON PlayLog.userID = Users.userID
WHERE Users.name = 'Dustin Smith'
GROUP BY play_day
ORDER BY total_plays DESC
LIMIT 1;

Julian:

-- Select artists on the users top 5 songs
SELECT Artist.name
FROM TopSong
    JOIN MonthlyReport ON TopSong.ReportID = MonthlyReport.ReportID
    JOIN Users ON MonthlyReport.userID = Users.userID
    JOIN Song ON TopSong.Rank <= 5 AND Song.songID = TopSong.ReportID
    JOIN Artist ON Song.artist = Artist.artistID
WHERE Users.name = 'Julian';

-- Select the users top 5 songs' albums that they belong to
SELECT Album.title
FROM TopSong
    JOIN MonthlyReport ON TopSong.ReportID = MonthlyReport.ReportID
    JOIN Users ON MonthlyReport.userID = Users.userID
    JOIN Song ON TopSong.Rank <= 5 AND Song.songID = TopSong.ReportID
    JOIN Album ON Song.albumID = Album.albumID
WHERE Users.name = 'Julian';


Dylan:

--Count the number of artists where their name starts with an A
SELECT COUNT(*)
FROM artist
WHERE artist.name LIKE 'A%'


--Count number of genres grouped by genre
SELECT genre, COUNT(*) AS artist_count
FROM artist
GROUP BY genre;
