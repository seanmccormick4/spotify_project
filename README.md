# Team26 CS374 Database Project

Project Title: **Auralytics**

Team Name: **MonthlyWrapped**

Short Name: **aura**

Team Members: **Dustin Smith, Dylan Lampe, Julian Scott, and Sean McCormick**

# Introduction

**MonthlyWrapped** is our take on making the Spotify yearly wrapped, monthly. This app uses your Spotify data to summarize your monthly listening habits. While everyone longs for their yearly wrapped, our users, with our solution, get that fix on a monthly basis. We provide a view into users top artists, genres, songs, and trends over time. We even provide a prediction for the upcoming weeks and months after our users use this app long enough to provide that data. We aim to make music listening more engaging by empowering users to visualize their monthly habits. MonthlyWrapped encourages music discovery and strengthens that connection between users and their music. Our stakeholders love being able to view their habits, see who is listneing to their music, and those enthusiated by music driven analytics, just like us!

# Primary System Entities

| Entity            | Attributes (Attrs.)                                                           |
|-------------------|-------------------------------------------------------------------------------|
| **User**          | UserID, DisplayName, Email, JoinDate, SpotifyAccountLink                      |
| **Song**          | SongID, Title, Artist, AlbumID, Duration, Genre                               |
| **Artist**        | ArtistID, Name, Genre, Popularity, Age, Origin                                |
| **Album**         | AlbumID, Title, ReleaseYear, ArtistID, AlbumNumber, Label                     |
| **PlayLog**       | PlayID, UserID, SongID, Timestamp, Device, PlayDuration                       |
| **MonthlyReport** | ReportID, UserID, MonthStart, MonthEnd, TopSongs, TopArtist, TopGenres        |

**Additional Details:**

- User
This is our anchor; who we get all the information from. Each **UserID** is unique, tying their account with their own Spotify. This allows us to link their listening history with our algorithms, in order to create their monthly wrapped. Attributes like **DisplayName** and **JoinDate** provide context for us and other users to find them and possibly identify them as friends.
- Song
The **Song** entity represents the individual tracks the **User** listens to. This is linked to both the **Artist** and the **Album**, both of which are their own entities for good reason (explained below). The metadata collected here provides the basis for analyzing which styles of music dominates the *Users* month and if they are exploring different genres.
- Artist
The **Artist** entity stores information about the creator. Specific attributes like *Genre*, *Popularity*, and their *Origin* enable us to analyze trends such as whether the **User** likes emerging or established artists, or if they're listening trends skew towards a certain age range, demographic range, and/or geographic range. This helps enable us to predict future artists, songs, genres, or regions they may enjoy.
- Album
The **Album** entity groups songs under a common release. This is tied to the **Artist** and the **Song** entities, enabling users to find music that may interest them similarly. Attributes such as *ReleaseYear* and *Label* enable analysis of whether users engage in older or newer catalogs or if they are interested in singles, full albums, or a mix. We use this data to help suggest similar albums or artists, or even record labels/houses since they tend to stay within a similar genre.
- PlayLog
The **PlayLog** entity gives us an enourmous amount of data. This is the central record of activity, enabling us to narrow down specific listening events, capturing details such as *Timestamp* and *PlayDuration*. This activity log allows us to fine-tune our algorithms, answering questions like whether listening is concetrated to specific times, if they prefer mobile or desktop usage, how long songs are played, and how often they are skipped. We use the information we gather here to bulk up and create more confidence in our suggested/predicted genres, songs, artists, albums, time of day and so much more.
- MonthlyReport
The **MonthlyReport** entity is the public facing entity. This is where we aggreate all our data and present it to the *User*. Our reports highlight a user's top song, artist, and genre for the month. It enables quick comparisons across months, and even years. Beyond our individual users, we can extend our reach to support local, national, or even global analyses of music trends.

# Primary System Users

| User Type            | Description                                                                 | How They Use the System                                                                 |
|-----------------------|-----------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| **Everyday Listeners** | Casual Spotify users who want more frequent insights than the yearly wrapped. | View their monthly reports, explore top songs/artists/genres, and track listening trends. |
| **Music Enthusiasts** | Users who are highly engaged with their listening data.                | Analyze detailed play logs, compare months, discover new artists, and potentially implement prediction system.   |
| **Musicians/Podcasters** | Creators interested in seeing how their music/podcasts are being consumed.           | View reports to see gain insight on engagement level and trends with their listeners.    |

