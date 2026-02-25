# GP1 Feedback

## Project title

- Auralytics
- Auralytics
- Auralytics
- Auralytics
- Auralytics
- Auralytics
- Auralytics
- Auralytics (Team MonthlyWrapped)

## Strengths (1)

- The first strength that I noticed in this project is the music suggestion algorithm. Personally this would be a major reason for me using this app as I always am open to new recommendations.
- The project will give people monthly music summaries instead of just the yearly summary. I believe this is a strength because many people, myself included, enjoy looking at their listening habits. This will make the app fun and draw users back in frequently.
- The proposal is strong as it takes what users like about Spotify wrapped, but makes it monthly allowing everyday users more of a reason to engage consistently with the app.
- All the data in the database seems like it will easily be linked to each other by having an id and linking to an artist, genre, and an album. This is a strength because it will be easily scalable, for example, inserting new songs and artists is super modular.
- It appeals to multiple groups of people, from the people who just listen to music and people who could be potential stakeholders or investors in Spotify. This gives the project a wide audience, which is good for a real world project.
- One strength of this proposal is that the system entities are very detailed and involved with each other. This will create many foreign keys and detailed database relationships
- This project solves a real life problem that many people, including I, have. Why wait all year for a spotify wrapped when you can get one whenever you want! This makes the app both engaging and highly relatable.
- One strength is how it already lines up with a real-world application that users already value (Spotify Wrapped). By offering a monthly version, the project immediately appeals to a large audience of Spotify users and fills a meaningful gap in music analytics. This makes the concept appear to be both engaging and marketable.

## Strengths (2)

- Secondly I like how you guys identified the possible users, this will definitely drive user engagement because each of these types of users will want different things out of this program.
- The proposal has clearly laid out entities, and the attributes describe the entities well. This is a strength because it shows that the app will hold information that is relevant and important for the project. Also, it shows that the information will be organized in a way that is easily understood by the user.
- The functionality and entities are well defined. The proposal breaks down each aspect of what goes into making this and explains how they connect well.
- Analyzing trends in user activity will be easy with the proposed database. You can simply count up how many songs are in a certain genre and boom, there is the user's 'favorite' genre.
- Good relationship between entities and attributes. This will make it easy to construct the database, and expand it later if needed.
- Another strength is that this group has a great idea of how their data visualization will be displayed. This is a strength because a good understanding of their ideas is beneficial to successfully use their data for their visualizations.
- I think the entity model is very well defined. By breaking down users, songs, etc., the team shows that they have a solid understanding of how to structure their data for this project.
- Another strength is the detailed breakdown of system entities and their relationships, for example: User, Song, Artist, Album, PlayLog, MonthlyReport. The design shows planning around how listening data will be captured, analyzed, and reported, which is important for building accurate and useful analytics.

## Improvements (1)

- I think one area for improvement for this project is trying to be as unique as possible. I love the idea of monthly wrapped but apps like airbuds already do this on a weekly basis and have a very large user base. I think it would be best for you guys to lean into the recommendation section of this app as much as possible because that is something that has not been perfected in this industry yet.
- It was mentioned that you could use the DisplayName and JoinDate to identify people as friends. I think allowing users to friend someone and then be able to view their friends report would add to the enjoyment of the app. You could create a Friend entity with id's to link friends together and add a friend tab where the user can view their friends reports.
- I think some more social features would work well, such as comparing your stats with a friends or similar listeners. This could be achieved by adding comparison data to the MonthlyReport entity.
- One thing that could be included in the MonthlyReport is a listening time, like in Spotify Wrapped. You can implement this by adding up the duration of all the songs that the user listened to.  You might also want to think about skipping songs, should you only count the few seconds before? Round up? Round down?
- If a song is a single and isn't on an album yet, will that be stored? You could add a boolean attribute to show that it's a single, and hasn't been put on an album yet.
- One improvement that could me made is regarding their data entry system. It seems to me like the data entry system is separate from the Spotify wrapped section of their website. Wouldn't they want the data entry to be an important factor in the real purpose of this website.
- This group didn't specify much about their technical implementation so it would be good to hear maybe what sources/APIs they would be pulling from and basic ideas on what they would build their app with.
- One area for improvement is the lack of technical specifics about how Spotify data will be accessed and processed. The proposal mentions using user data but doesn’t describe integration with Spotify’s API. To improve, the team could outline how they will authenticate users, handle data securely, and scale the system as data grows.

## Improvements (2)

