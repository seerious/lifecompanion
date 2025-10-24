import random
import sqlite3

from datetime import datetime

from config import *
from database import *
from dialog import *
from lifeCompanion import LifeCompanion


# ---------------------------------------------------------------------------- #
# ------------------------------ SHOW MAIN MENU ------------------------------ #
# ---------------------------------------------------------------------------- #
def show_main_menu(companion):
    def _print_art(companion, art):
        print(f"\n{companion.name}: {art}")

    status = companion.get_health_status()

    clear_screen()

    print_heading(HEADING_MAIN_MENU)    
    print_menu(MENU_MAIN)
    _print_art(companion, art=get_health_art(status))
    
    companion.speak(random.choice(avatar_dialogue_main_menu[status]))


# ---------------------------------------------------------------------------- #
# ------------------------------- DISPLAY STATS ------------------------------ #
# ---------------------------------------------------------------------------- #
def display_stats(companion):
    def _stat_line(label, value, bar_chart="=", width=20):
        filled = int((value / 100) * width)
        bar = bar_chart * filled + "-" * (width - filled)
        
        return f"{label:<15} | [{bar}] {value:.1f}"
    
    def _print_stat_lines(categories, stats):
        for i, cat in enumerate(categories):
            print(_stat_line(cat, stats[i]))
    
    def _print_status(companion):
        print(f"Status: {companion.get_health_status()}\n")
       
    print_heading(HEADING_COMPANION_STATS)
    _print_status(companion)
    _print_stat_lines(categories=CATEGORY_HEADINGS, stats=[companion.health, companion.lung_capacity, companion.energy, companion.disease_risk])


# ---------------------------------------------------------------------------- #
# ---------------------------- CHECK ON COMPANION ---------------------------- #
# ---------------------------------------------------------------------------- #
def check_on_companion(companion):
    clear_screen()

    display_stats(companion)
    companion.speak(random.choice(checkup_dialogue[companion.get_health_status()]))
    press_enter_to_continue()


# ---------------------------------------------------------------------------- #
# ------------------------------- LOG CIGARETTE ------------------------------ #
# ---------------------------------------------------------------------------- #
def log_cigarette(companion):
    def _display_damage_report(decline_stats):
        print_heading("Companion Damage Report")
        
        for i, col in enumerate(DAMAGE_COLUMNS):
            print(f"{col:<15}: {decline_stats[i]}")
    
    def _insert_log_to_database(number_of_cigarettes, trigger, notes):
        conn = sqlite3.connect(DB)
        cursor = conn.cursor()

        cursor.execute("""
                    INSERT INTO smoke_logs (timestamp, cigarette_count, trigger, notes)
                    VALUES (?, ?, ?, ?)
                    """, (datetime.now(), number_of_cigarettes, trigger if trigger else None, notes if notes else None))

        conn.commit()
        conn.close()

    clear_screen()

    number_of_cigarettes = collect_number(PROMPT_LOG_CIGARETTES, must_be_positive=True)    
    trigger = input(PROMPT_TRIGGER).strip()
    notes= input(PROMPT_NOTES).strip()

    _insert_log_to_database(number_of_cigarettes, trigger, notes)
    _display_damage_report(companion.calculate_health_decline(number_of_cigarettes))
    companion.save_to_database()

    companion.speak("\n" + random.choice(avatar_reactions[companion.get_health_status()]))
    press_enter_to_continue()


# ---------------------------------------------------------------------------- #
# --------------------------- MARK CRAVING RESISTED -------------------------- #
# ---------------------------------------------------------------------------- #
def mark_craving_resisted(companion):
    def _insert_log_to_database(trigger):
        conn = sqlite3.connect(DB)
        cursor = conn.cursor()

        cursor.execute("""
                INSERT INTO smoke_logs (timestamp, cigarette_count, trigger, notes)
                VALUES (?, ?, ?, ?)
                    """, (datetime.now(), 0, trigger if trigger else None, "Craving Resisted"))
        
        conn.commit()
        conn.close()
    
    def _companion_health_boost(companion):
        companion.health = max(100, companion.health + 0.5)
        companion.save_to_database()

    clear_screen()

    trigger = input(PROMPT_TRIGGER).strip()

    _insert_log_to_database(trigger)
    _companion_health_boost(companion)

    companion.speak(random.choice(resist_dialogue[companion.get_health_status()]))
    press_enter_to_continue()

   
