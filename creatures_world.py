#!/usr/bin/env python3
"""
Creatures World: Multiverse Agent
A text-based adventure game featuring BTS members
"""

import time
import random
from enum import Enum

class RelationshipLevel(Enum):
    STRANGERS = 0
    ACQUAINTANCES = 1
    FRIENDS = 2
    CLOSE_FRIENDS = 3
    SOMETHING_MORE = 4
    PARTNERS = 5
    MARRIED = 6
    FAMILY = 7

class GameState:
    def __init__(self, player_name, ml_name):
        self.player_name = player_name
        self.ml_name = ml_name
        self.ml_trust = 0
        self.bunny_affection = 10
        self.mission_success = False
        self.relationship = RelationshipLevel.STRANGERS
        self.inventory = []
        self.choices_made = []
        self.met_yoongi = False
        self.met_namjoon = False
        self.met_jin = False
        self.met_hoseok = False
        self.met_jimin = False
        self.learned_about_jimin = False
        self.marriage_proposal = False
        self.married = False
        self.has_children = False
        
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
        player_name = "Kim Taehyung"
    
    type_text("\nChoose your Main Love Interest:")
    ml_choice = make_choice("Who will be your romantic interest in the story?", [
        "Jeon Jungkook (CEO)",
        "Min Yoongi (Security Chief)",
        "Kim Namjoon (Researcher)",
        "Kim Seokjin (Doctor)",
        "Jung Hoseok (Event Planner)"
    ])
    
    ml_names = {
        1: "Jeon Jungkook",
        2: "Min Yoongi",
        3: "Kim Namjoon",
        4: "Kim Seokjin",
        5: "Jung Hoseok"
    }
    
    ml_name = ml_names[ml_choice]
    type_text(f"Excellent choice! {ml_name} will be your main love interest.")
    
    return player_name, ml_name

