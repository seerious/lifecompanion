DB = 'lifeCompanion.db'

# ---------------------------------- COLUMNS --------------------------------- #
CATEGORY_HEADINGS = ["♥ Health", "∩ Lung Capacity", "≡ Energy Level", "▲ Disease Risk"]
DAMAGE_COLUMNS = ['Health Damage', 'Lung Damage', 'Energy Damage', 'Disease Risk']

# ----------------------------------- MENUS ---------------------------------- #
MENU_MAIN = [f"{'Check on Your Companion':<40} (◕‿◕)", 
               f"{'Log Cigarette(s) Smoked':<40} [###]", 
               f"{'Mark Craving Resisted':<40} <!>", 
               f"{'View Progress and Milestones':<40} [=====>    ]", 
               f"{'Recovery Timeline':<40} |--o--|", 
               f"{'Settings':<40} {'{*}'}", 
               f"{'Exit':<40} [X]"]

MENU_SETTINGS = ["[i] View Current Profile", 
                 "[~] Update Baseline", 
                 "[$] Update Cost per Pack", 
                 "[^] Reset Quit Date", 
                 "[!] Reset Companion", 
                 "[<-] Return to Main Menu"]

# ------------------------------- DICTIONARIES ------------------------------- #
DEFAULT_MILESTONE = {'20_minutes': 'Heart rate drops'}

RECOVERY_DICT = {
        "20_minutes": "Heart rate drops",
        "12_hours": "Carbon monoxide levels normalize",
        "2_weeks": "Circuation improves",
        "3_months": "Lung function increases",
        "1_year": "Heart disease risk drops by half",
        "5_years": "Stroke risk reduced"
    }

# --------------------------------- HEADINGS --------------------------------- #
HEADING_COMPANION_STATS = "Companion Stats"
HEADING_CURRENT_USER = "Current User Profile"
HEADING_MAIN_MENU = "Main Menu"
HEADING_RECOVERY = "Recovery Timeline"
HEADING_RESET_COMPANION = "Reset Companion"
HEADING_RESET_DATE = "Reset Quit Date"
HEADING_SETTINGS = "Settings"
HEADING_UPDATE_BASELINE = "Update Baseline"
HEADING_UPDATE_COST = "Update Cost of Pack"

# -------------------------------- SUBHEADINGS ------------------------------- #
SUBHEADING_FACTS = "FACTS"
SUBHADING_CURRENT_MILESTONES = "CURRENT MILESTONE(S)"
SUBHEADING_NEXT_MILESTONE = "NEXT MILESTONE"

# ---------------------------------- SUCCESS --------------------------------- #
SUCCESS_COMPANION_RESET = "\nCompanion reset to perfect health"

# ---------------------------------- PROMPTS --------------------------------- #
PROMPT_LOG_CIGARETTES = "Enter number of cigarettes to log: "
PROMPT_NOTES = "Any notes (optional): "
PROMPT_TRIGGER = "What triggered the craving(s) (optional): "

# ---------------------------------- FORMATS --------------------------------- #
TIME_FORMAT_MILLI = "%Y-%m-%d %H:%M:%S.%f"

# ---------------------------------- ERRORS ---------------------------------- #
INVALID = "Invalid Selection"

# ---------------------------------- VALUES ---------------------------------- #
HIGH_DISEASE_RISK_THRESHOLD = 70