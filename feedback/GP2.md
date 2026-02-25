# GP2 Feedback

## Project title

- 26 - Auralytics
- team number: 26
project title: Auralytics
- Team 26: Auralytics
- Team 26
Auralytics
- Team 26: Auralytics
- Team 26, Auralytics

## Consistency

- Yes, their proposed design aligns with their EER diagram. Each of the primary system entities (User, Song, Artist, Album, PlayLog, and MonthlyReport) is seen in the model, as well as the dependent entities of the MonthlyReport (TopSong, TopArtist, TopAlbum).
- One thing I really like about the diagram is how you incorporated your top songs, top artists, etc. from your proposal as weak entities. I don't know if we were supposed to do that for this part of the project but it made it really easy to read and understand how the written proposal translates to the visual design.
The IDs of each entity differ slightly from your proposal.
Your proposal says that the song entity is related to album and artist but nothing about being connected to playlog. you could just add that connection.
- An inconsistency I've found between the README and EER diagram is that TopSong, TopArtist, and TopAlbum are described as attributes of MonthlyReport in the README but expressed as both attributes and weak entities in the EER diagram.
- The readme is well implemented in the diagram with every system entity and user being considered. Song, album, artist, play log, monthly report, and user are all displayed.
- I think the diagram as a whole looks great. One difference I noticed was that in the README each entity's ID is named for itself (User has UserID, etc) but in the diagram the primary keys are all just ID. I think it would help readability of the diagram to keep consistent with the ID name.
- All of the entities and attributes present on the README.md are present on the diagram. They also implemented the public user face by making the weak entities that are owned by MonthlyReport. So overall, it seems to line up with what they put on their README.md.

## Completeness

- I would say the entities are clearly named, however, the relationship names could be modified to more accurately represent the relationships between entities. In the diagram, there are multiple "has" and "is owned by" relationships, so I think some varying verb usage would give a little more context. As for entity attributes, each has a plethora of attributes that capture enough detail for the data.
- All entities are clearly named. The relationship names, while not incorrect, could be improved. Right now, you have 5 relationships named "has". again, this makes sense but it will make it cleaner if you make their names differ slightly.
- Having the primary key as "ID" for every entity is a little ambiguous it makes some relationships hard to understand what ID they are referencing.
- Right now none of the weak entities have a key underlined. also I think each weak entity should have the id of the entity it represents. for example, topsong should have a songid.
- All entities are connected with relationships but the relationship names are unclear and repetitive, six are named "has" while the rest are a variant of "owns". Renaming these relationships will greatly improve clarity, for example the relationship between Song and Artist could be renamed to "written by". The weak entities TopSong, TopArtist, and TopAlbum are not properly linked by crow's foot notation to MonthlyReport while also lacking clear partial keys.
- All entities are clearly named and all relationships are present. All primary keys are visible with some sort of entity id. Cardinality and strength of entities is also present showing the weak entities in for the monthly report results.
- For the most part the entities and relationships are clearly named, my only note is what I mentioned previously to change ID on each one to ____ID for readability. Same note for the second bullet point. The diagram looks otherwise complete and accurate to me!
- All entities and relationships are named, but I feel like they could describe the relationships better than "has". All have an ID as their primary key, which again could maybe be defined more specifically. Each entity has enough attributes for the data and each has crows foot notations for the relationships.

## Correctness

- The only errors that I see in the diagram pertain to the PlayLog entity, in which it has a "has" relationship with both Artist and Album, but albumID and artistID and not seen as attributes for PlayLog.
- right now, the weak entities that are related to monthly report have a relationship with monthly report but not a identifying relationship (double diamond) joining artist with song might be hard as you have it right now. I'm assuming the id of the song differs from the id of the artist. so you couldn’t join them with ids. you could just add an artist id to the song table
- Artist's relationship to Song should be a mandatory relationship rather than an optional relationship because to be an artist you by definition must have released songs.
- There is a lot of redundancy in relationships. 2/3 of the relationships are has which makes sense for the diagram but leads me to believe tables could be combined. Otherwise keys and all attributes are fitting for the project.
- I believe that the Owns relationship needs to have another diamond around it since it is connecting to weak entities. This is to my best understanding so I may be incorrect.
- There seem to be no technical errors as everything has a connection, either by relationship or keys.

## Organization

- Overall, the diagram is very well made. The organization of the entities in the diagram make an easy to follow flow of entity relationships (song-related at the top, user-related at the bottom). As mentioned previously in question 3, the only thing I would recommend is to change up the relationship names when actually creating the database (though this was most likely already thought of) because of the repetitive nature of the naming (multiple "has" and "is owned by"). As for some suggestions on names, maybe something along the lines of "contains", "writes", and "releases".
- again, some of the ID and relationship names could be made clearer.
- the relationship between play log and album could be correct but I don’t fully understand it. they have no attributes in common so I cant see how they relate.
- The diagram is, overall, well organized. Entities which have relationships with several other entities are surrounded by those entities so relationships don't cut around.
- Layout was well-designed, organized and easy to follow. An artist can have an album and a song and that song could be in the monthly report for top artist, song , or album for the user. All entity names and keys are clear.
- As a whole, the layout is easy to follow. I think the setup of Song, Album, and Artist is great. The way the Has relationships form a triangle around artist makes it easier to understand.
- The diagram is very easy to follow from the user to every other entity. Again, maybe a different relationship term than "has".