def mission_1_spider_venom(game_state):
    """The first mission: Spider Venom"""
    type_text("MISSION 1: SPIDER VENOM")
    type_text("Genre: Noir Thriller")
    type_text("Objective: Escape captivity and uncover the conspiracy")
    print_separator()
    
    type_text("BUNNY: Host! Quick, we've been dropped into 'Spider Venom'!")
    time.sleep(1)
    type_text("BUNNY: According to the story parameters, you've been kidnapped!")
    time.sleep(1)
    type_text("BUNNY: People are coming to sell you in 15 minutes!")
    time.sleep(1)
    type_text("BUNNY: We need to get you out of here!")
    time.sleep(1)
    
    # Initial choices
    choice = make_choice("What do you do?", [
        "Panic and yell for help",
        "Stay calm and assess your surroundings",
        "Check your pockets for anything useful"
    ])
    game_state.choices_made.append(choice)
    
    if choice == 1:
        type_text("You shout for help, but only hear your echo in what seems to be an empty warehouse.")
        type_text("Your voice is hoarse, and you realize this might not be the best approach.")
        game_state.bunny_affection -= 2
    elif choice == 2:
        type_text("You take a deep breath and look around. You're in a dimly lit warehouse.")
        type_text("There's a small window high up on the wall, and a single door appears to be your only exit.")
        type_text("Your hands are tied, but not too tightly.")
        game_state.bunny_affection += 2
    else:  # choice 3
        type_text("You manage to reach into your pocket and find a paperclip.")
        type_text("It's not much, but it might be useful somehow.")
        game_state.inventory.append("paperclip")
        game_state.bunny_affection += 3
    
    type_text("BUNNY: Okay, I'm accessing the story parameters...")
    time.sleep(1.5)
    type_text(f"BUNNY: It seems you were kidnapped because you discovered something about the {game_state.ml_name.split()[0]} Corporation.")
    time.sleep(1.5)
    type_text(f"BUNNY: The CEO, {game_state.ml_name}, might be involved. But the data is unclear.")
    time.sleep(1.5)
    
    # Second set of choices
    choice = make_choice("How do you attempt to escape?", [
        "Try to pick the lock with your paperclip" if "paperclip" in game_state.inventory else "Try to loosen your bonds",
        "Look for something to break the door",
        "Wait for your captors to arrive and try to negotiate"
    ])
    game_state.choices_made.append(choice)
    
    escaped = False
    if choice == 1:
        if "paperclip" in game_state.inventory:
            type_text("You carefully bend the paperclip and attempt to pick the lock.")
            type_text("After a few tense moments, you hear a satisfying click!")
            type_text("The door is unlocked! You slowly push it open.")
            game_state.bunny_affection += 3
            escaped = True
        else:
            type_text("You struggle against your bonds and manage to loosen them slightly.")
            type_text("It's not enough to break free, but it's progress.")
            game_state.bunny_affection += 1
            escaped = False
    elif choice == 2:
        type_text("You look around and find a piece of metal pipe on the floor.")
        type_text("You use it to try to break the door handle, but it makes too much noise.")
        type_text("You hear footsteps approaching!")
        game_state.inventory.append("metal pipe")
        game_state.bunny_affection += 1
        escaped = False
    else:  # choice 3
        type_text("You decide to wait. Soon, two large men enter the room.")
        type_text("MAN 1: He's awake. Boss wants to see him before the transfer.")
        type_text("They untie you and lead you out of room.")
        game_state.bunny_affection += 2
        escaped = False
    
    if escaped:
        type_text("You've escaped the room, but you're still in the warehouse.")
        type_text("You need to find a way out before your captors discover you're gone.")
        game_state.bunny_affection += 2
    else:
        type_text("BUNNY: Host! I'm detecting a familiar energy signature nearby!")
        type_text(f"BUNNY: It's... it's {game_state.ml_name}! He's here!")
        game_state.bunny_affection += 1
    
    # ML encounter
    type_text("Suddenly, you hear a commotion outside - shouts, then silence.")
    time.sleep(2)
    type_text("The door swings open to reveal a tall, well-dressed man with intense eyes.")
    time.sleep(2)
    type_text(f"STRANGER: {game_state.player_name}? I'm here to get you out.")
    time.sleep(1.5)
    type_text(f"BUNNY: That's him! That's {game_state.ml_name}!")
    
    choice = make_choice(f"How do you respond to {game_state.ml_name.split()[1]}?", [
        "Who are you? How do you know my name?",
        "Thank goodness! I need to get out of here.",
        "Stay back! I don't trust you."
    ])
    game_state.choices_made.append(choice)
    
    if choice == 1:
        type_text(f"{game_state.ml_name.split()[1].upper()}: There's no time for explanations. We need to go. Now.")
        game_state.ml_trust += 2
        game_state.bunny_affection += 1
    elif choice == 2:
        type_text(f"{game_state.ml_name.split()[1].upper()}: Follow me. I have a car waiting outside.")
        game_state.ml_trust += 3
        game_state.bunny_affection += 2
    else:  # choice 3
        type_text(f"{game_state.ml_name.split()[1].upper()}: I'm not your enemy. Those men outside were.")
        type_text(f"{game_state.ml_name.split()[1].upper()}: I'm trying to help you.")
        game_state.ml_trust -= 2
        game_state.bunny_affection -= 1
    
    type_text(f"{game_state.ml_name.split()[1]} leads you through the warehouse to an exit.")
    type_text("Outside, a black car is waiting with the engine running.")
    time.sleep(1.5)
    
    type_text(f"{game_state.ml_name.split()[1].upper()}: Get in. We need to talk.")
    
    choice = make_choice(f"Do you get in the car with {game_state.ml_name.split()[1]}?", [
        "Get in the car",
        "Refuse and try to escape on your own",
        "Ask more questions first"
    ])
    game_state.choices_made.append(choice)
    
    if choice == 1:
        type_text(f"You get in the car. {game_state.ml_name.split()[1]} slides into the driver's seat and speeds away.")
        type_text(f"{game_state.ml_name.split()[1].upper()}: You uncovered something dangerous about my company.")
        type_text(f"{game_state.ml_name.split()[1].upper()}: But the truth is more complicated than you think.")
        
        # Continue the conversation in the car
        type_text("\nThe car speeds through the city as you try to process everything.")
        type_text(f"{game_state.ml_name.split()[1].upper()}: The people who kidnapped you weren't my employees.")
        type_text(f"{game_state.ml_name.split()[1].upper()}: They work for a rival company trying to frame me.")
        
        choice_car = make_choice("How do you respond?", [
            "Why should I believe you?",
            "What did I discover that was so important?",
            "Just take me to the police station"
        ])
        
        if choice_car == 1:
            type_text(f"{game_state.ml_name.split()[1].upper()}: (sighs) I don't have proof with me, but I can show you.")
            type_text(f"{game_state.ml_name.split()[1].upper()}: My head of security, Min Yoongi, has been gathering evidence.")
            game_state.ml_trust += 2
            game_state.bunny_affection += 1
        elif choice_car == 2:
            type_text(f"{game_state.ml_name.split()[1].upper()}: Documents about illegal chemical dumping.")
            type_text(f"{game_state.ml_name.split()[1].upper()}: But it wasn't my company - it was Kim Enterprises framing us.")
            type_text("BUNNY: Host! That's your family's company!")
            game_state.ml_trust += 3
            game_state.bunny_affection += 2
        else:
            type_text(f"{game_state.ml_name.split()[1].upper()}: The police commissioner is on their payroll.")
            type_text(f"{game_state.ml_name.split()[1].upper()}: You wouldn't be safe there.")
            game_state.ml_trust -= 2
            game_state.bunny_affection -= 1
            
        type_text("The car pulls up to a sleek high-rise building.")
        type_text(f"{game_state.ml_name.split()[1].upper()}: This is my private apartment. You'll be safe here.")
        game_state.ml_trust += 5
        game_state.bunny_affection += 2
        game_state.mission_success = True
        
    elif choice == 2:
        type_text("You turn and run, but after a few steps, you feel a sharp pain in your neck.")
        type_text("A tranquilizer dart! Everything goes black.")
        type_text("You wake up hours later in a different location - a luxurious bedroom.")
        
        type_text("VOICE: I see you're finally awake.")
        type_text("A man with sharp features and pink hair enters the room.")
        type_text("MAN: I'm Min Yoongi, head of security for Jeon Jungkook.")
        type_text("YOONGI: You caused quite a scene running off like that.")
        type_text("YOONGI: Jungkook had to tranquilize you before his rivals did worse.")
        
        choice_yoongi = make_choice("How do you respond to Yoongi?", [
            "Where am I? What is this place?",
            "Is Jungkook behind the kidnapping?",
            "I need to contact my family"
        ])
        
        if choice_yoongi == 1:
            type_text("YOONGI: Safe house. Jungkook's personal property.")
            type_text("YOONGI: Not even the board knows about this place.")
            game_state.ml_trust += 2
            game_state.bunny_affection += 1
        elif choice_yoongi == 2:
            type_text("YOONGI: (snorts) If he was, you wouldn't be here.")
            type_text("YOONGI: He's been trying to protect you since you stumbled on those documents.")
            game_state.ml_trust += 3
            game_state.bunny_affection += 2
        else:
            type_text("YOONGI: Bad idea. Your brother Jimin is involved in this.")
            type_text("YOONGI: He's the one who tipped off the rivals about your discovery.")
            game_state.ml_trust += 2
            game_state.bunny_affection += 1
            
        type_text("Jungkook enters the room, looking concerned.")
        type_text("JUNGKOOK: I'm sorry about the dart. You left me no choice.")
        type_text("JUNGKOOK: Will you let me explain now?")
        game_state.mission_success = True
        game_state.ml_trust += 2  # Bonus for his concern
        game_state.bunny_affection += 2
        game_state.met_yoongi = True
        
    else:  # choice 3
        type_text("You hesitate, demanding answers.")
        type_text(f"{game_state.ml_name.split()[1].upper()}: There's no time! They're coming!")
        type_text("Suddenly, another car screeches to a halt nearby.")
        type_text("Armed men jump out and start shooting!")
        
        choice2 = make_choice("What do you do?", [
            "Jump in the car with Jungkook",
            "Try to hide and escape during the chaos"
        ])
        
        if choice2 == 1:
            type_text("You dive into the car as Jungkook speeds away, bullets pinging off the car.")
            type_text("JUNGKOOK: That was too close. Now do you believe I'm trying to help?")
            
            # Check for injury
            type_text("You wince in pain - a bullet grazed your arm.")
            type_text("JUNGKOOK: You're hurt! We need to get that treated.")
            
            choice_injury = make_choice("How do you respond to your injury?", [
                "It's just a scratch, focus on driving",
                "I need medical attention immediately",
                "Why do you care? You barely know me"
            ])
            
            if choice_injury == 1:
                type_text("JUNGKOOK: (smirking) Brave, but foolish.")
                type_text("JUNGKOOK: My doctor friend Kim Seokjin will look at it.")
                game_state.ml_trust += 2
                game_state.bunny_affection += 1
            elif choice_injury == 2:
                type_text("JUNGKOOK: We're almost there. Hold on.")
                type_text("His concern seems genuine, which surprises you.")
                game_state.ml_trust += 3
                game_state.bunny_affection += 2
            else:
                type_text("JUNGKOOK: (frowning) Because no one deserves to be caught in corporate warfare.")
                type_text("JUNGKOOK: Especially not someone who was just doing their job.")
                game_state.ml_trust += 1
                game_state.bunny_affection += 1
                
            game_state.ml_trust += 3
            game_state.bunny_affection += 2
            game_state.mission_success = True
            
        else:
            type_text("You duck behind some crates as a gunfight erupts.")
            type_text("In the confusion, you manage to slip away unnoticed.")
            
            type_text("You find yourself in an unfamiliar part of the city.")
            type_text("BUNNY: Host! I'm detecting a safe location 2 blocks away.")
            type_text("BUNNY: It's registered to Jeon Jungkook - should we go there?")
            
            choice_safehouse = make_choice("Do you go to Jungkook's safehouse?", [
                "Yes, I need somewhere safe to think",
                "No, find another option",
                "Contact your brother Jimin for help"
            ])
            
            if choice_safehouse == 1:
                type_text("You follow Bunny's directions to a discreet building.")
                type_text("The security system recognizes you and lets you in.")
                type_text("Inside, you find documents that confirm Jungkook's story.")
                game_state.ml_trust += 4
                game_state.bunny_affection += 3
                game_state.mission_success = True
            elif choice_safehouse == 2:
                type_text("You find a cheap motel to hide in for the night.")
                type_text("The next morning, news reports show your photo as a missing person.")
                type_text("BUNNY: Host! The report was filed by Jeon Jungkook, not your family!")
                game_state.ml_trust += 2
                game_state.bunny_affection += 2
                game_state.mission_success = True
            else:
                type_text("Jimin answers but sounds nervous.")
                type_text("JIMIN: Taehyung? Where are you? The family is worried.")
                type_text("JIMIN: I'll come get you, just tell me your location.")
                type_text("BUNNY: Host! My sensors detect deception in his voice!")
                
                choice_jimin = make_choice("Do you trust your brother?", [
                    "Give him your location",
                    "Make an excuse and hang up",
                    "Confront him about what Yoongi said"
                ])
                
                if choice_jimin == 1:
                    type_text("Jimin arrives with men you don't recognize.")
                    type_text("They try to grab you, but Jungkook's men intervene.")
                    type_text("Jungkook appears, pulling you to safety.")
                    type_text("JUNGKOOK: I told you not to trust anyone.")
                    game_state.ml_trust += 5
                    game_state.bunny_affection += 2
                    game_state.mission_success = True
                elif choice_jimin == 2:
                    type_text("You tell Jimin you'll call back and hang up.")
                    type_text("Minutes later, Jungkook texts you: 'Don't trust Jimin. Come to 43 Elm St.'")
                    type_text("Against your better judgment, you go to the address.")
                    game_state.ml_trust += 3
                    game_state.bunny_affection += 2
                    game_state.mission_success = True
                else:
                    type_text("You confront Jimin about what Yoongi said.")
                    type_text("JIMIN: (after a long pause) They offered me CEO position if I helped them.")
                    type_text("JIMIN: I'm sorry, Taehyung. I was jealous of you.")
                    type_text("The call disconnects. You realize Jungkook was telling the truth.")
                    game_state.ml_trust += 4
                    game_state.bunny_affection += 3
                    game_state.mission_success = True
                    game_state.learned_about_jimin = True
    
    # Ensure Yoongi is introduced if not already met
    if not game_state.met_yoongi:
        type_text("\nA man with sharp features and pink hair enters the room.")
        type_text("MAN: I'm Min Yoongi, head of security for Jeon Jungkook.")
        type_text("YOONGI: I've been monitoring the situation from the security center.")
        game_state.met_yoongi = True
        
        choice_yoongi = make_choice("Yoongi looks at you intently. How do you respond?", [
            "Can you prove Jungkook isn't behind this?",
            "What do you know about my family's involvement?",
            "I just want to go home"
        ])
        
        if choice_yoongi == 1:
            type_text("YOONGI: (pulls out a tablet) Here's surveillance footage from the kidnapping.")
            type_text("YOONGI: These men work for Kim Enterprises, not Jeon Corporation.")
            game_state.ml_trust += 2
            game_state.bunny_affection += 1
        elif choice_yoongi == 2:
            type_text("YOONGI: Your brother Jimin authorized the illegal dumping cover-up.")
            type_text("YOONGI: When you discovered it, he panicked and had you kidnapped.")
            game_state.ml_trust += 3
            game_state.bunny_affection += 2
            game_state.learned_about_jimin = True
        else:
            type_text("YOONGI: I understand, but home isn't safe right now.")
            type_text("YOONGI: Jimin has control of your family's security team.")
            game_state.ml_trust += 1
            game_state.bunny_affection += 1
    
    # Ensure Jimin's betrayal is revealed if not already known
    if not game_state.learned_about_jimin:
        type_text("\nBUNNY: Host! I'm detecting unusual communication patterns!")
        type_text("BUNNY: It appears your brother Jimin has been accessing restricted files.")
        
        choice_jimin_reveal = make_choice("This seems to confirm Yoongi's claims. How do you react?", [
            "Confront the evidence - ask to see proof",
            "Defend Jimin - he's still your brother",
            "Focus on the immediate danger instead"
        ])
        
        if choice_jimin_reveal == 1:
            type_text("JUNGKOOK: (nods) Yoongi, show him the financial transactions.")
            type_text("The evidence clearly shows Jimin authorizing payments to your kidnappers.")
            game_state.ml_trust += 3
            game_state.bunny_affection += 2
            game_state.learned_about_jimin = True
        elif choice_jimin_reveal == 2:
            type_text("JUNGKOOK: Family loyalty is admirable, but be careful.")
            type_text("JUNGKOOK: Don't let it blind you to the truth.")
            game_state.ml_trust += 1
            game_state.bunny_affection += 1
        else:
            type_text("You push aside thoughts about Jimin for now.")
            type_text("There will be time to deal with family matters later.")
            game_state.ml_trust += 2
            game_state.bunny_affection += 1
    
    # Romance scene if trust is high enough
    if game_state.ml_trust >= 15:
        type_text("\nLater that evening, Jungkook finds you looking at the city skyline.")
        type_text("JUNGKOOK: You've been through a lot today.")
        type_text("JUNGKOOK: I'm sorry you got dragged into this.")
        
        choice_romance = make_choice("How do you respond?", [
            "It's not your fault. Thank you for saving me.",
            "Why did you really help me?",
            "I should go. This is too much."
        ])
        
        if choice_romance == 1:
            type_text("JUNGKOOK: (smiling softly) I couldn't let anything happen to you.")
            type_text("JUNGKOOK: There's something about you that I can't explain.")
            type_text("He reaches out and gently touches your injured arm.")
            type_text("His touch is surprisingly gentle for such a powerful man.")
            game_state.ml_trust += 2
            game_state.bunny_affection += 3
        elif choice_romance == 2:
            type_text("JUNGKOOK: At first, it was just business - protecting my company.")
            type_text("JUNGKOOK: But then I saw your file, your photos...")
            type_text("JUNGKOOK: I couldn't get you out of my mind.")
            game_state.ml_trust += 3
            game_state.bunny_affection += 2
        else:
            type_text("JUNGKOOK: (looking disappointed) I understand.")
            type_text("JUNGKOOK: But it's not safe out there. At least stay tonight.")
            game_state.ml_trust -= 1
            game_state.bunny_affection -= 1
    
    # Introduction of other characters
    type_text("\nThe next morning, you're woken by voices in the next room.")
    
    # Ensure Namjoon is properly introduced
    if not game_state.met_namjoon:
        type_text("You recognize Jungkook's voice and another man with a deep, calm tone.")
        type_text("BUNNY: Host! My sensors identify the other voice as Kim Namjoon.")
        type_text("BUNNY: He's the head of Kim Foundation and your distant cousin.")
        
        type_text("You enter the room to find Jungkook and Namjoon studying documents.")
        type_text("NAMJOON: (smiling) Ah, Taehyung-ssi. I'm glad you're safe.")
        type_text("NAMJOON: I've been investigating the illegal dumping for months.")
        type_text("NAMJOON: Your discovery finally gave us the evidence we needed.")
        
        choice_namjoon = make_choice("How do you interact with Namjoon?", [
            "What exactly is happening? I need full transparency.",
            "Is my brother really involved in this?",
            "I want to help bring the culprits to justice."
        ])
        
        if choice_namjoon == 1:
            type_text("NAMJOON: The short version? Your father's company has been illegally dumping.")
            type_text("NAMJOON: When they found out you discovered this, they tried to silence you.")
            if game_state.learned_about_jimin:
                type_text("NAMJOON: Jimin was promised leadership if he helped discredit you.")
            else:
                type_text("NAMJOON: Your brother Jimin was involved in the cover-up.")
                game_state.learned_about_jimin = True
            game_state.ml_trust += 1
            game_state.bunny_affection += 1
        elif choice_namjoon == 2:
            type_text("NAMJOON: (sighs) I'm afraid so. Jimin has always been... ambitious.")
            type_text("NAMJOON: But I believe with proper guidance, he can redeem himself.")
            type_text("JUNGKOOK: He still betrayed his own brother.")
            game_state.learned_about_jimin = True
            game_state.ml_trust += 2
            game_state.bunny_affection += 1
        else:
            type_text("JUNGKOOK: (proud smile) I knew you were different.")
            type_text("JUNGKOOK: Together, we'll make sure justice is served.")
            type_text("NAMJOON: Excellent. I'll arrange a meeting with my legal team.")
            game_state.ml_trust += 3
            game_state.bunny_affection += 2
        
        game_state.met_namjoon = True
    
    type_text("BUNNY: Host! Mission parameters updating!")
    type_text("BUNNY: New objective: Work with Jungkook and Namjoon to expose the truth.")
    
    # Final choice that affects the ending
    type_text("Namjoon leaves, and Jungkook turns to you.")
    type_text("JUNGKOOK: This will be dangerous. They know you're with me now.")
    type_text("JUNGKOOK: I can place you in protective custody if you want.")
    
    final_choice = make_choice("What do you decide?", [
        "I want to stay and help you. We're in this together now.",
        "I need time to process everything. Protective custody might be best.",
        "I have my own plan. I'll work independently but share information."
    ])
    
    if final_choice == 1:
        type_text("JUNGKOOK: (genuinely touched) Thank you for trusting me.")
        type_text("JUNGKOOK: I promise I won't let anything happen to you.")
        type_text("He takes your hand, and for a moment, the world narrows to just his earnest gaze.")
        game_state.ml_trust += 3
        game_state.bunny_affection += 3
        game_state.mission_success = "Complete with Romance Path"
    elif final_choice == 2:
        type_text("JUNGKOOK: (nodding) I understand. I'll make the arrangements.")
        type_text("JUNGKOOK: But know that I'll be checking on you personally.")
        game_state.ml_trust += 2
        game_state.bunny_affection += 2
        game_state.mission_success = "Complete with Caution Path"
    else:
        type_text("JUNGKOOK: (smirking) Still the independent detective, I see.")
        type_text("JUNGKOOK: Very well. But take this - it's a secure phone. Direct line to me.")
        game_state.ml_trust += 2
        game_state.bunny_affection += 2
        game_state.inventory.append("secure phone from Jungkook")
        game_state.mission_success = "Complete with Independent Path"
    
    # Cap the trust level at 50 and bunny affection at 20
    game_state.ml_trust = min(game_state.ml_trust, 50)
    game_state.bunny_affection = min(game_state.bunny_affection, 20)
    
    return game_state

