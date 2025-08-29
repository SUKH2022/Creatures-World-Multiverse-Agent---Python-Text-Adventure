"""
game_engine.py - Enhanced core game engine with Bunny upgrade system and save functionality
"""

import time
import random
from enum import Enum
from save_system import SaveSystem

# Import all missions
from missions import (
    mission_1_spider_venom,
    mission_2_echo_of_ceo, 
    mission_3_gala_of_lies,
    mission_4_amnesiac_heir,
    mission_5_rival_companies,
    mission_6_bodyguard,
    mission_7_double_agent,
    mission_8_auction,
    mission_9_hacktivist,
    mission_10_island,
    mission_11_fantasy_king,
    mission_12_idol_rivalry,
    mission_13_superhero,
    mission_14_regency_romance,
    mission_15_post_apocalyptic,
    mission_16_wizards_apprentice,
    mission_17_detectives_partner,
    mission_18_virtual_reality,
    mission_19_chef,
    mission_20_time_traveler
)

class RelationshipLevel(Enum):
    STRANGERS = 0
    ACQUAINTANCES = 1
    FRIENDS = 2
    CLOSE_FRIENDS = 3
    SOMETHING_MORE = 4
    PARTNERS = 5
    MARRIED = 6
    FAMILY = 7

class BunnyUpgrade(Enum):
    TELEPATHY = "Telepathy - Read surface thoughts of characters"
    HACKING = "Hacking - Bypass security systems"
    DATABASE = "Database Access - Unlock character information"
    CLOAKING = "Cloaking - Become invisible for short periods"
    TIME_DILATION = "Time Dilation - Slow down time briefly"
    EMOTION_SENSE = "Emotion Sense - Detect true emotions of characters"

class GameState:
    def __init__(self, player_name, ml_name):
        self.player_name = player_name
        self.ml_name = ml_name
        self.ml_trust = 0
        self.bunny_affection = 10
        self.bunny_points = 0
        self.bunny_upgrades = []
        self.mission_success = False
        self.relationship = RelationshipLevel.STRANGERS
        self.inventory = []
        self.choices_made = []
        self.met_riven = False
        self.met_soren = False
        self.met_dorian = False
        self.met_zane = False
        self.met_nyx = False
        self.learned_about_nyx = False
        self.marriage_proposal = False
        self.married = False
        self.has_children = False
        self.current_mission = 1
        self.completed_missions = []
        self.unlocked_data = {
            "kaelen_profile": False,
            "kaelen_motivations": False,
            "system_purpose": False,
            "family_secrets": False
        }
        self.intimacy_level = 0
        
    def update_relationship(self):
        if self.ml_trust >= 70:
            self.relationship = RelationshipLevel.FAMILY
        elif self.ml_trust >= 60:
            self.relationship = RelationshipLevel.MARRIED
        elif self.ml_trust >= 50:
            self.relationship = RelationshipLevel.PARTNERS
        elif self.ml_trust >= 30:
            self.relationship = RelationshipLevel.SOMETHING_MORE
        elif self.ml_trust >= 20:
            self.relationship = RelationshipLevel.CLOSE_FRIENDS
        elif self.ml_trust >= 10:
            self.relationship = RelationshipLevel.FRIENDS
        elif self.ml_trust >= 5:
            self.relationship = RelationshipLevel.ACQUAINTANCES
        else:
            self.relationship = RelationshipLevel.STRANGERS
            
    def has_upgrade(self, upgrade):
        return upgrade in self.bunny_upgrades
            
    def add_bunny_points(self, points):
        self.bunny_points += points
        type_text(f"BUNNY: Gained {points} upgrade points! Total: {self.bunny_points}")
        
    def unlock_data(self, data_key):
        self.unlocked_data[data_key] = True
        type_text(f"BUNNY: Data unlocked: {data_key.replace('_', ' ').title()}!")
        
    def save(self, slot_name="autosave"):
        """Save the current game state"""
        return SaveSystem.save_game(self, slot_name)