- **Everyday Listeners** are likely students, young professionals, or anyone who uses Spotify regularly. They don’t need technical skills — they just want fun, digestible reports like “Spotify Wrapped” but monthly.
- **Music Enthusiasts** are more data-driven listeners who like comparing habits over time. They may use the app to discover new artists or measure how their tastes evolve.
- **Musicians/Podcasters** aren’t the main user group but represent stakeholders who could use aggregate reports for insights trends forming among fans of their content.

# System Functionality

- Query and Analysis Tools

Another major feature of the system will be its query and analysis capabilities. Users will have access to a set of predefined queries that answer key questions within the project domain. Beyond these standard queries, the application will allow users to define custom criteria, which gives them the flexibility to explore the dataset in greater depth. Query results will be presented in organized tables with options to view summaries that highlight the most important findings. To make the data more actionable, the system will also provide options to export results for reporting or external use.

- Visualization and Reporting

The application will also include visualization and reporting tools to help users interpret data more effectively. By generating charts, graphs, and summaries, the system will make trends and patterns in the dataset easier to identify. Dashboards will provide an overview of key metrics and offer a quick snapshot of the most important information. In addition, users will be able to produce downloadable and printable reports that ensure insights can be shared with stakeholders or incorporated into broader decision-making processes.

- User Interaction and Usability

Finally, the system will emphasize user interaction and usability. The interface will be designed to be intuitive so that users can navigate the application without extensive training. Built-in prompts and guidance will assist with data entry and workflow completion, which makes the process accessible to both experienced and first-time users. Common tasks such as adding records, running queries, and generating reports will be streamlined to minimize unnecessary steps and ensure that the application remains efficient and user-friendly.

# About the Team

## **[Dylan]**
I'm Dylan Lampe, a senior Computer Science Major, with a minor in Environmental Information Systems. This semester I am also taking CS 330, 452, and 347. I have done a lot of full stack web development. My biggest project was making a website for a local band where I developed the webpages for scheduling and merch. I also implemented a sms notifcation API, so they could send texts out to fans. I am also deeply interested in sports analytics. I am currently starting a machine learning project to automate out of bounds and team possession calls in basketball.

## **[Dustin]**
Hi there! My name is Dustin Smith, and I am a senior majoring in computer science with a data analytics minor. I took Dr. Johnson's CS 430 course last spring, and I thoroughly enjoyed it because it improved my knowledge of programming languages. In previous semesters, I have worked on projects including creating a Ruby terminal-based Excel clone, creating an API-based fitness website, and managing a team that developed an IMDb-style application as a Scrum Master. I think the technical development and relevant data presentation skills I gained from these experiences will be helpful for our project. I can contribute to the team with my vast programming background, data analysis expertise, and leadership skills.

## **[Sean]**
I'm Sean McCormick, a senior Computer Science Major, with minors in Data Analytics and Mathematics. After this semester, I will have taken every required CS class, aside from one elective. While I did not have an internship this summer, I was given the oppertunity to shadow a member of the business analyst team at Capital One over the summer. This gave me some insight on what goes on analyitically at Capital One, furthering my interest in the topic. Data analytics is a new interest of mine, so I lack techincal data-specific skills, but I'm sure this class along with DATA200 will be more than enough to give me a good set of skills that I can use to further my education in the data field. I do however make up for the lack of data specific skills with other skills such as data structures and web development.

## **[Julian]**
Hi! I'm Julian, a senior Computer Science major, Data Analytics minor. In the Spring, I took CS 430 with Dr. Johnson (awesome class) as well as CS 412 with Dr. Sprague. This past summer, while I did not have an internship, I worked with a national level prep school doing some basic data analytics projects on the side of being a camp counselor and co-director of a summer camp. To this team, I bring a plethora of skills from soft skills like presenting and public speaking to the technical skills like algorithmic and data analysis, databases, and front and back end development.
