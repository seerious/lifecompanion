import sqlite3
from datetime import datetime
from helpers import *
from config import DB


# ---------------------------------------------------------------------------- #
# ---------------------------- INITIALIZE DATABASE --------------------------- #
# ---------------------------------------------------------------------------- #
def initialize_database():
   print_heading("Initializing Database")

   conn = sqlite3.connect(DB)
   cursor = conn.cursor()

   # ------------------------------- SETUP TABLES ------------------------------- #
   # User Profiles
   cursor.execute("""
                CREATE TABLE IF NOT EXISTS user_profiles (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   username TEXT NOT NULL,
                   cigarettes_per_day_baseline INTEGER NOT NULL,
                   quit_start_date DATETIME,
                   cost_per_pack REAL NOT NULL,
                   cigarettes_per_pack INTEGER DEFAULT 25,
                   created_at DATETIME)
                   """)

   # Smoke Logs 
   cursor.execute("""
                CREATE TABLE IF NOT EXISTS smoke_logs (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   timestamp DATETIME,
                   cigarette_count INTEGER DEFAULT 0,
                   trigger TEXT,
                   notes TEXT)
                   """)

   # Character Stats 
   cursor.execute("""
                CREATE TABLE IF NOT EXISTS character_stats (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   current_health INTEGER NOT NULL CHECK (current_health >= 0 AND current_health <= 100),
                   lung_capacity INTEGER NOT NULL CHECK (lung_capacity >= 0 AND lung_capacity <= 100),
                   energy_level INTEGER NOT NULL CHECK (energy_level >= 0 AND energy_level <= 100),
                   disease_risk INTEGER NOT NULL CHECK (disease_risk >= 0 AND disease_risk <= 100),
                   last_updated DATETIME NOT NULL,
                   name STRING NOT NULL)
                   """)

   # Milestones 
   cursor.execute("""
                  CREATE TABLE IF NOT EXISTS milestones (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   milestone_type TEXT NOT NULL,
                   achieved_date DATETIME NOT NULL,
                   reward_unlocked TEXT NOT NULL)
                   """)
    
   conn.commit()
   conn.close()

   # Success
   print("\nDatabase initialized successfully.")


# ---------------------------------------------------------------------------- #
# ------------------------------ SETUP NEW USER ------------------------------ #
# ---------------------------------------------------------------------------- #
def setup_new_user():
   # Greeting
   print_heading(" Welcome To Life Companion!")
   print("Welcome! Let's set up your profile and meet your companion.")

   # Collect User Stats
   username = collect_name("\nEnter username: ", "Username cannot be blank.")
   daily_cigarette_count = collect_number("Enter current number of daily cigarettes (Approximately): ")
   cost_per_pack = collect_number("Enter cost per pack of cigarettes: $", is_float=True)
   
   print("\nWhen would you like to start your quit journey?")
   quit_date_str = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    
   if quit_date_str:
      start_quit_date = datetime.strptime(quit_date_str, "%Y-%m-%d")
   else:
      start_quit_date = datetime.now()

   conn = sqlite3.connect(DB)
   cursor = conn.cursor()

   # Save User Stats
   cursor.execute("""
               INSERT INTO user_profiles (username, cigarettes_per_day_baseline, cost_per_pack, quit_start_date, created_at)
               VALUES(?, ?, ?, ?, ?)
                  """, (username, daily_cigarette_count, cost_per_pack, start_quit_date, datetime.now()))
   
   user_id = cursor.lastrowid

   # Companion Name and Stats
   companion_name = collect_name('Enter name for your companion: ', "Companion name cannot be blank.")
   initial_health = max(30, 100 - (daily_cigarette_count * 2))
   initial_lung = max(20, 100 - (daily_cigarette_count * 3))
   initial_energy = max(25, 100 - (daily_cigarette_count * 2.5))
   initial_disease_risk = min(80, daily_cigarette_count * 3)

   # Save Companion
   cursor.execute("""
               INSERT INTO character_stats (current_health, lung_capacity, energy_level, disease_risk, last_updated, name)
               VALUES (?, ?, ?, ?, ?, ?)
                  """, (initial_health, initial_lung, initial_energy, initial_disease_risk, datetime.now(), companion_name))
   conn.commit()
   conn.close()

   # Success
   print(f"\nUser {username} added successfully. Welcome!")
   print(f"Your new companion {companion_name} has been born! They're waiting to meet you.")

   return user_id


# ---------------------------------------------------------------------------- #
# ------------------------------ GET USER STATS ------------------------------ #
# ---------------------------------------------------------------------------- #
def get_user_stats(username=None):
   conn = sqlite3.connect(DB)
   cursor = conn.cursor()

   # If username provided select username
   if username:
      cursor.execute("""
               SELECT *
               FROM user_profiles
               WHERE username = ?
                  """, (username,))
   else: # Else select most recently created profile
      cursor.execute("""
               SELECT * 
               FROM user_profile
               ORDER BY created_at DESC
               LIMIT 1
                     """)
   
   user_data =  cursor.fetchone() # Fetch user data

   # If no user data return
   if not user_data:
      conn.close()
      return None
   
   # Get character data
   cursor.execute("""
               SELECT *
               FROM character_stats
               ORDER_BY last_updated DESC
               LIMIT 1
                  """)
   
   character_data = cursor.fetchone()

   # Return user and character data
   return {
      'user': user_data,
      'character': character_data
   }


# ---------------------------------------------------------------------------- #
# ----------------------------- CHECK USER EXISTS ---------------------------- #
# ---------------------------------------------------------------------------- #
def check_user_exists():
   conn = sqlite3.connect(DB)
   cursor = conn.cursor()

   cursor.execute("SELECT COUNT(*) FROM user_profiles") # Count number of profiles
   count = cursor.fetchone()[0]

   conn.close()
   return count > 0 # Count = 0 No users else created users present


    
    
    