def mission_2_crimson_diamond(game_state):
    """The second mission: Crimson Diamond"""
    type_text("\n\nMISSION 2: THE CRIMSON DIAMOND")
    type_text("Genre: Heist Romance")
    type_text("Objective: Infiltrate a high-society gala and retrieve the Crimson Diamond")
    print_separator()
    
    type_text("BUNNY: Host! Our next mission is a high-stakes jewel heist!")
    time.sleep(1)
    type_text("BUNNY: We need to infiltrate the annual Kim Foundation Gala.")
    time.sleep(1)
    type_text("BUNNY: The Crimson Diamond has been stolen, and we need to retrieve it.")
    time.sleep(1)
    type_text(f"BUNNY: {game_state.ml_name.split()[1]} will be your partner for this mission!")
    
    type_text(f"\n{game_state.ml_name.split()[1].upper()}: I've arranged our cover story.")
    type_text(f"{game_state.ml_name.split()[1].upper()}: We're attending as a wealthy couple from Singapore.")
    type_text(f"{game_state.ml_name.split()[1].upper()}: Our target is Commissioner Park, who's suspected of fencing the diamond.")
    
    # Undercover preparation
    choice = make_choice("How do you prepare for the gala?", [
        "Focus on memorizing the guest list and layout",
        "Practice your cover story and mannerisms", 
        "Concentrate on the security systems and escape routes"
    ])
    
    if choice == 1:
        type_text("You spend hours studying the guest profiles and building blueprints.")
        type_text("You'll be able to navigate the event with confidence.")
        game_state.ml_trust += 2
        game_state.bunny_affection += 1
    elif choice == 2:
        type_text("You practice your accent and backstory with Jungkook.")
        type_text("The two of you develop convincing chemistry as a couple.")
        game_state.ml_trust += 3
        game_state.bunny_affection += 2
    else:
        type_text("You analyze the security systems and plan multiple escape routes.")
        type_text("You'll be prepared for any contingency during the heist.")
        game_state.ml_trust += 2
        game_state.bunny_affection += 1
    
    # Gala entrance
    type_text("\nThe night of the gala arrives. You look stunning in your evening wear.")
    type_text(f"{game_state.ml_name.split()[1].upper()}: (whispering) You look beautiful tonight. Ready for this?")
    
    choice = make_choice("How do you respond?", [
        "Nervous but ready. Let's do this.",
        "I was born ready. This is exciting!",
        "Just follow my lead. I've got a plan."
    ])
    
    if choice == 1:
        type_text(f"{game_state.ml_name.split()[1].upper()}: (smiling) Don't worry, I'll be right beside you.")
        game_state.ml_trust += 2
    elif choice == 2:
        type_text(f"{game_state.ml_name.split()[1].upper()}: (chuckling) I love your enthusiasm. Let's make this memorable.")
        game_state.ml_trust += 3
    else:
        type_text(f"{game_state.ml_name.split()[1].upper()}: (raising an eyebrow) Confident, are we? I like it.")
        game_state.ml_trust += 2
    
    # At the gala
    type_text("\nYou enter the glittering ballroom filled with Seoul's elite.")
    type_text("BUNNY: Host! I'm detecting the diamond's energy signature in the west wing.")
    type_text("BUNNY: But you'll need to create a distraction to get past security.")
    
    choice = make_choice("How do you create a distraction?", [
        "Start a small fire in the kitchen",
        "Trigger the fire alarm remotely",
        "Cause a scene with a dramatic argument"
    ])
    
    if choice == 1:
        type_text("You slip away to the kitchen and create a small, contained fire.")
        type_text("As staff rush to deal with it, you sneak past distracted guards.")
        game_state.ml_trust += 2
        game_state.bunny_affection += 1
    elif choice == 2:
        type_text("Using Bunny's hacking capabilities, you trigger the fire alarm.")
        type_text("In the confusion, you and Jungkook slip away unnoticed.")
        game_state.ml_trust += 3
        game_state.bunny_affection += 2
    else:
        type_text("You stage a dramatic argument with Jungkook, drawing everyone's attention.")
        type_text("While security is distracted, you both slip away to the west wing.")
        game_state.ml_trust += 4
        game_state.bunny_affection += 1
    
    # Diamond retrieval
    type_text("\nYou reach the secure room where the diamond is kept.")
    type_text("BUNNY: Host! The room has biometric security. You'll need Commissioner Park's fingerprint.")
    
    choice = make_choice("How do you get the Commissioner's fingerprint?", [
        "Steal his wine glass when he's not looking",
        "Create a reason for him to touch a special surface",
        "Have Yoongi create a fingerprint replica from database records"
    ])
    
    if choice == 1:
        type_text("You discreetly swap his wine glass with an identical one.")
        type_text("You successfully lift his fingerprint from the glass.")
        game_state.ml_trust += 2
        game_state.bunny_affection += 1
    elif choice == 2:
        type_text("You bump into him, 'accidentally' spilling wine on his jacket.")
        type_text("As he helps you up, he touches a prepared surface that captures his print.")
        game_state.ml_trust += 3
        game_state.bunny_affection += 2
    else:
        type_text("You contact Yoongi who creates a fingerprint replica from security database records.")
        type_text("The replica works perfectly on the biometric scanner.")
        game_state.ml_trust += 2
        game_state.bunny_affection += 2
        game_state.met_yoongi = True
    
    type_text("\nThe security system disengages. You enter the room and find the Crimson Diamond.")
    type_text("BUNNY: Host! The diamond is emitting unusual energy readings.")
    type_text("BUNNY: It seems to be... calling to you somehow.")
    
    choice = make_choice("What do you do with the diamond?", [
        "Take it quickly and escape",
        "Study it first to understand its properties",
        "Leave it and set a trap for the Commissioner"
    ])
    
    if choice == 1:
        type_text("You grab the diamond and make your escape through pre-planned routes.")
        type_text("Mission successful, but you have questions about the diamond's nature.")
        game_state.ml_trust += 2
        game_state.mission_success = True
    elif choice == 2:
        type_text("You take a moment to study the diamond. It seems to pulse with energy.")
        type_text("As you touch it, visions flash through your mind - past, present, and future.")
        game_state.ml_trust += 4
        game_state.bunny_affection += 3
        game_state.mission_success = True
    else:
        type_text("You leave the diamond and set up surveillance to catch the Commissioner.")
        type_text("When he arrives, you record him admitting to the theft and his other crimes.")
        game_state.ml_trust += 3
        game_state.mission_success = True
    
    # Romantic moment after the mission
    type_text(f"\nAfter the mission, {game_state.ml_name.split()[1]} takes you to the rooftop of his building.")
    type_text("The city lights spread out before you like a sea of stars.")
    type_text(f"{game_state.ml_name.split()[1].upper()}: Tonight was incredible. You were amazing.")
    
    choice = make_choice("How do you respond to the compliment?", [
        "It was nothing. Just doing my job.",
        "I couldn't have done it without you.",
        "You're not so bad yourself, partner."
    ])
    
    if choice == 1:
        type_text(f"{game_state.ml_name.split()[1].upper()}: (frowning) Always so modest. You were exceptional.")
        game_state.ml_trust += 1
    elif choice == 2:
        type_text(f"{game_state.ml_name.split()[1].upper()}: (smiling) We make a good team. Maybe we should partner more often.")
        game_state.ml_trust += 3
    else:
        type_text(f"{game_state.ml_name.split()[1].upper()}: (laughing) Partner? I was thinking something more... permanent.")
        game_state.ml_trust += 4
    
    type_text("He steps closer, the city lights reflecting in his eyes.")
    type_text(f"{game_state.ml_name.split()[1].upper()}: These missions... they're just excuses to spend time with you.")
    
    choice = make_choice("The moment feels significant. What do you do?", [
        "Step closer and kiss him",
        "Take his hand and smile",
        "Make a joke to lighten the mood"
    ])
    
    if choice == 1:
        type_text("You close the distance between you and kiss him under the stars.")
        type_text("The world fades away until there's only the two of you and this perfect moment.")
        game_state.ml_trust += 5
        game_state.bunny_affection += 3
    elif choice == 2:
        type_text("You take his hand, lacing your fingers together with a soft smile.")
        type_text("He brings your hand to his lips, kissing it gently.")
        game_state.ml_trust += 4
        game_state.bunny_affection += 2
    else:
        type_text("You make a joke about rooftop romance clichés, and he laughs.")
        type_text("The tension breaks, but you can tell he's slightly disappointed.")
        game_state.ml_trust += 2
        game_state.bunny_affection += 1
    
    # Cap the trust level
    game_state.ml_trust = min(game_state.ml_trust, 70)
    game_state.bunny_affection = min(game_state.bunny_affection, 20)
    
    return game_state

