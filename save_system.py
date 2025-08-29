"""
save_system.py - Save and load functionality for game progress
"""

import json
import os
from datetime import datetime

class SaveSystem:
    SAVE_DIR = "saves"
    
    @staticmethod
    def ensure_save_dir():
        """Create the save directory if it doesn't exist"""
        if not os.path.exists(SaveSystem.SAVE_DIR):
            os.makedirs(SaveSystem.SAVE_DIR)
    
    @staticmethod
    def get_save_files():
        """Get list of all save files"""
        SaveSystem.ensure_save_dir()
        saves = []
        for file in os.listdir(SaveSystem.SAVE_DIR):
            if file.endswith(".json"):
                saves.append(file)
        return sorted(saves)
    
    @staticmethod
    def save_game(game_state, slot_name="autosave"):
        """Save the game state to a file"""
        SaveSystem.ensure_save_dir()
        
        # Convert game state to dictionary
        save_data = {
            "player_name": game_state.player_name,
            "ml_name": game_state.ml_name,
            "ml_trust": game_state.ml_trust,
            "bunny_affection": game_state.bunny_affection,
            "bunny_points": game_state.bunny_points,
            "bunny_upgrades": [upgrade.name for upgrade in game_state.bunny_upgrades],
            "mission_success": game_state.mission_success,
            "relationship": game_state.relationship.name,
            "inventory": game_state.inventory,
            "choices_made": game_state.choices_made,
            "met_riven": game_state.met_riven,
            "met_soren": game_state.met_soren,
            "met_dorian": game_state.met_dorian,
            "met_zane": game_state.met_zane,
            "met_nyx": game_state.met_nyx,
            "learned_about_nyx": game_state.learned_about_nyx,
            "marriage_proposal": game_state.marriage_proposal,
            "married": game_state.married,
            "has_children": game_state.has_children,
            "current_mission": game_state.current_mission,
            "completed_missions": game_state.completed_missions,
            "unlocked_data": game_state.unlocked_data,
            "intimacy_level": game_state.intimacy_level,
            "save_date": datetime.now().isoformat()
        }
        
        # Write to file
        filename = f"{SaveSystem.SAVE_DIR}/{slot_name}.json"
        with open(filename, 'w') as f:
            json.dump(save_data, f, indent=2)
        
        return True
    
    @staticmethod
    def load_game(slot_name="autosave"):
        """Load a game state from a file"""
        from game_engine import GameState, RelationshipLevel, BunnyUpgrade
        
        filename = f"{SaveSystem.SAVE_DIR}/{slot_name}.json"
        
        if not os.path.exists(filename):
            return None
        
        try:
            with open(filename, 'r') as f:
                save_data = json.load(f)
            
            # Create new game state
            game_state = GameState(save_data["player_name"], save_data["ml_name"])
            
            # Restore all attributes
            game_state.ml_trust = save_data["ml_trust"]
            game_state.bunny_affection = save_data["bunny_affection"]
            game_state.bunny_points = save_data["bunny_points"]
            game_state.bunny_upgrades = [BunnyUpgrade[upgrade_name] for upgrade_name in save_data["bunny_upgrades"]]
            game_state.mission_success = save_data["mission_success"]
            game_state.relationship = RelationshipLevel[save_data["relationship"]]
            game_state.inventory = save_data["inventory"]
            game_state.choices_made = save_data["choices_made"]
            game_state.met_riven = save_data["met_riven"]
            game_state.met_soren = save_data["met_soren"]
            game_state.met_dorian = save_data["met_dorian"]
            game_state.met_zane = save_data["met_zane"]
            game_state.met_nyx = save_data["met_nyx"]
            game_state.learned_about_nyx = save_data["learned_about_nyx"]
            game_state.marriage_proposal = save_data["marriage_proposal"]
            game_state.married = save_data["married"]
            game_state.has_children = save_data["has_children"]
            game_state.current_mission = save_data["current_mission"]
            game_state.completed_missions = save_data["completed_missions"]
            game_state.unlocked_data = save_data["unlocked_data"]
            game_state.intimacy_level = save_data["intimacy_level"]
            
            return game_state
            
        except Exception as e:
            print(f"Error loading save file: {e}")
            return None
    
    @staticmethod
    def delete_save(slot_name):
        """Delete a save file"""
        filename = f"{SaveSystem.SAVE_DIR}/{slot_name}.json"
        if os.path.exists(filename):
            os.remove(filename)
            return True
        return False