# ---------------------------------------------------------------------------- #
# ------------------------------- VIEW PROGRESS ------------------------------ #
# ---------------------------------------------------------------------------- #
def view_progress():
    def _fetch_user(cursor):
        cursor.execute("""
            SELECT *
            FROM user_profiles
            ORDER BY created_at DESC
            LIMIT 1
                   """)
        return cursor.fetchone()
    
    def _fetch_log_count(cursor):
        cursor.execute("""
            SELECT COUNT(*)
            FROM smoke_logs
                   """)
        return cursor.fetchone()[0]
    
    def _fetch_resisted(cursor):
        cursor.execute("""
                SELECT *
                FROM smoke_logs
                WHERE cigarette_count = 0
                   """)
        return len(cursor.fetchmany())
    
    def _diplay_progress(total_smoke_count, cigarettes_resisted, success_rate, cigarettes_not_smoked, money_saved):
        print_heading("🎉🎉 Progress and Milestones 🎉🎉")

        print(f"{'Total cigarettes since quit date:':<40} {total_smoke_count} cigarettes")
        print(f"{'Total number of cigarettes resisted:':<40} {cigarettes_resisted}")
        print(f"{'Resistance success rate:':<40} {(success_rate*100):.2f}%")
        print(f"{'Number of cigarettes not smoked:':<40} {cigarettes_not_smoked} cigarettes")
        print(f"{'Total money saved:':<40} ${money_saved:.2f}")

    clear_screen()

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    user = _fetch_user(cursor)
    total_smoke_count = _fetch_log_count(cursor)
    cigarettes_resisted = _fetch_resisted(cursor)
    
    conn.close()
    
    success_rate = cigarettes_resisted / user[2]
    
    quit_start_date = datetime.strptime(user[3], TIME_FORMAT_MILLI)
    number_of_days = (datetime.now() - quit_start_date).days
    
    expected_number_of_smokes = number_of_days * user[2]
    cigarettes_not_smoked = max(0, expected_number_of_smokes - total_smoke_count)
    
    cigarettes_saved = cigarettes_not_smoked / user[5]
    money_saved = max(0, cigarettes_saved * user[4])

    _diplay_progress(total_smoke_count, cigarettes_resisted, success_rate, cigarettes_not_smoked, money_saved)

    press_enter_to_continue()

# ---------------------------------------------------------------------------- #
# -------------------------- SHOW RECOVERY TIMELINE -------------------------- #
# ---------------------------------------------------------------------------- #
def show_recovery_timeline():
    def _fetch_time_of_last_smoke():
        conn = sqlite3.connect(DB)
        cursor = conn.cursor()

        cursor.execute("""
                    SELECT timestamp
                    FROM smoke_logs
                    ORDER BY timestamp DESC
                    LIMIT 1
                    """)
        time_of_last_smoke = cursor.fetchone()[0]
        conn.close()

        return time_of_last_smoke

    def _set_current_milestones(time_since_last_smoke, current_milestones={}):
        if time_since_last_smoke >= (24 / 60) * 20: current_milestones["20_minutes"] = "Heart rate drops"
        if time_since_last_smoke >= 0.5: current_milestones['12_hours'] = "Carbon monoxide levels normalize"
        if time_since_last_smoke >= 14: current_milestones['2_weeks'] = "Circulation improves"
        if time_since_last_smoke >= 90: current_milestones['3_months'] = "Lung function increases"
        if time_since_last_smoke >= 365: current_milestones['1_year'] = "Heart disease risk drops by half"
        if time_since_last_smoke >= 365 * 5: current_milestones['5_years'] = "Stroke risk reduced"
        return current_milestones

    def _set_next_milestone(current_milestones, RECOVERY_DICT):
        if str(list(DEFAULT_MILESTONE.keys())[0]) not in current_milestones:
            return DEFAULT_MILESTONE
        else:
            for time in list(RECOVERY_DICT.keys()):
                if time not in current_milestones:
                    return {time: RECOVERY_DICT[time]}
    
    def _display_facts(recovery_dict):
        for time, fact in recovery_dict.items():
            time_str = time.replace("_", " ")
            print(f"{f'After {time_str}:':<20} {fact}")
    
    def _print_current_milestones(current_milestones):
        if not current_milestones:
            print("No current milestones achieved.")
        else:
            print_milestone_dict(current_milestones)

    
    clear_screen()

    time_of_last_smoke = datetime.strptime(_fetch_time_of_last_smoke(), TIME_FORMAT_MILLI)
    time_since_last_smoke = (datetime.now() - time_of_last_smoke).days

    current_milestones = _set_current_milestones(time_since_last_smoke)
    next_milestone = _set_next_milestone(current_milestones, RECOVERY_DICT)

    print_heading(HEADING_RECOVERY)
    
    print_subheading(SUBHEADING_FACTS)
    _display_facts(RECOVERY_DICT)
    
    print_subheading(SUBHADING_CURRENT_MILESTONES)
    _print_current_milestones(current_milestones)

    print_subheading(SUBHEADING_NEXT_MILESTONE)
    print_milestone_dict(next_milestone)
    
    press_enter_to_continue()