def mission_3_eternal_bond(game_state):
    """The third mission: Eternal Bond - Marriage and Family"""
    type_text("\n\nMISSION 3: ETERNAL BOND")
    type_text("Genre: Romance & Family")
    type_text("Objective: Build a life together and start a family")
    print_separator()
    
    type_text("BUNNY: Host! Our next mission is... your life together!")
    time.sleep(1)
    type_text("BUNNY: The system indicates this is a long-term relationship simulation.")
    time.sleep(1)
    type_text("BUNNY: You'll experience marriage, family life, and growing old together.")
    time.sleep(1)
    
    # Proposal scene
    if game_state.ml_trust >= 40 and not game_state.marriage_proposal:
        type_text(f"\n{game_state.ml_name.split()[1].upper()}: There's something I've been meaning to ask you.")
        type_text(f"{game_state.ml_name.split()[1].upper()}: These past months with you have been the best of my life.")
        type_text(f"{game_state.ml_name.split()[1].upper()}: Will you make me the happiest man alive and marry me?")
        
        choice = make_choice("How do you respond to the proposal?", [
            "Yes! A thousand times yes!",
            "I need to think about this...",
            "Let's live together first before marriage"
        ])
        
        if choice == 1:
            type_text("Tears of joy fill your eyes as you say yes.")
            type_text(f"{game_state.ml_name.split()[1].upper()}: (smiling through tears) I promise to make you happy every day.")
            game_state.ml_trust += 10
            game_state.marriage_proposal = True
            game_state.married = True
        elif choice == 2:
            type_text("You see the disappointment in his eyes but appreciate your honesty.")
            type_text(f"{game_state.ml_name.split()[1].upper()}: I understand. Take all the time you need.")
            game_state.ml_trust -= 5
        else:
            type_text("He nods, understanding your practical approach to relationships.")
            type_text(f"{game_state.ml_name.split()[1].upper()}: Whatever makes you comfortable. I just want to be with you.")
            game_state.ml_trust += 3
    
    # Wedding planning
    if game_state.marriage_proposal:
        type_text("\n\nWEDDING PLANNING")
        type_text("You begin planning your wedding with Jung Hoseok's help.")
        type_text("HOSEOK: Darling! This will be the event of the season! Leave it to me!")
        game_state.met_hoseok = True
        
        choice = make_choice("What kind of wedding do you want?", [
            "A large, traditional wedding with all your friends",
            "A small, intimate ceremony with just close family",
            "A destination wedding somewhere exotic"
        ])
        
        if choice == 1:
            type_text("You plan a grand wedding with all the BTS members in attendance.")
            type_text("It will be a celebration to remember for years to come.")
            game_state.ml_trust += 3
        elif choice == 2:
            type_text("You opt for a small, intimate ceremony with just your closest friends.")
            type_text("It will be a deeply personal and meaningful day.")
            game_state.ml_trust += 4
        else:
            type_text("You choose a destination wedding on a tropical island.")
            type_text("It will be a romantic getaway combined with your ceremony.")
            game_state.ml_trust += 5
        
        # Wedding day
        type_text("\n\nWEDDING DAY")
        type_text("The day arrives, and you look breathtaking in your wedding attire.")
        type_text("All your friends are there: Yoongi, Namjoon, Hoseok, and even Jimin who reconciled with you.")
        type_text("As you walk down the aisle, your eyes meet your partner's, filled with love.")
        
        type_text(f"{game_state.ml_name.split()[1].upper()}: (whispering during vows) I've loved you from the moment I saw you.")
        type_text(f"{game_state.ml_name.split()[1].upper()}: I promise to cherish and protect you for all our days.")
        
        choice = make_choice("What do you whisper in your vows?", [
            "You're my destiny. I'll love you forever.",
            "Thank you for choosing me. I'll make you happy.",
            "Through all missions and lifetimes, I'll find you."
        ])
        
        if choice == 1:
            type_text("Tears fill his eyes as he hears your heartfelt vows.")
            game_state.ml_trust += 5
        elif choice == 2:
            type_text("He smiles, squeezing your hands gently during the ceremony.")
            game_state.ml_trust += 4
        else:
            type_text("A look of recognition passes between you, as if remembering other lifetimes.")
            game_state.ml_trust += 6
        
        type_text("\nThe reception is filled with joy, laughter, and heartfelt speeches.")
        type_text("YOONGI: (unexpectedly emotional) I've never seen him this happy. Take care of him.")
        type_text("NAMJOON: (poetic) Your love is like a perfect verse in life's song.")
        type_text("HOSEOK: (energetic) Let's dance! This celebration needs more joy!")
        type_text("JIMIN: (teary) I'm so sorry for everything. Thank you for forgiving me.")
        
        game_state.met_jimin = True
        game_state.married = True
    
    # Married life
    if game_state.married:
        type_text("\n\nMARRIED LIFE")
        type_text("You settle into married life, learning each other's habits and routines.")
        type_text(f"{game_state.ml_name.split()[1].upper()}: (making breakfast) I never knew domestic life could be this fulfilling.")
        
        # Children decision
        if game_state.ml_trust >= 50 and not game_state.has_children:
            type_text(f"\n{game_state.ml_name.split()[1].upper()}: Have you ever thought about... expanding our family?")
            
            choice = make_choice("How do you feel about having children?", [
                "Yes! I'd love to have a family with you",
                "I'm not sure I'm ready for children yet",
                "Maybe we should adopt or foster first"
            ])
            
            if choice == 1:
                type_text("His face lights up with joy at your enthusiasm.")
                type_text(f"{game_state.ml_name.split()[1].upper()}: We'll raise our children with so much love.")
                game_state.ml_trust += 5
                game_state.has_children = True
            elif choice == 2:
                type_text("He nods understandingly, though you see a hint of disappointment.")
                type_text(f"{game_state.ml_name.split()[1].upper()}: Whenever you're ready, or never if that's your choice.")
                game_state.ml_trust += 1
            else:
                type_text("He considers this thoughtfully.")
                type_text(f"{game_state.ml_name.split()[1].upper()}: That's a beautiful idea. So many children need loving homes.")
                game_state.ml_trust += 3
                game_state.has_children = True
        
        # Pregnancy and birth if applicable
        if game_state.has_children:
            type_text("\n\nEXPANDING YOUR FAMILY")
            type_text("After some time, you discover you're pregnant (or adoption is finalized).")
            type_text(f"{game_state.ml_name.split()[1].upper()}: (teary-eyed) We're going to be parents. I can't believe it.")
            
            type_text("Dr. Kim Seokjin helps with your prenatal care and delivery.")
            type_text("JIN: (professional but warm) Everything looks perfect. Your baby is healthy.")
            game_state.met_jin = True
            
            type_text("\nThe day arrives when your child comes into the world.")
            type_text(f"{game_state.ml_name.split()[1].upper()}: (cradling your baby) They're perfect. Just like you.")
            
            choice = make_choice("What do you name your child?", [
                "A traditional family name",
                "A name with special meaning to both of you", 
                "Let your partner choose the name"
            ])
            
            if choice == 1:
                type_text("You choose a traditional name that honors your heritage.")
                game_state.ml_trust += 2
            elif choice == 2:
                type_text("You select a name that represents your unique love story.")
                game_state.ml_trust += 3
            else:
                type_text("You let your partner choose, wanting to honor his happiness.")
                game_state.ml_trust += 4
            
            type_text("\nYour friends visit to meet the new addition to your family.")
            type_text("YOONGI: (unexpectedly good with babies) Who would've thought I'd be a natural?")
            type_text("NAMJOON: (philosophical) Each new life is a universe of possibilities.")
            type_text("HOSEOK: (excited) I'll teach them to dance! Everyone should know how to dance!")
            type_text("JIMIN: (gentle) They're so precious. I'll be the best uncle ever.")
            type_text("JIN: (proud) Another successful delivery! My work here is done.")
        
        # Family life
        type_text("\n\nFAMILY LIFE")
        type_text("Years pass, filled with love, challenges, and growing together.")
        type_text("You watch your child grow, each day a new adventure.")
        type_text(f"{game_state.ml_name.split()[1].upper()}: (watching you play with your child) This is everything I ever wanted.")
        
        type_text("\nYour relationship deepens through shared experiences:")
        type_text("- Teaching your child to walk and talk")
        type_text("- Family vacations and traditions")
        type_text("- Supporting each other through difficult times")
        type_text("- Celebrating anniversaries and milestones")
        
        type_text(f"\n{game_state.ml_name.split()[1].upper()}: (on your 10th anniversary) A decade together, and I love you more each day.")
        
        choice = make_choice("How do you reflect on your life together?", [
            "It's been the greatest adventure of my life",
            "I'm grateful for every moment, even the hard ones",
            "I can't imagine my life without you and our family"
        ])
        
        if choice == 1:
            type_text("He smiles, pulling you close. 'The adventure is just beginning.'")
            game_state.ml_trust += 3
        elif choice == 2:
            type_text("He nods. 'The challenges made us stronger together.'")
            game_state.ml_trust += 2
        else:
            type_text("Tears fill his eyes. 'You and our family are my whole world.'")
            game_state.ml_trust += 4
    
    # Golden years
    type_text("\n\nGOLDEN YEARS")
    type_text("As you grow older together, your love deepens in new ways.")
    type_text("You watch your children start families of their own.")
    type_text("Grandchildren fill your home with joy and laughter.")
    
    type_text(f"{game_state.ml_name.split()[1].upper()}: (holding your hand, older now) Every gray hair was worth it for this life with you.")
    
    type_text("\nYour friends remain close through the years:")
    type_text("YOONGI: (still sharp) Retirement suits me. More time for music.")
    type_text("NAMJOON: (wise) Love is the answer to every question life asks.")
    type_text("HOSEOK: (still energetic) Dance keeps you young! Come on, try it!")
    type_text("JIMIN: (content) Family isn't always blood. It's who loves you.")
    type_text("JIN: (retired but still handsome) I may have retired, but I'm still worldwide handsome!")
    
    type_text(f"\n{game_state.ml_name.split()[1].upper()}: (looking at you with a lifetime of love) If I had to do it all over again...")
    type_text(f"{game_state.ml_name.split()[1].upper()}: I'd find you in every lifetime. I'd choose you every time.")
    
    choice = make_choice("In your golden years, what brings you the most joy?", [
        "Seeing our family grow and thrive",
        "The quiet moments we share together",
        "Knowing we built this beautiful life against all odds"
    ])
    
    if choice == 1:
        type_text("He smiles. 'Our legacy is love. Nothing could be better.'")
        game_state.ml_trust += 2
    elif choice == 2:
        type_text("He squeezes your hand. 'The quiet moments were always my favorite.'")
        game_state.ml_trust += 3
    else:
        type_text("Tears fill his eyes. 'You were always worth any obstacle.'")
        game_state.ml_trust += 4
    
    type_text("\nAs your life together reaches its twilight, you have no regrets.")
    type_text("Your love story spanned decades, weathered challenges, and created a beautiful family.")
    type_text("BUNNY: Host! Life simulation complete. You've achieved a 'Happily Ever After' ending.")
    
    game_state.mission_success = True
    game_state.ml_trust = min(game_state.ml_trust, 70)
    
    return game_state

