import sqlite3
from datetime import datetime
from config import *

class LifeCompanion:
    # ---------------------------------------------------------------------------- #
    # ------------------------------ INITIALIZATION ------------------------------ #
    # ---------------------------------------------------------------------------- #
    def __init__(self):
        self.health = None
        self.lung_capacity = None
        self.energy = None
        self.disease_risk = None
        self.last_updated = None
        self.name = None

        self.load_from_database()
    

    # ---------------------------------------------------------------------------- #
    # -------------------------------- PROPERTIES -------------------------------- #
    # ---------------------------------------------------------------------------- #
    @property
    def high_risk(self):
        return self.disease_risk >= HIGH_DISEASE_RISK_THRESHOLD
    

    # ---------------------------------------------------------------------------- #
    # ----------------------------------- SPEAK ---------------------------------- #
    # ---------------------------------------------------------------------------- #
    def speak(self, text):
        print(f"{self.name}: {text}")
    

    # ---------------------------------------------------------------------------- #
    # ---------------------------- LOAD FROM DATABASE ---------------------------- #
    # ---------------------------------------------------------------------------- #
    def load_from_database(self):
        def _get_count(cursor):
            cursor.execute("""
                    SELECT COUNT(*)
                    FROM character_stats
                       """)
            return cursor.fetchone()[0]
        
        def _fetch_stats(cursor):
            if _get_count(cursor) < 1:
                return [None, 100, 100, 100, 0, datetime.now()]
            else:
                cursor.execute("""
                        SELECT * 
                        FROM character_stats
                        ORDER BY last_updated DESC
                        LIMIT 1
                        """)
                return cursor.fetchone()
        
        def _set_stats(stats):
            self.health = stats[1]
            self.lung_capacity = stats[2]
            self.energy = stats[3]
            self.disease_risk = stats[4]
            self.last_updated = stats[5]
            self.name = stats[6]
        
        conn = sqlite3.connect(DB)

        _set_stats(stats=_fetch_stats(cursor=conn.cursor()))

        conn.close()
        

    # ---------------------------------------------------------------------------- #
    # ------------------------- CALCULATE HEALTH DECLINE ------------------------- #
    # ---------------------------------------------------------------------------- #
    def calculate_health_decline(self, cigarettes_smoked):
        def _access_risk(damage_dict):
            if self.high_risk:
                for key, _ in damage_dict.items():
                    damage_dict[key] *= 1.5
        
        def _adjust_stats(damage_dict):
            self.health = max(0, self.health - damage_dict['health'])
            self.lung_capacity = max(0, self.lung_capacity - damage_dict['lung'])
            self.energy = max(0, self.energy - damage_dict['energy'])
            self.disease_risk = min(100, self.disease_risk + damage_dict['disease'])
            self.last_updated = datetime.now()

        damage_dict = {
            "health": 0.5 * cigarettes_smoked,
            "lung": cigarettes_smoked,
            "energy": 0.3 * cigarettes_smoked,
            "disease": 0.5 * cigarettes_smoked
        }

        _access_risk(damage_dict)
        _adjust_stats(damage_dict)
        
        return damage_dict['health'], damage_dict['lung'], damage_dict['energy'], damage_dict['disease']
    

    # ---------------------------------------------------------------------------- #
    # ------------------------- CALCULATE HEALTH RECOVERY ------------------------ #
    # ---------------------------------------------------------------------------- #
    def calculate_health_recovery(self, hours_smoke_free):
        def _multiply_dict(recovery_dict):
            for key, _ in recovery_dict.items():
                if hours_smoke_free >= 48:
                    recovery_dict[key] *= 2
                elif hours_smoke_free >= 24:
                    recovery_dict[key] *= 1.75
                elif hours_smoke_free >= 12:
                    recovery_dict[key] *= 1.5
                elif hours_smoke_free >= 6:
                    recovery_dict[key] * 1.25
                else: pass
            return recovery_dict
        
        def _adjust_stats(recovery_dict):
            self.health = min(100, self.health + recovery_dict['health'])
            self.lung_capacity = min(100, self.lung_capacity + recovery_dict['lung'])
            self.energy = min(100, self.energy + recovery_dict['energy'])
            self.disease_risk = max(0, self.disease_risk - recovery_dict['disease'])
            self.last_updated = datetime.now()

        recovery_dict = {
            "health": 0.1 * hours_smoke_free,
            "lung": 0.15 * hours_smoke_free,
            "energy": 0.2 * hours_smoke_free,
            "disease": 0.1 * hours_smoke_free
        }

        recovery_dict = _multiply_dict(recovery_dict)
        _adjust_stats(recovery_dict)
        
    
    # ---------------------------------------------------------------------------- #
    # ----------------------------- GET HEALTH STATUS ---------------------------- #
    # ---------------------------------------------------------------------------- #
    def get_health_status(self):
        def _calculate_health():
            average = (self.health + self.lung_capacity + self.energy) / 3
            health_penalty = 0 if not self.high_risk else 20
            return  max(0, min(100, average + health_penalty))
        
        def _access_health(health):
            if health >= 90:
                return "Thriving"
            elif health >= 70:
                return "Healthy"
            elif health >= 50:
                return "Struggling"
            elif health >= 30:
                return "Very Sick"
            elif health >= 1:
                return "Critical"
            elif health == 0:
                return "Dead"
            
        return _access_health(health=_calculate_health())


    # ---------------------------------------------------------------------------- #
    # ----------------------------- SAVE TO DATABASE ----------------------------- #
    # ---------------------------------------------------------------------------- #
    def save_to_database(self):
        def _insert_to_database(cursor):
            cursor.execute("""
                    INSERT INTO character_stats (current_health, lung_capacity, energy_level, disease_risk, last_updated, name)
                    VALUES (?, ?, ?, ?, ?, ?)
                       """, (self.health, self.lung_capacity, self.energy, self.disease_risk, self.last_updated, self.name))
            
        conn = sqlite3.connect(DB)

        _insert_to_database(cursor=conn.cursor())
        
        conn.commit()
        conn.close()  