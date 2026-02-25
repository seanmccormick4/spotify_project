# GP5 Feedback

## Project title

- team26, Auralytics
- team 26 MonthlyWrapped
- Team 26: Auralytics
- Team 26, Auralytics
- Team 26, MonthlyWrapped
- Team 26, Auralytics

## Action(s)

- Although there aren't the typical ModelView @action methods, I see you added the feature to view the top artists and albums. This looks well-designed and provides valuable feedback to users. I can't think of any obvious improvements aside from adding more @actions, but I like the functionalities you've added already.
- I dont think I saw any actions
- I don't see any actions implemented in their code right now. Something they could add would be a way export their spotify wrapped to a file or device to save it for the users.
- No actions exist at the time of review.
- It looks like this works well for what its supposed to do. A naming issue I noticed is that all of the primary keys are in camel case i.e. songID while other fields are with underscores i.e. play_logs, this should be standardized.
- The main action is to get the user's data, which is handled well enough. It might be out of the scope of the project, but the Spotify API might be more powerful and let you do more stuff.

## Chart(s)

- I like that you chose to show the popular genres the user listened to. I think this is exactly what a user would be looking for. If you want to add more charts, it might be nice for users to see how much music they've listened to on specific days over the past month.
- I really liked the pie chart, especially the animation, however some of the colors were the same
- The chart they have right now it to display the different genres the user listen's to, but right now they are just randomizing the data in the chart. They did say they would fix that to have real data in the future. They are using a pie chart so it is easily visible to the user what genres they are listening to the most and the least.
- Chart is functional, but it doesn't get populated with real data yet. This is something that they told our group specifically they will be working on building. The chart displays a distribution of genres that the user has listened to given their Spotify data. It is relevant, their main goal is display useful and interesting information about the user's Spotify listening history. This data would be pretty uninteresting to view on its own (even if it was aggregated), so the chart does a good job of painting a picture about the data.
- The code looks good and functional for a chart, it just took me a second to find where it was because you used a baseview instead of a groupbychartview.  Genre distribution seems like a intuitive chart design for your audience. Seems easy and simple to understand as a pie chart.
- The pie chart looks good, but needs to be paired with the actual data. While I'm biased against pie charts because too many slices muddies everything up, it shows the information well enough.

## Form(s)

- I couldn't find a custom FormView, so I can't comment on this.
- The form was good
- They are using a form to upload their spotify data into the database, and it works how they want and updates their views and database with the correct data. I don't think there is anything to improve with their form. I really liked the layout and style for it, and they said it works how it should.
- Their main form is one to upload Spotify listening history data to then be analyzed by the program. The form is aesthetically pleasing and functions as intended, but I do wish that the file selection operation wasn't the default one that the browser provides. It appears they've made a file selection UI that looks nice, but it might be unused? Weirdly enough, it does not appear as if they use WTForms to construct the form (I can't find a WTForms class), so data validation occurs directly in their form submission logic. For the one input to the form (the file), they do a good amount of error checking. They check that it exists, that it's a JSON file, and that it's the actual JSON file that they want (the one with Spotify data in it).
- I may have just missed it but I could not find a form.
- The form depends on you following a tutorial to download and then upload a JSON file. This works as expected, but is somewhat clunky. How complicated is the API to use; could you refactor this form to cut out the middleman and use the API?

## Code Quality

- The website is easy to navigate. I don't think users will have issues finding what they want. I appreciate the clear instructions on pages that would otherwise be confusing. However, in the final version, it would make more sense to name your "Actions" dropdown menu "Upload". Your naming also seems reasonable. Your "upload data" page looks great, your about page still needs images.
- Refactor your views into multiple files
- I like how its well ordered
- The code they have for the form looks very thought out and it thinks of everything that a user could do to catch errors and make sure it is working properly. Something they should definitely do to make the code more readable is split up their views file into a folder and have a file for forms, charts, etc. It would definitely make the code a lot easier to read since they have a lot in the views file.
- The team has not done the refactor that was proposed by the professors, but hopefully that will come when they add more forms, actions, and charts. Besides this, the file structure is identical to profs and is therefore easy to navigate. I do not have any concerns with function, variable, or class names. The logic for uploading the data from the JSON file is very clean, especially for something that's basically just data validation. On the other hand, there are many instances in the project where import statements are localized to certain blocks. While I don't want to rule it out as bad practice for certain, I don't really see the benefits of doing this over importing at global level. Additionally, as encouraged by the professors for GP5, I would recommend breaking out forms, actions, and charts into their own files. It will become a lot easier to manage if there are almost a dozen of each in the final project.
- It was easy to navigate but it would be better if you had your charts in a different file like charts.py. As I said previously in the first question some of the variables are in different formats.  The generate_monthly_report function seems like pretty well written code.  Some code that could be simplified are the "clear" functions, a lot of them are nearly identical and could all be made into one helper function.
- The code is readable; the models.py file is particularly clean. For views.py, you might want to move all your import statements to the top of the file for readability's sake.