def show_mission_results(game_state, mission_number):
    """Display the results of the mission with enhanced details"""
    print_separator()
    
    if mission_number == 1:
        type_text("MISSION COMPLETE: SPIDER VENOM")
    elif mission_number == 2:
        type_text("MISSION COMPLETE: THE CRIMSON DIAMOND")
    else:
        type_text("LIFE SIMULATION COMPLETE: ETERNAL BOND")
    
    print_separator()
    
    type_text(f"Mission Status: {game_state.mission_success}")
    type_text(f"{game_state.ml_name.split()[1]} Trust Level: {game_state.ml_trust}/70")
    game_state.update_relationship()
    type_text(f"Relationship with {game_state.ml_name.split()[1]}: {game_state.relationship.name}")
    type_text(f"Bunny Affection: {game_state.bunny_affection}/20")
    
    # Additional characters met
    allies = [game_state.ml_name]
    if game_state.met_yoongi:
        allies.append("Min Yoongi")
    if game_state.met_namjoon:
        allies.append("Kim Namjoon")
    if game_state.met_jin:
        allies.append("Kim Seokjin")
    if game_state.met_hoseok:
        allies.append("Jung Hoseok")
    if game_state.met_jimin:
        allies.append("Park Jimin")
    
    type_text("Allies Met: " + ", ".join(allies))
    
    # Uncovered secrets
    secrets = []
    if game_state.ml_trust >= 5:
        secrets.append("Illegal dumping by Kim Enterprises")
    if game_state.learned_about_jimin:
        secrets.append("Jimin's involvement in the conspiracy")
    if game_state.ml_trust >= 20:
        secrets.append(f"{game_state.ml_name.split()[1]}'s personal interest in you")
    if game_state.marriage_proposal:
        secrets.append("Marriage proposal")
    if game_state.married:
        secrets.append("Wedding ceremony")
    if game_state.has_children:
        secrets.append("Family expansion")
    
    if secrets:
        type_text("Milestones Reached: " + ", ".join(secrets))
    
    print_separator()
    
    # Relationship assessment
    if game_state.relationship.value >= RelationshipLevel.FAMILY.value:
        type_text(f"BUNNY: Host! You've built a beautiful life with {game_state.ml_name.split()[1]}-ssi!")
        type_text(f"BUNNY: Your love story spans decades and generations!")
    elif game_state.relationship.value >= RelationshipLevel.MARRIED.value:
        type_text(f"BUNNY: Host! You're married to {game_state.ml_name.split()[1]}-ssi!")
        type_text(f"BUNNY: Your wedding was beautiful!")
    elif game_state.relationship.value >= RelationshipLevel.PARTNERS.value:
        type_text(f"BUNNY: Host! You and {game_state.ml_name.split()[1]}-ssi are partners in life!")
        type_text(f"BUNNY: Your bond is unbreakable!")
    elif game_state.relationship.value >= RelationshipLevel.SOMETHING_MORE.value:
        type_text(f"BUNNY: Host! The romantic tension between you and {game_state.ml_name.split()[1]}-ssi is off the charts!")
        type_text(f"BUNNY: {game_state.ml_name.split()[1]} definitely has feelings for you!")
    elif game_state.relationship.value >= RelationshipLevel.CLOSE_FRIENDS.value:
        type_text(f"BUNNY: Host! {game_state.ml_name.split()[1]}-ssi seems to genuinely care about you!")
        type_text(f"BUNNY: I think {game_state.ml_name.split()[1]} could become a strong ally!")
    else:
        type_text(f"BUNNY: Host, we still need to be careful around {game_state.ml_name}.")
        type_text(f"BUNNY: But {game_state.ml_name.split()[1]} has proven somewhat trustworthy.")
    
    if mission_number < 3:
        type_text("BUNNY: The system is preparing our next mission...")
        time.sleep(2)
        
        if mission_number == 1:
            if "Romance Path" in str(game_state.mission_success):
                type_text("BUNNY: It looks like we're being sent undercover as a couple!")
                type_text("BUNNY: Mission 2: The Crimson Diamond - A high-society jewel heist!")
            elif "Independent Path" in str(game_state.mission_success):
                type_text("BUNNY: We're being tasked with infiltrating from the outside!")
                type_text("BUNNY: Mission 2: Neon Neon - Underground racing circuit infiltration!")
            else:
                type_text("BUNNY: We're being placed in protective custody at a luxury resort!")
                type_text("BUNNY: Mission 2: Paradise Paradox - Not everything is as it seems!")
        else:
            type_text("BUNNY: Our next mission is a life simulation!")
            type_text("BUNNY: Mission 3: Eternal Bond - Marriage and family life!")
    
    time.sleep(1.5)
    type_text("BUNNY: But first, let's return to the System Hub to debrief.")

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
    
    # Play Mission 1
    game_state = mission_1_spider_venom(game_state)
    
    # Show results
    show_mission_results(game_state, 1)
    
    # Ask if player wants to continue
    choice = make_choice("Would you like to continue to the next mission?", [
        "Yes, continue the adventure!",
        "No, exit the game for now"
    ])
    
    if choice == 1:
        # Play Mission 2
        game_state = mission_2_crimson_diamond(game_state)
        
        # Show results
        show_mission_results(game_state, 2)
        
        # Ask if player wants to continue to family life
        choice = make_choice("Would you like to experience life and family with your love?", [
            "Yes, I want to see our life together!",
            "No, I'm satisfied with where the story ends"
        ])
        
        if choice == 1:
            # Play Mission 3 - Life and Family
            game_state = mission_3_eternal_bond(game_state)
            
            # Show final results
            show_mission_results(game_state, 3)
            
            type_text("\n\nCongratulations! You've completed the full story arc!")
            type_text("From strangers to partners to building a family together.")
            type_text("Thank you for experiencing this love story!")
        else:
            type_text("BUNNY: Understood! We'll end the simulation here.")
            type_text("Thank you for playing through the first two missions!")
    else:
        type_text("BUNNY: Okay, Host! We'll resume our missions later.")
    
    type_text("Thank you for playing Creatures World: Multiverse Agent!")
    type_text("Game Over")

