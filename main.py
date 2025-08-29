"""
main.py - Enhanced main game entry point with mission progression
"""

import time
from game_engine import GameState, RelationshipLevel, make_choice, type_text, print_separator, get_player_info, show_mission_results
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


def main():
    """Main game function"""
    # Get player customization
    player_name, ml_name = get_player_info()
    
    print_separator()
    type_text("CREATURES WORLD: MULTIVERSE AGENT")
    type_text("A Text-Based Adventure Game")
    print_separator()
    type_text("Initializing system...")
    time.sleep(1)
    type_text("Connecting to Multiverse Network...")
    time.sleep(1.5)
    type_text(f"Loading host profile: {player_name.upper()}")
    time.sleep(1)
    type_text("System Guard: BUNNY activated")
    time.sleep(1)
    
    type_text("BUNNY: Hello Host! I'm your System Guard Bunny!")
    time.sleep(1)
    type_text("BUNNY: Together, we'll be completing missions across different stories.")
    time.sleep(1)
    type_text("BUNNY: Our first mission is starting now!")
    
    game_state = GameState(player_name, ml_name)
    
    # Mission progression - all 20 missions
    missions = [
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
    ]
    
    for i, mission in enumerate(missions, 1):
        game_state.current_mission = i
        game_state = mission(game_state)
        
        # Show results
        show_mission_results(game_state, i)
        
        # Check if player wants to continue
        if i < len(missions):
            choice = make_choice("Would you like to continue to the next mission?", [
                "Yes, continue the adventure!",
                "No, exit the game for now"
            ])
            
            if choice == 2:
                type_text("BUNNY: Understood! We'll resume our missions later.")
                break
    
    type_text("Thank you for playing Creatures World: Multiverse Agent!")
    
    # Final evaluation based on progress
    if game_state.current_mission >= 20:
        type_text("\n\nCONGRATULATIONS! You've completed all 20 missions!")
        type_text("You've uncovered the truth about the system and your connection to Kaelen.")
        
        if game_state.relationship.value >= RelationshipLevel.PARTNERS.value:
            type_text("And you've found love across multiple lifetimes. A truly remarkable achievement!")
        else:
            type_text("Though romance wasn't your path, you've formed a powerful partnership.")
            
    elif game_state.current_mission >= 10:
        type_text("\nYou've made significant progress in uncovering the system's mysteries.")
        type_text("There are still more missions to complete and truths to discover.")
        
    else:
        type_text("\nYour journey is just beginning. Many mysteries remain to be solved.")
        type_text("Return when you're ready to continue your mission.")
    
    type_text("Game Over")

if __name__ == "__main__":
    main()