- Secondly the tracking of songs and artists could go into a bit more depth. For example instead of just tracking the band that wrote a song, make a table for artists within a band so when a listen is tracked for a band then other bands or solo careers for those artists can be recommended. For example someone who loves the Beatles is also very likely to enjoy George Harrison or Paul McCartneys solo careers.
- The app could make recommendations to the user for new songs they might like. This could be done by looking at the users' most listened to genre and then providing the user with songs from that genre that are not in their data.
- It's not too clear how musicians or podcasters could benefit from this beyond seeing their engagement analytics. I feel this area could be improved with data showing the average listener retention, peak listening times, or audience location trends. This could be achieved by adding more info tailored to creators in the PlayLog and MonthlyReport queries.
- The song entity should have a 'count' variable that keeps track of how many times it has been listened to. This way you can simply find the user's most listened to song of the month.
- I think that the everyday listener and music enthusiast users can be combined in a way. Maybe an everyday listener still wants some of the benefits of comparing months, etc. Make a fourth user type which is in the middle of the everyday listener and the music enthusiast.
- This might be out of their scope but they could add more functions to it besides the normal spotify wrapped original ideas. I think another cool feature would to add a way to see the most popular artists/songs being listened to so people could find new music and not just hear about the ones they already listen to.
- Another area for improvement is the unclear prediction functionality. The proposal mentions forecasting future listening habits but does not specify the methods or models to be used. The team could strengthen this by briefly describing the type of analytics or algorithm they plan to implement for predictions. They could also address how they will go about predicting future music habits while new songs and artists are constantly coming out.

## Insights (1)

- One insight into my project that I gained from reviewing this proposal is that our tables could go into much more depth. This will only grant more precise review of our data collected and allow for us to better recommend food options.
- This proposal identified the different groups casual listeners, data enthusiasts, and musicians, who each use the system in different ways. In our project, we should think more about how different groups of researchers, educators, and the public will interact with the database, and design features that match their needs.
- One insight that I gained from reviewing was how personalization drives user engagement. The more personalized you can make it, the more the user will want to use your product daily.
- Looking at this project, which is very forward looking, I realize that the VFFD is very based in storing and searching existing observations, and less in current/future observations. In the future, we could extend the VFFD by analyzing trends in species sightings over time or predicting migration patterns. This would make the system more valuable for conservationists and researchers, perhaps as a tool for anticipating change.
- I like the idea of adding a monthly report about information. Since my team is doing a database on dining on campus, I think it would be cool to add some sort of monthly report so the user can see where they ate.
- The Auralytics project made me realize that the user types in my project may need some reconstruction. We only have Admin, researcher and general public. We should add another user between researcher and general public.
- One thing that I learned from this is that we also should've implemented another section that went more in depth on our technical implementations and what we are going to be using to reach those goals.
- I realized the importance of tying a project to something familiar and appealing to users (like Spotify Wrapped) because it makes the system easier to explain and more engaging to users. However, at the same time, I realized that some things can be made to be better than something else but requires effort to make your product stand out.

## Insights (2)

- Secondly I realized that we need a better intro or pitch for our project. I didn't put as much as I should have into this section because I was thinking we all already know what were doing for our project, but as I was reading your project I found myself going back to the intro and description sections for ideas.
- Auralytics includes features that make the experience fun for the users. I definitely want to add features in our project that make the experience more fun for the users. This could be being able to see species in similar habitats or species that are related to one another.
- Another insight I took away from this review was how important real time data is, with things such as dining hall hours and how busy they are at these times.
- I really like the 'monthly snapshot' idea of Auralytics. I think the VFFD could do something similar, and have a 'most observed species' of the month, or new conservation alerts, which would help the database feel more dynamic rather than static.
- Making our primary system users table a little more descriptive. The description section of the table is a good addition that gives more context for the users.
- Reviewing Auralytics also showed me how the visualizations that my project is planing to provide could be improved. Our project will provide users with visualizations that describe flora, fauna and regions. We should elaborate on this and make our visualizations more descriptive, similar to how Auralytics plans to do their visualizations.
- I also saw how impactful a project can be when it addresses a real life issue. I think our project does a good job with a smaller group of individuals but maybe we can find a way to make it more accessible and wanted by more people.
- I also learned that detailed entity design helps clarify the scope of the project from the beginning. Seeing how they broke down entities like PlayLog and MonthlyReport made me think about adding more details in how I define the entities for my own system to avoid more work later on.