if __name__ == "__main__":
    main()


'''
PS D:\work\previous work\python projects\Creatures World Multiverse Agent - Python Text Adventure> & "C:/Program Files/Python312/python.exe" "d:/work/previous work/python projects/Creatures World Multiverse Agent - Python Text Adventure/creatures_world.py"

============================================================

CREATURES WORLD: MULTIVERSE AGENT
Personalization Setup

============================================================

Enter your name: 

Choose your Main Love Interest:

============================================================

Who will be your romantic interest in the story?
1. Jeon Jungkook (CEO)
2. Min Yoongi (Security Chief)
3. Kim Namjoon (Researcher)
4. Kim Seokjin (Doctor)
5. Jung Hoseok (Event Planner)

Enter your choice (1-5): 1 

============================================================

Excellent choice! Jeon Jungkook will be your main love interest.

============================================================

CREATURES WORLD: MULTIVERSE AGENT
A Text-Based Adventure Game

============================================================

============================================================
============================================================

Initializing system...
Connecting to Multiverse Network...
Loading host profile: KIM TAEHYUNG
System Guard: BUNNY activated
BUNNY: Hello Host! I'm your System Guard Bunny!
BUNNY: Together, we'll be completing missions across different stories.
BUNNY: Our first mission is starting now!
MISSION 1: SPIDER VENOM
Genre: Noir Thriller
Objective: Escape captivity and uncover the conspiracy

============================================================

BUNNY: Host! Quick, we've been dropped into 'Spider Venom'!
BUNNY: According to the story parameters, you've been kidnapped!
BUNNY: People are coming to sell you in 15 minutes!
BUNNY: We need to get you out of here!

============================================================

What do you do?
1. Panic and yell for help
2. Stay calm and assess your surroundings
3. Check your pockets for anything useful

Enter your choice (1-3): 3

============================================================

You manage to reach into your pocket and find a paperclip.
It's not much, but it might be useful somehow.
BUNNY: Okay, I'm accessing the story parameters...
BUNNY: It seems you were kidnapped because you discovered something about the Jeon Corporation.
BUNNY: The CEO, Jeon Jungkook, might be involved. But the data is unclear.

============================================================

How do you attempt to escape?
1. Try to pick the lock with your paperclip
2. Look for something to break the door
3. Wait for your captors to arrive and try to negotiate

Enter your choice (1-3): 1

============================================================

You carefully bend the paperclip and attempt to pick the lock.
After a few tense moments, you hear a satisfying click!
The door is unlocked! You slowly push it open.
You've escaped the room, but you're still in the warehouse.
You need to find a way out before your captors discover you're gone.
Suddenly, you hear a commotion outside - shouts, then silence.
The door swings open to reveal a tall, well-dressed man with intense eyes.
STRANGER: Kim Taehyung? I'm here to get you out.
BUNNY: That's him! That's Jeon Jungkook!

============================================================

How do you respond to Jungkook?
============================================================

How do you respond to Jungkook?
1. Who are you? How do you know my name?

How do you respond to Jungkook?
1. Who are you? How do you know my name?
How do you respond to Jungkook?
1. Who are you? How do you know my name?
1. Who are you? How do you know my name?
2. Thank goodness! I need to get out of here.
3. Stay back! I don't trust you.
2. Thank goodness! I need to get out of here.
3. Stay back! I don't trust you.

3. Stay back! I don't trust you.


Enter your choice (1-3): 2
Enter your choice (1-3): 2


============================================================
============================================================

JUNGKOOK: Follow me. I have a car waiting outside.



JUNGKOOK: Follow me. I have a car waiting outside.
Jungkook leads you through the warehouse to an exit.
Outside, a black car is waiting with the engine running.
JUNGKOOK: Get in. We need to talk.

============================================================

Do you get in the car with Jungkook?
1. Get in the car
2. Refuse and try to escape on your own
3. Ask more questions first

Enter your choice (1-3): 1

============================================================

You get in the car. Jungkook slides into the driver's seat and speeds away.
JUNGKOOK: You uncovered something dangerous about my company.
JUNGKOOK: But the truth is more complicated than you think.

The car speeds through the city as you try to process everything.
JUNGKOOK: The people who kidnapped you weren't my employees.
JUNGKOOK: They work for a rival company trying to frame me.

============================================================

How do you respond?
1. Why should I believe you?
2. What did I discover that was so important?
3. Just take me to the police station

Enter your choice (1-3): 2

============================================================

JUNGKOOK: Documents about illegal chemical dumping.
JUNGKOOK: But it wasn't my company - it was Kim Enterprises framing us.
BUNNY: Host! That's your family's company!
The car pulls up to a sleek high-rise building.
JUNGKOOK: This is my private apartment. You'll be safe here.

A man with sharp features and pink hair enters the room.
MAN: I'm Min Yoongi, head of security for Jeon Jungkook.
YOONGI: I've been monitoring the situation from the security center.

============================================================

Yoongi looks at you intently. How do you respond?
1. Can you prove Jungkook isn't behind this?
2. What do you know about my family's involvement?
3. I just want to go home

Enter your choice (1-3): 2

============================================================

YOONGI: Your brother Jimin authorized the illegal dumping cover-up.
YOONGI: When you discovered it, he panicked and had you kidnapped.

The next morning, you're woken by voices in the next room.
You recognize Jungkook's voice and another man with a deep, calm tone.
BUNNY: Host! My sensors identify the other voice as Kim Namjoon.
BUNNY: He's the head of Kim Foundation and your distant cousin.
You enter the room to find Jungkook and Namjoon studying documents.
NAMJOON: (smiling) Ah, Taehyung-ssi. I'm glad you're safe.
NAMJOON: I've been investigating the illegal dumping for months.
NAMJOON: Your discovery finally gave us the evidence we needed.

============================================================

How do you interact with Namjoon?
1. What exactly is happening? I need full transparency.
2. Is my brother really involved in this?
3. I want to help bring the culprits to justice.

Enter your choice (1-3): 3

============================================================

JUNGKOOK: (proud smile) I knew you were different.
JUNGKOOK: Together, we'll make sure justice is served.
NAMJOON: Excellent. I'll arrange a meeting with my legal team.
BUNNY: Host! Mission parameters updating!
BUNNY: New objective: Work with Jungkook and Namjoon to expose the truth.
Namjoon leaves, and Jungkook turns to you.
JUNGKOOK: This will be dangerous. They know you're with me now.
JUNGKOOK: I can place you in protective custody if you want.

============================================================

What do you decide?
1. I want to stay and help you. We're in this together now.
2. I need time to process everything. Protective custody might be best.
3. I have my own plan. I'll work independently but share information.

Enter your choice (1-3): 1

============================================================

JUNGKOOK: (genuinely touched) Thank you for trusting me.
JUNGKOOK: I promise I won't let anything happen to you.
He takes your hand, and for a moment, the world narrows to just his earnest gaze.

============================================================

MISSION COMPLETE: SPIDER VENOM

============================================================

Mission Status: Complete with Romance Path
Jungkook Trust Level: 20/70
Relationship with Jungkook: CLOSE_FRIENDS
Bunny Affection: 20/20
Allies Met: Jeon Jungkook, Min Yoongi, Kim Namjoon
Milestones Reached: Illegal dumping by Kim Enterprises, Jimin's involvement in the conspiracy, Jungkook's personal interest in you

============================================================

BUNNY: Host! Jungkook-ssi seems to genuinely care about you!
BUNNY: I think Jungkook could become a strong ally!
BUNNY: The system is preparing our next mission...
BUNNY: It looks like we're being sent undercover as a couple!
BUNNY: Mission 2: The Crimson Diamond - A high-society jewel heist!
BUNNY: But first, let's return to the System Hub to debrief.

============================================================

Would you like to continue to the next mission?
1. Yes, continue the adventure!
2. No, exit the game for now

Enter your choice (1-2): 1

============================================================



MISSION 2: THE CRIMSON DIAMOND
Genre: Heist Romance
Objective: Infiltrate a high-society gala and retrieve the Crimson Diamond

============================================================

BUNNY: Host! Our next mission is a high-stakes jewel heist!
BUNNY: We need to infiltrate the annual Kim Foundation Gala.
BUNNY: The Crimson Diamond has been stolen, and we need to retrieve it.
BUNNY: Jungkook will be your partner for this mission!

JUNGKOOK: I've arranged our cover story.
JUNGKOOK: We're attending as a wealthy couple from Singapore.
JUNGKOOK: Our target is Commissioner Park, who's suspected of fencing the diamond.

============================================================

How do you prepare for the gala?
1. Focus on memorizing the guest list and layout
2. Practice your cover story and mannerisms
3. Concentrate on the security systems and escape routes

Enter your choice (1-3): 2

============================================================

You practice your accent and backstory with Jungkook.
The two of you develop convincing chemistry as a couple.

The night of the gala arrives. You look stunning in your evening wear.
JUNGKOOK: (whispering) You look beautiful tonight. Ready for this?

============================================================

How do you respond?
1. Nervous but ready. Let's do this.
2. I was born ready. This is exciting!
3. Just follow my lead. I've got a plan.

Enter your choice (1-3): 2

============================================================

JUNGKOOK: (chuckling) I love your enthusiasm. Let's make this memorable.

You enter the glittering ballroom filled with Seoul's elite.
BUNNY: Host! I'm detecting the diamond's energy signature in the west wing.
BUNNY: But you'll need to create a distraction to get past security.

============================================================

How do you create a distraction?
1. Start a small fire in the kitchen
2. Trigger the fire alarm remotely
3. Cause a scene with a dramatic argument

Enter your choice (1-3): 2

============================================================

Using Bunny's hacking capabilities, you trigger the fire alarm.
In the confusion, you and Jungkook slip away unnoticed.

You reach the secure room where the diamond is kept.
BUNNY: Host! The room has biometric security. You'll need Commissioner Park's fingerprint.

============================================================

How do you get the Commissioner's fingerprint?
1. Steal his wine glass when he's not looking
2. Create a reason for him to touch a special surface
3. Have Yoongi create a fingerprint replica from database records

Enter your choice (1-3): 2

============================================================

You bump into him, 'accidentally' spilling wine on his jacket.
As he helps you up, he touches a prepared surface that captures his print.

The security system disengages. You enter the room and find the Crimson Diamond.
BUNNY: Host! The diamond is emitting unusual energy readings.
BUNNY: It seems to be... calling to you somehow.

============================================================

What do you do with the diamond?
1. Take it quickly and escape
2. Study it first to understand its properties
3. Leave it and set a trap for the Commissioner

Enter your choice (1-3): 2

============================================================

You take a moment to study the diamond. It seems to pulse with energy.
As you touch it, visions flash through your mind - past, present, and future.

After the mission, Jungkook takes you to the rooftop of his building.
The city lights spread out before you like a sea of stars.
JUNGKOOK: Tonight was incredible. You were amazing.

============================================================

How do you respond to the compliment?
1. It was nothing. Just doing my job.
2. I couldn't have done it without you.
3. You're not so bad yourself, partner.

Enter your choice (1-3): 3

============================================================

JUNGKOOK: (laughing) Partner? I was thinking something more... permanent.
He steps closer, the city lights reflecting in his eyes.
JUNGKOOK: These missions... they're just excuses to spend time with you.

============================================================

The moment feels significant. What do you do?
1. Step closer and kiss him
2. Take his hand and smile
3. Make a joke to lighten the mood

Enter your choice (1-3): 1

============================================================

You close the distance between you and kiss him under the stars.
The world fades away until there's only the two of you and this perfect moment.

============================================================

MISSION COMPLETE: THE CRIMSON DIAMOND

============================================================

Mission Status: True
Jungkook Trust Level: 45/70
Relationship with Jungkook: SOMETHING_MORE
Bunny Affection: 20/20
Allies Met: Jeon Jungkook, Min Yoongi, Kim Namjoon
Milestones Reached: Illegal dumping by Kim Enterprises, Jimin's involvement in the conspiracy, Jungkook's personal interest in you

============================================================

BUNNY: Host! The romantic tension between you and Jungkook-ssi is off the charts!
BUNNY: Jungkook definitely has feelings for you!
BUNNY: The system is preparing our next mission...
BUNNY: Our next mission is a life simulation!
BUNNY: Mission 3: Eternal Bond - Marriage and family life!
BUNNY: But first, let's return to the System Hub to debrief.

============================================================

Would you like to experience life and family with your love?
1. Yes, I want to see our life together!
2. No, I'm satisfied with where the story ends

Enter your choice (1-2): 1

============================================================



MISSION 3: ETERNAL BOND
Genre: Romance & Family
Objective: Build a life together and start a family

============================================================

BUNNY: Host! Our next mission is... your life together!
BUNNY: The system indicates this is a long-term relationship simulation.
BUNNY: You'll experience marriage, family life, and growing old together.

JUNGKOOK: There's something I've been meaning to ask you.
JUNGKOOK: These past months with you have been the best of my life.
JUNGKOOK: Will you make me the happiest man alive and marry me?

============================================================

How do you respond to the proposal?
1. Yes! A thousand times yes!
2. I need to think about this...
3. Let's live together first before marriage

Enter your choice (1-3): 1

============================================================

Tears of joy fill your eyes as you say yes.
JUNGKOOK: (smiling through tears) I promise to make you happy every day.


WEDDING PLANNING
You begin planning your wedding with Jung Hoseok's help.
HOSEOK: Darling! This will be the event of the season! Leave it to me!

============================================================

What kind of wedding do you want?
1. A large, traditional wedding with all your friends
2. A small, intimate ceremony with just close family
3. A destination wedding somewhere exotic

Enter your choice (1-3): 3

============================================================

You choose a destination wedding on a tropical island.
It will be a romantic getaway combined with your ceremony.


WEDDING DAY
The day arrives, and you look breathtaking in your wedding attire.
All your friends are there: Yoongi, Namjoon, Hoseok, and even Jimin who reconciled with you.
As you walk down the aisle, your eyes meet your partner's, filled with love.
JUNGKOOK: (whispering during vows) I've loved you from the moment I saw you.
JUNGKOOK: I promise to cherish and protect you for all our days.

============================================================

What do you whisper in your vows?
1. You're my destiny. I'll love you forever.
2. Thank you for choosing me. I'll make you happy.
3. Through all missions and lifetimes, I'll find you.

Enter your choice (1-3): 3

============================================================

A look of recognition passes between you, as if remembering other lifetimes.

The reception is filled with joy, laughter, and heartfelt speeches.
YOONGI: (unexpectedly emotional) I've never seen him this happy. Take care of him.
NAMJOON: (poetic) Your love is like a perfect verse in life's song.
HOSEOK: (energetic) Let's dance! This celebration needs more joy!
JIMIN: (teary) I'm so sorry for everything. Thank you for forgiving me.


MARRIED LIFE
You settle into married life, learning each other's habits and routines.
JUNGKOOK: (making breakfast) I never knew domestic life could be this fulfilling.

JUNGKOOK: Have you ever thought about... expanding our family?

============================================================

How do you feel about having children?
1. Yes! I'd love to have a family with you
2. I'm not sure I'm ready for children yet
3. Maybe we should adopt or foster first

Enter your choice (1-3): 1

============================================================

His face lights up with joy at your enthusiasm.
JUNGKOOK: We'll raise our children with so much love.


EXPANDING YOUR FAMILY
After some time, you discover you're pregnant (or adoption is finalized).
JUNGKOOK: (teary-eyed) We're going to be parents. I can't believe it.
Dr. Kim Seokjin helps with your prenatal care and delivery.
JIN: (professional but warm) Everything looks perfect. Your baby is healthy.

The day arrives when your child comes into the world.
JUNGKOOK: (cradling your baby) They're perfect. Just like you.

============================================================

What do you name your child?
1. A traditional family name
2. A name with special meaning to both of you
3. Let your partner choose the name

Enter your choice (1-3): 3

============================================================

You let your partner choose, wanting to honor his happiness.

Your friends visit to meet the new addition to your family.
YOONGI: (unexpectedly good with babies) Who would've thought I'd be a natural?
NAMJOON: (philosophical) Each new life is a universe of possibilities.
HOSEOK: (excited) I'll teach them to dance! Everyone should know how to dance!
JIMIN: (gentle) They're so precious. I'll be the best uncle ever.
JIN: (proud) Another successful delivery! My work here is done.


FAMILY LIFE
Years pass, filled with love, challenges, and growing together.
You watch your child grow, each day a new adventure.
JUNGKOOK: (watching you play with your child) This is everything I ever wanted.

Your relationship deepens through shared experiences:
- Teaching your child to walk and talk
- Family vacations and traditions
- Supporting each other through difficult times
- Celebrating anniversaries and milestones

JUNGKOOK: (on your 10th anniversary) A decade together, and I love you more each day.

============================================================

How do you reflect on your life together?
1. It's been the greatest adventure of my life
2. I'm grateful for every moment, even the hard ones
3. I can't imagine my life without you and our family

Enter your choice (1-3): 3

============================================================

Tears fill his eyes. 'You and our family are my whole world.'


GOLDEN YEARS
As you grow older together, your love deepens in new ways.
You watch your children start families of their own.
Grandchildren fill your home with joy and laughter.
JUNGKOOK: (holding your hand, older now) Every gray hair was worth it for this life with you.

Your friends remain close through the years:
YOONGI: (still sharp) Retirement suits me. More time for music.
NAMJOON: (wise) Love is the answer to every question life asks.
HOSEOK: (still energetic) Dance keeps you young! Come on, try it!
JIMIN: (content) Family isn't always blood. It's who loves you.
JIN: (retired but still handsome) I may have retired, but I'm still worldwide handsome!

JUNGKOOK: (looking at you with a lifetime of love) If I had to do it all over again...
JUNGKOOK: I'd find you in every lifetime. I'd choose you every time.

============================================================

In your golden years, what brings you the most joy?
1. Seeing our family grow and thrive
2. The quiet moments we share together
3. Knowing we built this beautiful life against all odds

Enter your choice (1-3): 3

============================================================

Tears fill his eyes. 'You were always worth any obstacle.'

As your life together reaches its twilight, you have no regrets.
Your love story spanned decades, weathered challenges, and created a beautiful family.
BUNNY: Host! Life simulation complete. You've achieved a 'Happily Ever After' ending.

============================================================

LIFE SIMULATION COMPLETE: ETERNAL BOND

============================================================

Mission Status: True
Jungkook Trust Level: 70/70
Relationship with Jungkook: FAMILY
Bunny Affection: 20/20
Allies Met: Jeon Jungkook, Min Yoongi, Kim Namjoon, Kim Seokjin, Jung Hoseok, Park Jimin
Milestones Reached: Illegal dumping by Kim Enterprises, Jimin's involvement in the conspiracy, Jungkook's personal interest in you, Marriage proposal, Wedding ceremony, Family expansion

============================================================

BUNNY: Host! You've built a beautiful life with Jungkook-ssi!
BUNNY: Your love story spans decades and generations!
BUNNY: But first, let's return to the System Hub to debrief.


Congratulations! You've completed the full story arc!
From strangers to partners to building a family together.
Thank you for experiencing this love story!
Thank you for playing Creatures World: Multiverse Agent!
Game Over
'''