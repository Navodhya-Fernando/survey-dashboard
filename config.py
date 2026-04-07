import os
from dotenv import load_dotenv

load_dotenv()

# The Sheet ID extracted from your URL
# The corrected Sheet ID
SHEET_ID = os.getenv("SHEET_ID", "1bOh1pXL5if3YISBREngOB7K3Syk2-ElcYVOez4Jopek").strip()
SHEET_NAME = "Form Responses 1"
REFRESH_INTERVAL = 30

COLUMN_MAPPINGS = {
    "Timestamp": "timestamp",
    "What is your Gender?": "gender",
    "What is your Age? ( e.g. 20 )": "age",
    "What year or level are you in?": "year_level",
    "What is your Degree Program?": "degree_program",
    "On average, how much total screen time do you have per day ( including social media , academic work , entertainment , etc.)?": "total_screen_time_daily",
    "On average, how much time do you spend on social media daily? ( Consider all social media apps)": "social_media_time_daily",
    "What are your primary purposes for using social media?": "primary_purpose",
    "Which social media platforms do you use most frequently for academic purposes? (Select all that apply)": "academic_platforms",
    "How often do you use social media while studying?": "use_while_studying",
    "Do you multitask between studying and social media?": "multitask",
    '"Please indicate your average screen time in the following scenarios." [Weekdays (Total screen time)]': "weekday_screen_time",
    '"Please indicate your average screen time in the following scenarios." [Weekends (Total screen time)]': "weekend_screen_time",
    '"Please indicate your average screen time in the following scenarios." [Academic Use]': "academic_use_screen_time",
    '"Please indicate your average screen time in the following scenarios." [Non - Academic Use]': "non_academic_use_screen_time",
    "How many courses did you pass on the first attempt in the last academic year? (Enter an exact number , e.g. 5)": "courses_passed_first_attempt",
    "How satisfied are you with your academic performance?": "academic_satisfaction",
    "Do you believe your social media usage has affected your academic performance?": "perceived_impact",
    "How often do you get distracted by social media while studying?": "distraction_level",
    "How often do you submit assignments close to the deadline due to social media usage?": "deadline_proximity_due_social",
    "In what ways has social media influenced your academic performamce? (Check all that apply)": "influence_ways",
    "What stratergies do you use to manage your social media usage while studying?": "management_strategies",
}