# ---------------------------------------------------------------------------- #
# --------------------------- VIEW CURRENT PROFILE --------------------------- #
# ---------------------------------------------------------------------------- #
def view_current_profile():
    def _fetch_user():
        conn = sqlite3.connect(DB)
        cursor = conn.cursor()

        cursor.execute("""
                SELECT *
                FROM user_profiles
                ORDER BY created_at DESC
                LIMIT 1
                   """)
        user = cursor.fetchone()
        conn.close()
        return user
    
    def _print_user_stats(user):
        print(f"{'Username:':<20} {user[1]}")
        print(f"{'Baseline:':<20} {user[2]} cigarettes per day")
        print(f"{'Quit Date:':<20} {user[3].split()[0]}")
        print(f"{'Cost per pack:':<20} ${user[4]}")
        print(f"{'Cigarettes per pack:':<20} {user[5]} cigarettes")
        print(f"{'Created at:':<20} {user[6].split()[0]}")

    clear_screen()

    print_heading(HEADING_CURRENT_USER)
    _print_user_stats(user=_fetch_user())

    press_enter_to_continue()
    


# ---------------------------------------------------------------------------- #
# ------------------------------ UPDATE BASELINE ----------------------------- #
# ---------------------------------------------------------------------------- #
def update_baseline():
    def _fetch_old_baseline(cursor):
        cursor.execute("""
                SELECT cigarettes_per_day_baseline
                FROM user_profiles
                ORDER BY created_at DESC
                LIMIT 1
                   """)
        return  cursor.fetchone()[0]
    
    def _collect_new_baseline(old_baseline):
        print(f"{'Current Baseline:':<12} {old_baseline}")
        return collect_number(f"{'New Baseline:':<12}: ", must_be_positive=True)
    
    def _update_baseline(cursor, new_baseline):
        cursor.execute("""
                UPDATE user_profiles
                SET cigarettes_per_day_baseline = ?
                   """, (new_baseline,))
    
    def _success(new_baseline):
        print(f"\nBaseline updated to: {new_baseline} cigarettes per day")

    print_heading(HEADING_UPDATE_BASELINE)

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    new_baseline =  _collect_new_baseline(old_baseline=_fetch_old_baseline(cursor))

    _update_baseline(cursor, new_baseline)

    conn.commit()
    conn.close()

    _success()