def type_text(text, delay=0.03):
    """Print text with a typewriter effect"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def print_separator():
    print("\n" + "="*60 + "\n")

def make_choice(prompt, options):
    """Present the player with choices and return their selection"""
    print_separator()
    type_text(prompt)
    
    for i, option in enumerate(options, 1):
        type_text(f"{i}. {option}")
    
    while True:
        try:
            choice = int(input("\nEnter your choice (1-" + str(len(options)) + "): "))
            if 1 <= choice <= len(options):
                print_separator()
                return choice
            else:
                type_text("Please enter a valid number.")
        except ValueError:
            type_text("Please enter a number.")

def get_player_info():
    """Get player customization information"""
    print_separator()
    type_text("CREATURES WORLD: MULTIVERSE AGENT")
    type_text("Personalization Setup")
    print_separator()
    
    player_name = input("Enter your name: ").strip()
    if not player_name:
        player_name = "Anya"
    
    # Bunny's playful suggestion
    print_separator()
    type_text("🐇 BUNNY: Hoppity hop, Host! Let's talk romance options!", 0.04)
    type_text("🐇 BUNNY: As your adorable system companion, I should mention...", 0.04)
    type_text("🐇 BUNNY: This trial version has WAY more content with Kaelen!", 0.04)
    type_text("🐇 BUNNY: The other routes are still being nibbled on by us bunnies!", 0.04)
    type_text("🐇 BUNNY: For the fullest experience, maybe hop with the CEO first? 🐰", 0.04)
    print_separator()
    
    type_text("\nChoose your Main Love Interest:")
    ml_choice = make_choice("Who will be your romantic interest in the story?", [
        "Kaelen (CEO) - RECOMMENDED FOR TRIAL",
        "Riven (Security Chief) - LIMITED CONTENT",
        "Soren (Researcher) - LIMITED CONTENT", 
        "Dorian (Doctor) - LIMITED CONTENT",
        "Zane (Event Planner) - LIMITED CONTENT"
    ])
    
    ml_names = {
        1: "Kaelen",
        2: "Riven",
        3: "Soren",
        4: "Dorian",
        5: "Zane"
    }
    
    ml_name = ml_names[ml_choice]
    
    # Different responses based on selection
    if ml_name == "Kaelen":
        type_text(f"🐇 BUNNY: Excellent choice! {ml_name} has the most developed story!")
        type_text("🐇 BUNNY: Get ready for corporate intrigue and romantic tension! 💼✨")
    else:
        type_text(f"🐇 BUNNY: Ooh, adventurous! {ml_name} is a great choice too!")
        type_text("🐇 BUNNY: Just remember their route might be shorter for now! 🐰")
        type_text("🐇 BUNNY: You can always come back for Kaelen later!")
    
    return player_name, ml_name

def show_bunny_upgrades(game_state):
    """Display available Bunny upgrades"""
    print_separator()
    type_text("BUNNY UPGRADE STORE")
    type_text(f"Available points: {game_state.bunny_points}")
    print_separator()
    
    available_upgrades = []
    for upgrade in BunnyUpgrade:
        if upgrade not in game_state.bunny_upgrades:
            available_upgrades.append(upgrade)
    
    if not available_upgrades:
        type_text("All upgrades already purchased!")
        return False
        
    for i, upgrade in enumerate(available_upgrades, 1):
        cost = (i * 5)  # Simple cost calculation
        type_text(f"{i}. {upgrade.value} - Cost: {cost} points")
    
    type_text(f"{len(available_upgrades) + 1}. Exit store")
    
    choice = make_choice("Select an upgrade to purchase:", [f"Upgrade {i+1}" for i in range(len(available_upgrades))] + ["Exit"])
    
    if choice == len(available_upgrades) + 1:
        return False
        
    selected_upgrade = available_upgrades[choice - 1]
    cost = (choice * 5)
    
    if game_state.bunny_points >= cost:
        game_state.bunny_points -= cost
        game_state.bunny_upgrades.append(selected_upgrade)
        type_text(f"BUNNY: Upgrade purchased: {selected_upgrade.value}!")
        return True
    else:
        type_text("BUNNY: Not enough points for this upgrade!")
        return False

def show_mission_results(game_state, mission_number):
    """Display the results of the mission with enhanced details"""
    print_separator()
    
    mission_titles = {
        1: "SPIDER VENOM",
        2: "ECHO OF A CEO",
        3: "GALA OF LIES",
        4: "THE AMNESIAC HEIR",
        5: "RIVAL COMPANIES",
        6: "THE BODYGUARD",
        7: "THE DOUBLE AGENT",
        8: "THE AUCTION",
        9: "HACKTIVIST",
        10: "THE ISLAND",
        11: "THE FANTASY KING",
        12: "IDOL RIVALRY",
        13: "THE SUPERHERO",
        14: "THE REGENCY ROMANCE",
        15: "POST-APOCALYPTIC",
        16: "THE WIZARD'S APPRENTICE",
        17: "THE DETECTIVE'S PARTNER",
        18: "VIRTUAL REALITY",
        19: "THE CHEF",
        20: "THE TIME TRAVELER"
    }
    
    title = mission_titles.get(mission_number, f"MISSION {mission_number}")
    type_text(f"MISSION COMPLETE: {title}")
    
    print_separator()
    
    type_text(f"Mission Status: {game_state.mission_success}")
    type_text(f"{game_state.ml_name} Trust Level: {game_state.ml_trust}/100")
    game_state.update_relationship()
    type_text(f"Relationship with {game_state.ml_name}: {game_state.relationship.name}")
    type_text(f"Bunny Affection: {game_state.bunny_affection}/50")
    type_text(f"Bunny Upgrade Points: {game_state.bunny_points}")
    
    # Additional characters met
    allies = [game_state.ml_name]
    if game_state.met_riven:
        allies.append("Riven")
    if game_state.met_soren:
        allies.append("Soren")
    if game_state.met_dorian:
        allies.append("Dorian")
    if game_state.met_zane:
        allies.append("Zane")
    if game_state.met_nyx:
        allies.append("Nyx")
    
    type_text("Allies Met: " + ", ".join(allies))
    
    # Unlocked data
    unlocked = []
    for key, value in game_state.unlocked_data.items():
        if value:
            unlocked.append(key.replace('_', ' ').title())
    
    if unlocked:
        type_text("Unlocked Data: " + ", ".join(unlocked))
    
    # Bunny upgrades
    if game_state.bunny_upgrades:
        type_text("Bunny Upgrades: " + ", ".join([upgrade.name for upgrade in game_state.bunny_upgrades]))
    
    print_separator()
    
    # Relationship assessment
    if game_state.relationship.value >= RelationshipLevel.FAMILY.value:
        type_text(f"BUNNY: Host! You've built a beautiful life with {game_state.ml_name}!")
        type_text(f"BUNNY: Your love story spans decades and generations!")
    elif game_state.relationship.value >= RelationshipLevel.MARRIED.value:
        type_text(f"BUNNY: Host! You're married to {game_state.ml_name}!")
        type_text(f"BUNNY: Your wedding was beautiful!")
    elif game_state.relationship.value >= RelationshipLevel.PARTNERS.value:
        type_text(f"BUNNY: Host! You and {game_state.ml_name} are partners in life!")
        type_text(f"BUNNY: Your bond is unbreakable!")
    elif game_state.relationship.value >= RelationshipLevel.SOMETHING_MORE.value:
        type_text(f"BUNNY: Host! The romantic tension between you and {game_state.ml_name} is off the charts!")
        type_text(f"BUNNY: {game_state.ml_name} definitely has feelings for you!")
    elif game_state.relationship.value >= RelationshipLevel.CLOSE_FRIENDS.value:
        type_text(f"BUNNY: Host! {game_state.ml_name} seems to genuinely care about you!")
        type_text(f"BUNNY: I think {game_state.ml_name} could become a strong ally!")
    else:
        type_text(f"BUNNY: Host, we still need to be careful around {game_state.ml_name}.")
        type_text(f"BUNNY: But {game_state.ml_name} has proven somewhat trustworthy.")
    
    if mission_number < 30:
        type_text("BUNNY: The system is preparing our next mission...")
        time.sleep(2)
        
        next_mission = mission_number + 1
        mission_previews = {
            2: "Mission 2: Echo of a CEO - Infiltrate Kaelen Global as Kaelen's secretary",
            3: "Mission 3: Gala of Lies - Attend a high-society event to steal encrypted data",
            4: "Mission 4: The Amnesiac Heir - Discover the truth about your accident",
            5: "Mission 5: Rival Companies - Sabotage Kaelen Global's product launch but discover it's dangerously flawed",
            6: "Mission 6: The Bodyguard - Keep Kaelen alive while identifying the traitor within his inner circle",
            7: "Mission 7: The Double Agent - Extract a high-value target from the Spider Venom syndicate",
            8: "Mission 8: The Auction - Win a black-market auction for confidential family secrets",
            9: "Mission 9: Hacktivist - Breach the final firewall of a corrupt corporation",
            10: "Mission 10: The Island - Survive and form a temporary alliance after being stranded",
            11: "Mission 11: The Fantasy King - Broker peace with the ruthless Dark Elf King in a high-fantasy world",
            12: "Mission 12: Idol Rivalry - Uncover a scandal threatening to ruin both your careers as rival idols",
            13: "Mission 13: The Superhero - Discover the vigilante's true identity and their personal tragedy",
            14: "Mission 14: The Regency Romance - Navigate high society and discover the source of the Duke's hatred",
            15: "Mission 15: Post-Apocalyptic - Survive a zombie wasteland with help from a mysterious radio contact",
            16: "Mission 16: The Wizard's Apprentice - Stop a prodigy from delving into forbidden magic",
            17: "Mission 17: The Detective's Partner - Solve a murder that points to your partner's mysterious past",
            18: "Mission 18: Virtual Reality - Team up to beat a deadly VR game's final boss",
            19: "Mission 19: The Chef - Win a high-stakes culinary tournament with a secret ingredient linked to your past",
            20: "Mission 20: The Time Traveler - Convince a time guardian that a specific past event must be changed"
        }
        
        preview = mission_previews.get(next_mission, f"Mission {next_mission}: Classified")
        type_text(f"BUNNY: {preview}")
    
    time.sleep(1.5)
    type_text("BUNNY: But first, let's return to the System Hub to debrief.")
    
    # Offer Bunny upgrades if points are available
    if game_state.bunny_points >= 5:
        choice = make_choice("Would you like to visit the Bunny Upgrade Store?", [
            "Yes, let's see available upgrades",
            "No, continue to next mission"
        ])
        
        if choice == 1:
            while show_bunny_upgrades(game_state):
                pass

def intimate_scene(game_state, level):
    """Handle intimate scenes based on relationship level"""
    if game_state.relationship.value < RelationshipLevel.SOMETHING_MORE.value:
        return
        
    print_separator()
    
    if level == 1:  # First kiss
        type_text(f"{game_state.ml_name} steps closer, his eyes searching yours.")
        type_text("The world seems to fade away until there's only the two of you.")
        type_text("He gently cups your face, his thumb stroking your cheek.")
        type_text(f"{game_state.ml_name.upper()}: I've wanted to do this since the moment I saw you.")
        
        choice = make_choice("How do you respond?", [
            "Close the distance and kiss him",
            "Place a hand on his chest, gently stopping him",
            "Whisper 'I've wanted this too'"
        ])
        
        if choice == 1:
            type_text("You bridge the final distance, your lips meeting his in a tender kiss.")
            type_text("The kiss starts soft but quickly deepens, filled with pent-up emotion.")
            game_state.ml_trust += 5
            game_state.intimacy_level = max(game_state.intimacy_level, 1)
        elif choice == 2:
            type_text("You place a hand on his chest, feeling his rapid heartbeat.")
            type_text(f"{game_state.ml_name.upper()}: I'm sorry, I moved too fast.")
            type_text("You shake your head and pull him closer for a gentle kiss.")
            game_state.ml_trust += 3
            game_state.intimacy_level = max(game_state.intimacy_level, 1)
        else:
            type_text("Your whispered confession seems to undo him.")
            type_text("He captures your lips in a passionate kiss that leaves you breathless.")
            game_state.ml_trust += 7
            game_state.intimacy_level = max(game_state.intimacy_level, 1)
            
    elif level == 2:  # Romantic scene
        type_text("The moonlight streams through the window, casting silvery patterns across the room.")
        type_text(f"{game_state.ml_name} leads you to the balcony, his hand warm in yours.")
        type_text(f"{game_state.ml_name.upper()}: Sometimes I can't believe you're real.")
        type_text("He turns you to face him, his eyes filled with emotion.")
        
        choice = make_choice("The moment feels significant. What do you do?", [
            "Tell him how you feel",
            "Kiss him passionately",
            "Lean into his embrace and enjoy the moment"
        ])
        
        if choice == 1:
            type_text("You pour your heart out, telling him everything you've been feeling.")
            type_text("Tears glisten in his eyes as he pulls you into a tight embrace.")
            type_text(f"{game_state.ml_name.upper()}: I feel exactly the same way.")
            game_state.ml_trust += 8
            game_state.intimacy_level = max(game_state.intimacy_level, 2)
        elif choice == 2:
            type_text("You don't need words. You capture his lips in a searing kiss.")
            type_text("His arms wrap around you, pulling you flush against him.")
            type_text("The kiss speaks volumes about your feelings for each other.")
            game_state.ml_trust += 6
            game_state.intimacy_level = max(game_state.intimacy_level, 2)
        else:
            type_text("You lean into his embrace, resting your head on his chest.")
            type_text("His heartbeat is steady and strong beneath your ear.")
            type_text("You stay like that for a long time, just enjoying being together.")
            game_state.ml_trust += 4
            game_state.intimacy_level = max(game_state.intimacy_level, 2)
            
    elif level == 3:  # Intimate moment
        type_text("The air between you crackles with electricity.")
        type_text(f"{game_state.ml_name}'s eyes darken with desire as he looks at you.")
        type_text(f"{game_state.ml_name.upper()}: I want you. All of you.")
        
        choice = make_choice("How do you respond?", [
            "Tell him you want him too",
            "Lead him to the bedroom",
            "Ask if he's sure about this"
        ])
        
        if choice == 1:
            type_text("Your confession seems to break his control.")
            type_text("He sweeps you into his arms and carries you to the bedroom.")
            type_text("The night passes in a blur of passion and tenderness.")
            game_state.ml_trust += 10
            game_state.intimacy_level = max(game_state.intimacy_level, 3)
        elif choice == 2:
            type_text("You take his hand and lead him to the bedroom without a word.")
            type_text("His eyes never leave you as you show him exactly how much you want him.")
            type_text("The connection between you deepens in ways words can't describe.")
            game_state.ml_trust += 12
            game_state.intimacy_level = max(game_state.intimacy_level, 3)
        else:
            type_text(f"{game_state.ml_name.upper()}: I've never been more sure of anything in my life.")
            type_text("He kisses you with a tenderness that brings tears to your eyes.")
            type_text("You spend the night exploring each other, building a connection that goes beyond physical.")
            game_state.ml_trust += 8
            game_state.intimacy_level = max(game_state.intimacy_level, 3)