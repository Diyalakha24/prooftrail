"""
Hand-written training examples: (claim, passage, label).
label 1 = the passage is about the same fact as the claim
label 0 = the passage is about something else
Add your own examples here to make the model smarter.
"""

EXAMPLES = [
    # Same fact
    ("Sales rose by 12% in March.", "In March, sales increased 12% compared with February.", 1),
    ("The library opens at 8am.", "Doors to the library open at 8am every weekday.", 1),
    ("Most staff prefer working from home.", "A majority of staff said they prefer to work from home.", 1),
    ("The app was launched in 2024.", "The company launched the app in 2024.", 1),
    ("Water usage fell during winter.", "During the winter months, household water usage dropped.", 1),
    ("The budget is R50,000.", "A budget of R50,000 was approved for the project.", 1),
    ("Customers complained about slow delivery.", "The most common customer complaint was slow delivery times.", 1),
    ("Solar panels reduced electricity costs.", "Installing solar panels lowered the monthly cost of electricity.", 1),
    ("The team has five developers.", "Five developers make up the team.", 1),
    ("Exercise improves sleep quality.", "Participants who exercised reported better quality sleep.", 1),
    ("The survey had 300 responses.", "We received 300 responses to the survey.", 1),
    ("Rainfall was below average this year.", "This year the region recorded below average rainfall.", 1),
    ("The server crashed on Friday.", "A server crash occurred on Friday afternoon.", 1),
    ("Students scored higher after tutoring.", "After attending tutoring, student scores were higher.", 1),
    ("The clinic treats about 40 patients a day.", "On a typical day the clinic sees 40 patients.", 1),
    ("Online orders doubled last year.", "Last year the number of online orders doubled.", 1),
    # Different fact
    ("Sales rose by 12% in March.", "The office moved to a new building in March.", 0),
    ("The library opens at 8am.", "The library recently bought new computers.", 0),
    ("Most staff prefer working from home.", "Staff received safety training last month.", 0),
    ("The app was launched in 2024.", "Users can reset a password from the login page.", 0),
    ("Water usage fell during winter.", "The municipality appointed a new manager.", 0),
    ("The budget is R50,000.", "The project kickoff meeting is on Monday.", 0),
    ("Customers complained about slow delivery.", "The warehouse hired two security guards.", 0),
    ("Solar panels reduced electricity costs.", "The roof was repainted last spring.", 0),
    ("The team has five developers.", "The developers use Python and SQL.", 0),
    ("Exercise improves sleep quality.", "The gym is closed on public holidays.", 0),
    ("The survey had 300 responses.", "The survey link was sent by email.", 0),
    ("Rainfall was below average this year.", "Farmers attended a conference in Durban.", 0),
    ("The server crashed on Friday.", "Lunch is provided on Friday.", 0),
    ("Students scored higher after tutoring.", "The campus has a new cafeteria.", 0),
    ("The CEO resigned in June.", "Revenue targets are reviewed every quarter.", 0),
    ("Online orders doubled last year.", "The website uses a blue colour theme.", 0),
]