# ---------------------------------------------------------------------------- #
# ---------------------------- UPDATE COST OF PACK --------------------------- #
# ---------------------------------------------------------------------------- #
def update_cost_per_pack():
    def _fetch_old_cost(cursor):
        cursor.execute("""
                SELECT cost_per_pack
                FROM user_profiles
                ORDER BY created_at
                LIMIT 1
                   """)
        return cursor.fetchone()[0]
    
    def _collect_new_cost(old_cost):
        print(f"\n{'Old cost per pack:':<25} ${old_cost:.2f}")
        return collect_number(f"{'New cost per pack:':<25} $", is_float=True, must_be_positive=True)

    def _update_cost(cursor, new_cost):
        cursor.execute("""
                UPDATE user_profiles
                SET cost_per_pack = ?
                   """, (new_cost, ))
    
    def _success(new_cost):
        print(f"\nCost per pack updated to ${new_cost:.2f}")

    print_heading(HEADING_UPDATE_COST)
    
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    new_cost = _collect_new_cost(old_cost=_fetch_old_cost(cursor))

    _update_cost(cursor, new_cost)

    conn.commit()
    conn.close()
    
    _success(new_cost)


# ---------------------------------------------------------------------------- #
# ------------------------------ RESET QUIT DATE ----------------------------- #
# ---------------------------------------------------------------------------- #
def reset_quit_date():
    def _fetch_old_date(cursor):
        cursor.execute("""
                SELECT quit_start_date
                FROM user_profiles
                ORDER BY created_at DESC
                LIMIT 1
                   """)
        return cursor.fetchone()[0]
    
    def _collect_new_date(old_start_date):
        print(f"\nOld quit date: {old_start_date}")
        return input("New quit date (YYYY-MM-DD): ")
    
    def _update_date(cursor, new_start_date):
        cursor.execute("""
                UPDATE user_profiles
                SET quit_start_date = ?
                   """, (new_start_date,))
    
    def _success(new_start_date):
        print(f"\nStart date for quitting updated to {new_start_date}")

    print_heading(HEADING_RESET_DATE)
    
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    new_start_date = _collect_new_date(old_start_date=_fetch_old_date(cursor))

    _update_date(cursor, new_start_date)
    
    conn.commit()
    conn.close()

    _success()


# ---------------------------------------------------------------------------- #
# ------------------------------ RESET COMPANON ------------------------------ #
# ---------------------------------------------------------------------------- #
def reset_companion(companion):
    def _confirm():
        return input("Are you sure you want to reset your companion (y/n): ").lower() == "y"
    
    print_heading(HEADING_RESET_COMPANION)
    
    if _confirm():
        companion.health = 100
        companion.lung_capacity = 100
        companion.energy = 100
        companion.disease_risk = 0
        companion.save_to_database()
        print(SUCCESS_COMPANION_RESET)

        press_enter_to_continue()


# ---------------------------------------------------------------------------- #
# --------------------------------- SETTINGS --------------------------------- #
# ---------------------------------------------------------------------------- #
def settings(companion):
    options = MENU_SETTINGS

    while True:
        clear_screen()
        
        print_heading(HEADING_SETTINGS)
        print_menu(options)

        choice = collect_choice()

        match choice:
            case '0': break
            case '1': view_current_profile()
            case '2': update_baseline()
            case '3': update_cost_per_pack()
            case '4': reset_quit_date()
            case '5': reset_companion(companion)
            case _: print(INVALID)


# ---------------------------------------------------------------------------- #
# ------------------------------ HEALTH RECOVERY ----------------------------- #
# ---------------------------------------------------------------------------- #
def health_recovery(companion):
    def _recover(hours_past):
        companion.calculate_health_recovery(hours_past)
        companion.save_to_database()

    last_updated = datetime.strptime(companion.last_updated, TIME_FORMAT_MILLI)
    hours_past = datetime.now().hour - last_updated.hour

    if hours_past != 0:
        _recover(hours_past)


# ---------------------------------------------------------------------------- #
# ----------------------------------- MAIN ----------------------------------- #
# ---------------------------------------------------------------------------- #
def main():
    initialize_database()

    exists = check_user_exists()
    
    if not exists:
        setup_new_user()

    companion = LifeCompanion()
    health_recovery(companion)
    
    while True:
        show_main_menu(companion)

        choice = collect_choice()

        match choice:
            case '0': break
            case '1': check_on_companion(companion)
            case '2': log_cigarette(companion)
            case '3': mark_craving_resisted(companion)
            case '4': view_progress()
            case '5': show_recovery_timeline()
            case '6': settings(companion)
            case _: print(INVALID)

if __name__ == "__main__":
    main()

    