#!/usr/bin/env python3
"""
Creatures World: Season 2
A text-based adventure game featuring BTS members in new missions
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
        self.met_jungkook = False
        self.met_yoongi = False
        self.idol_suspects = []
        self.han_river_clues = []
        self.supernatural_events = 0
        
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
    type_text("CREATURES WORLD: SEASON 2")
    type_text("K-Pop Mystery & Supernatural Adventures")
    print_separator()
    
    player_name = input("Enter your name: ").strip()
    if not player_name:
        player_name = "Agent"
    
    type_text("\nChoose which mission to start with:")
    mission_choice = make_choice("Which case would you like to investigate first?", [
        "Mission 3: The Idol's Shadow (K-Pop Mystery)",
        "Mission 4: Han River Phantom (Supernatural Mystery)"
    ])
    
    return player_name, mission_choice

def mission_3_idols_shadow(game_state):
    """Mission 3: The Idol's Shadow - K-Pop Mystery"""
    type_text("MISSION 3: THE IDOL'S SHADOW")
    type_text("Genre: K-Pop Mystery")
    type_text("Objective: Go undercover as a trainee to find who's threatening a rising idol")
    print_separator()
    
    type_text("BUNNY: Host! We've been assigned to a new mission!")
    time.sleep(1)
    type_text("BUNNY: A rising idol named Luna is receiving death threats.")
    time.sleep(1)
    type_text("BUNNY: We need to go undercover as a trainee at StarLight Entertainment.")
    time.sleep(1)
    type_text("BUNNY: Our contact is Jungkook, the legendary main vocalist of the company!")
    
    # Introduction to the K-pop world
    type_text("\nYou arrive at the sleek modern building of StarLight Entertainment.")
    type_text("The place buzzes with energy as trainees practice in various rooms.")
    type_text("A man with intense eyes and perfect visuals approaches you.")
    
    type_text("STRANGER: You must be the new trainee. I'm Jungkook.")
    type_text("JUNGKOOK: I'll be your mentor during your time here.")
    type_text("JUNGKOOK: But there's more to your presence here, isn't there?")
    
    game_state.met_jungkook = True
    
    choice = make_choice("How do you respond to Jungkook?", [
        "Play it cool and stick to your cover story",
        "Reveal your true mission to gain his trust",
        "Deflect and ask about the training process"
    ])
    game_state.choices_made.append(choice)
    
    if choice == 1:
        type_text("You maintain your cover as a new trainee from Busan.")
        type_text("JUNGKOOK: (smirking) Okay, let's see what you've got then.")
        game_state.ml_trust += 1
    elif choice == 2:
        type_text("You quietly explain your mission to protect Luna.")
        type_text("JUNGKOOK: (nodding seriously) I had a feeling. I want to help.")
        game_state.ml_trust += 3
    else:
        type_text("You ask about the training schedule and expectations.")
        type_text("JUNGKOOK: (studying you) Straight to business. I like that.")
        game_state.ml_trust += 2
    
    # Meeting the idol and other trainees
    type_text("\nJungkook leads you to a practice room where a group is rehearsing.")
    type_text("A beautiful girl with purple hair is at the center - Luna, the threatened idol.")
    type_text("She looks tired and stressed but performs flawlessly.")
    
    type_text("JUNGKOOK: That's Luna. She's been under a lot of pressure lately.")
    type_text("JUNGKOOK: The threats started after she was chosen for a solo debut.")
    
    # Initial suspects introduction
    type_text("\nYou observe the other trainees in the room:")
    type_text("- Mina: A talented dancer who was competing for the solo debut")
    type_text("- Choi: A vocal coach who seems overly critical of Luna")
    type_text("- Manager Park: Luna's manager who's always hovering nearby")
    type_text("- Jae: A producer who's been giving Luna special attention")
    
    game_state.idol_suspects = ["Mina", "Choi", "Manager Park", "Jae"]
    
    # First practice session
    type_text("\nYour first practice session begins, and Jungkook puts you through your paces.")
    type_text("JUNGKOOK: Let's see your dancing skills. Mirror my movements.")
    
    choice = make_choice("How do you approach the dance practice?", [
        "Focus on perfection, trying to impress Jungkook",
        "Use the opportunity to observe others in the room",
        "Pretend to struggle to maintain your cover as a new trainee"
    ])
    
    if choice == 1:
        type_text("You execute the moves with surprising skill.")
        type_text("JUNGKOOK: (impressed) You're better than I expected.")
        game_state.ml_trust += 2
        game_state.bunny_affection += 1
    elif choice == 2:
        type_text("You watch the others while practicing, noticing Mina's jealous glances.")
        type_text("JUNGKOOK: (noticing your observation) See something interesting?")
        game_state.ml_trust += 3
        game_state.bunny_affection += 2
    else:
        type_text("You deliberately make mistakes, playing the inexperienced trainee.")
        type_text("JUNGKOOK: (frowning) You'll need to work harder to keep up.")
        game_state.ml_trust -= 1
    
    # The first threat
    type_text("\nAfter practice, Luna checks her phone and gasps.")
    type_text("LUNA: Another one... 'Your voice will be silenced forever.'")
    type_text("She shows you the message - sent from an unknown number.")
    
    type_text("JUNGKOOK: (to you) This is the third one this week.")
    type_text("JUNGKOOK: The police can't trace it. They say it's using some kind of encryption.")
    
    choice = make_choice("How do you investigate the threat?", [
        "Examine Luna's phone for digital clues",
        "Ask about who had access to her phone recently",
        "Check the security cameras in the area"
    ])
    
    if choice == 1:
        type_text("BUNNY: Host! I can analyze the message metadata!")
        type_text("BUNNY: The message was sent from inside the building!")
        game_state.bunny_affection += 3
        game_state.ml_trust += 2
    elif choice == 2:
        type_text("LUNA: I left my phone in the practice room during lunch...")
        type_text("LUNA: Anyone could have accessed it then.")
        game_state.ml_trust += 1
    else:
        type_text("JUNGKOOK: The cameras in this hallway were mysteriously offline.")
        type_text("JUNGKOOK: Someone knew what they were doing.")
        game_state.ml_trust += 2
    
    # Building relationship with Jungkook
    type_text("\nLater, Jungkook finds you reviewing security footage.")
    type_text("JUNGKOOK: You're not what I expected from a new trainee.")
    type_text("JUNGKOOK: There's something different about you.")
    
    choice = make_choice("How do you respond?", [
        "Maintain your cover story",
        "Hint at your true purpose",
        "Compliment his teaching skills to change the subject"
    ])
    
    if choice == 1:
        type_text("You stick to your story about being from Busan.")
        type_text("JUNGKOOK: (skeptical) If you say so.")
        game_state.ml_trust += 1
    elif choice == 2:
        type_text("You suggest that you might be there for more than just training.")
        type_text("JUNGKOOK: (smiling) I knew it. Let me help you.")
        game_state.ml_trust += 4
    else:
        type_text("You praise his teaching methods, deflecting the conversation.")
        type_text("JUNGKOOK: (pleased) Well, I have been doing this a while.")
        game_state.ml_trust += 2
    
    # Investigating suspects
    type_text("\nBUNNY: Host! I've analyzed patterns in the threats!")
    type_text("BUNNY: The language suggests someone with musical knowledge!")
    
    choice = make_choice("Which suspect do you investigate first?", [
        "Mina - the rival trainee",
        "Choi - the critical vocal coach", 
        "Manager Park - the always-present manager",
        "Jae - the attentive producer"
    ])
    
    if choice == 1:
        type_text("You find Mina practicing alone in a studio late at night.")
        type_text("MINA: (startled) What are you doing here?")
        type_text("She seems defensive but also genuinely worried about Luna.")
        game_state.idol_suspects.remove("Mina")  # Less suspicious
    elif choice == 2:
        type_text("You overhear Choi arguing with someone on the phone.")
        type_text("CHOI: I told you, she's not ready! The pressure will break her!")
        type_text("He seems overly invested in Luna's career.")
    elif choice == 3:
        type_text("You catch Manager Park going through Luna's bag when she's not around.")
        type_text("MANAGER PARK: (flustered) Just... organizing her things!")
        type_text("His behavior seems suspicious.")
    else:
        type_text("You find Jae working on a song that sounds strangely threatening.")
        type_text("JAE: (smiling) Just working on some new material. Inspiration strikes!")
        type_text("The lyrics are unsettlingly similar to the threats.")
    
    # The rehearsal incident
    type_text("\nDuring a rehearsal, a heavy light fixture falls, nearly hitting Luna.")
    type_text("JUNGKOOK: (pushing her out of the way) That was too close!")
    type_text("JUNGKOOK: That fixture was securely installed. This wasn't an accident.")
    
    choice = make_choice("How do you investigate the incident?", [
        "Examine the fixture for tampering evidence",
        "Check who had access to the lighting controls",
        "Review security footage of the area"
    ])
    
    if choice == 1:
        type_text("You find evidence that the bolts were deliberately loosened.")
        type_text("BUNNY: Host! I detect traces of a specific perfume on the fixture!")
        game_state.bunny_affection += 2
        game_state.ml_trust += 2
    elif choice == 2:
        type_text("The lighting controls were accessed by someone using Manager Park's code.")
        type_text("MANAGER PARK: I didn't do it! Someone must have stolen my access!")
        game_state.ml_trust += 3
    else:
        type_text("The footage shows a shadowy figure near the lights earlier.")
        type_text("The person was wearing a hoodie, making identification impossible.")
        game_state.ml_trust += 1
    
    # Confrontation with Jungkook
    type_text("\nJungkook pulls you aside after the incident.")
    type_text("JUNGKOOK: This is getting dangerous. I'm worried about Luna.")
    type_text("JUNGKOOK: And I'm worried about you too.")
    
    choice = make_choice("How do you respond to his concern?", [
        "I can handle myself. Focus on protecting Luna.",
        "I appreciate your concern. Let's work together.",
        "This is exactly why I'm here - to stop this before someone gets hurt."
    ])
    
    if choice == 1:
        type_text("JUNGKOOK: (impressed) You're brave. I like that.")
        game_state.ml_trust += 2
    elif choice == 2:
        type_text("JUNGKOOK: (smiling) Together then. I've got your back.")
        game_state.ml_trust += 4
    else:
        type_text("JUNGKOOK: (serious) Just promise me you'll be careful.")
        type_text("JUNGKOOK: I couldn't forgive myself if something happened to you.")
        game_state.ml_trust += 3
    
    # The mysterious note
    type_text("\nYou find a note in your locker: 'Stop investigating or you'll be next.'")
    type_text("BUNNY: Host! The threat has been directed at you now!")
    
    choice = make_choice("What do you do with the note?", [
        "Show it to Jungkook immediately",
        "Analyze it for clues first",
        "Keep it to yourself to avoid causing panic"
    ])
    
    if choice == 1:
        type_text("JUNGKOOK: (angry) They threatened you? That's it.")
        type_text("JUNGKOOK: I'm not letting you out of my sight until we find who's doing this.")
        game_state.ml_trust += 3
    elif choice == 2:
        type_text("You discover the paper is the same specialty stock used in the company's studio.")
        type_text("BUNNY: Only producers and senior staff have access to this paper!")
        game_state.bunny_affection += 2
        game_state.ml_trust += 2
    else:
        type_text("You keep the note secret but become more cautious.")
        type_text("BUNNY: Host, this is dangerous! We should tell someone!")
        game_state.bunny_affection -= 1
    
    # The performance night
    type_text("\nThe night of Luna's important performance arrives.")
    type_text("Tension is high as everyone prepares backstage.")
    type_text("JUNGKOOK: (whispering to you) Stay alert. If something's going to happen, it'll be tonight.")
    
    type_text("Just before Luna goes on stage, she receives another threat:")
    type_text("'Your final performance. The microphone is rigged.'")
    
    choice = make_choice("How do you respond to the threat?", [
        "Stop the performance immediately",
        "Quickly check the microphone for tampering",
        "Have Luna lip-sync while you investigate"
    ])
    
    if choice == 1:
        type_text("You alert security and stop the show.")
        type_text("The microphone is found to be rigged with an electrical charge.")
        type_text("LUNA: (shaken) You saved my life...")
        game_state.ml_trust += 3
        game_state.bunny_affection += 2
    elif choice == 2:
        type_text("You quickly examine the microphone and find the tampering.")
        type_text("You discreetly replace it with another microphone.")
        type_text("JUNGKOOK: (impressed) Quick thinking. The show can go on.")
        game_state.ml_trust += 4
        game_state.bunny_affection += 3
    else:
        type_text("You have Luna lip-sync while you investigate.")
        type_text("You find the tampered microphone and catch Jae trying to flee.")
        type_text("JAE: She was going to ruin my song with her mediocre voice!")
        game_state.ml_trust += 5
        game_state.bunny_affection += 4
    
    # Revealing the culprit
    type_text("\nWith the evidence gathered, you confront the culprit.")
    
    # Based on previous choices, the culprit could vary
    if "Jae" in game_state.idol_suspects:
        type_text("JAE: (confessing) She was going to ruin my masterpiece!")
        type_text("JAE: That song was too good for her mediocre talent!")
        type_text("JAE: I composed it for a real artist, not some manufactured idol!")
    elif "Manager Park" in game_state.idol_suspects:
        type_text("MANAGER PARK: (breaking down) I was trying to protect her!")
        type_text("MANAGER PARK: The pressure was too much! I wanted her to quit before she broke!")
    elif "Choi" in game_state.idol_suspects:
        type_text("CHOI: (angry) She doesn't deserve the spotlight!")
        type_text("CHOI: True artistry is being overlooked for commercial garbage!")
    else:
        type_text("MINA: (crying) I'm sorry! I just wanted her to understand the pressure!")
        type_text("MINA: I never meant to actually hurt her!")
    
    type_text("Security arrives and takes the culprit away.")
    type_text("LUNA: (tearful) Thank you. I don't know what would have happened...")
    
    # Resolution with Jungkook
    type_text("\nAfter the chaos settles, Jungkook finds you.")
    type_text("JUNGKOOK: You were amazing tonight.")
    type_text("JUNGKOOK: I've never seen anyone handle a situation like that.")
    
    choice = make_choice("How do you respond to Jungkook?", [
        "It was a team effort. We did it together.",
        "Just doing my job. I'm glad Luna is safe.",
        "I couldn't have done it without your support."
    ])
    
    if choice == 1:
        type_text("JUNGKOOK: (smiling) Modest too. You're full of surprises.")
        game_state.ml_trust += 3
    elif choice == 2:
        type_text("JUNGKOOK: (impressed) Professional to the end. I respect that.")
        game_state.ml_trust += 2
    else:
        type_text("JUNGKOOK: (softly) I'll always support you.")
        type_text("He reaches out and gently squeezes your hand.")
        game_state.ml_trust += 4
    
    type_text("JUNGKOOK: The company wants to offer you a permanent position.")
    type_text("JUNGKOOK: We could use someone with your skills around here.")
    
    choice = make_choice("How do you respond to the job offer?", [
        "Accept the offer and stay at StarLight Entertainment",
        "Politely decline, explaining you have other missions",
        "Suggest a consulting arrangement for future cases"
    ])
    
    if choice == 1:
        type_text("JUNGKOOK: (pleased) Great! I'll look forward to working with you.")
        game_state.ml_trust += 5
        game_state.mission_success = "Stayed at StarLight with Jungkook"
    elif choice == 2:
        type_text("JUNGKOOK: (disappointed) I understand. Duty calls.")
        type_text("JUNGKOOK: But if you ever change your mind, the offer stands.")
        game_state.ml_trust += 3
        game_state.mission_success = "Completed mission, moved on"
    else:
        type_text("JUNGKOOK: (nodding) A consultant. I like that.")
        type_text("JUNGKOOK: That means you'll have to come back from time to time.")
        game_state.ml_trust += 4
        game_state.mission_success = "Consulting arrangement with Jungkook"
    
    # Final scene
    type_text("\nAs you prepare to leave, Jungkook stops you one last time.")
    type_text("JUNGKOOK: Before you go... there's something I want to say.")
    type_text("JUNGKOOK: These past weeks, working with you...")
    type_text("JUNGKOOK: It's been the most exciting time I've had in years.")
    
    choice = make_choice("How do you say goodbye?", [
        "Promise to keep in touch and visit often",
        "Share a passionate kiss before leaving",
        "Keep it professional with a handshake"
    ])
    
    if choice == 1:
        type_text("JUNGKOOK: (smiling) I'll hold you to that. Don't be a stranger.")
        game_state.ml_trust += 3
    elif choice == 2:
        type_text("The kiss is electric, filled with weeks of pent-up tension.")
        type_text("JUNGKOOK: (breathless) Wow. That was...")
        type_text("JUNGKOOK: Come back soon. Very soon.")
        game_state.ml_trust += 5
    else:
        type_text("You shake hands professionally.")
        type_text("JUNGKOOK: (slightly disappointed) Well, good luck with your next mission.")
        game_state.ml_trust += 1
    
    type_text("BUNNY: Host! Mission complete! Luna is safe and the culprit is caught!")
    
    game_state.ml_trust = min(game_state.ml_trust, 50)
    game_state.bunny_affection = min(game_state.bunny_affection, 20)
    
    return game_state

def mission_4_han_river_phantom(game_state):
    """Mission 4: Han River Phantom - Supernatural Mystery"""
    type_text("MISSION 4: HAN RIVER PHANTOM")
    type_text("Genre: Supernatural Mystery")
    type_text("Objective: Solve a series of disappearances linked to a ghost story")
    print_separator()
    
    type_text("BUNNY: Host! We've got a strange one this time!")
    time.sleep(1)
    type_text("BUNNY: People are disappearing along the Han River.")
    time.sleep(1)
    type_text("BUNNY: The cases don't follow logical patterns - it's like they vanish into thin air!")
    time.sleep(1)
    type_text("BUNNY: We're meeting with a paranormal investigator named Min Yoongi.")
    
    # Meeting Yoongi
    type_text("\nYou find Yoongi in his makeshift studio filled with recording equipment.")
    type_text("He's playing back audio recordings of strange whispers from the river.")
    type_text("YOONGI: (without looking up) You're the agent they sent?")
    type_text("YOONGI: Hope you're open-minded. This case doesn't play by the rules.")
    
    game_state.met_yoongi = True
    
    choice = make_choice("How do you approach Yoongi?", [
        "Introduce yourself formally as an investigator",
        "Show interest in his equipment and findings",
        "Express skepticism about the supernatural angle"
    ])
    
    if choice == 1:
        type_text("YOONGI: (snorts) Formal. Cute. You'll need more than paperwork for this case.")
        game_state.ml_trust += 1
    elif choice == 2:
        type_text("YOONGI: (surprised) You know your stuff. Maybe you'll be useful after all.")
        game_state.ml_trust += 3
    else:
        type_text("YOONGI: (smirking) A skeptic. I love proving skeptics wrong.")
        type_text("YOONGI: Stick around. This case will change your mind.")
        game_state.ml_trust += 2
    
    # The disappearances
    type_text("\nYOONGI: Seven people vanished in the past month.")
    type_text("YOONGI: No bodies, no evidence, no logical explanation.")
    type_text("YOONGI: But they all have one thing in common...")
    type_text("YOONGI: They were all near the Han River at night before full moons.")
    
    type_text("BUNNY: Host! The next full moon is in three days!")
    
    # First investigation
    type_text("\nYoongi takes you to the river where the last disappearance occurred.")
    type_text("The area feels strangely cold despite the warm weather.")
    type_text("YOONGI: Feel that? The temperature drop? That's not natural.")
    
    choice = make_choice("How do you investigate the area?", [
        "Use scientific equipment to measure environmental changes",
        "Try to sense supernatural energy or presence",
        "Look for physical evidence despite Yoongi's claims"
    ])
    
    if choice == 1:
        type_text("Your equipment shows sudden temperature drops and electromagnetic spikes.")
        type_text("YOONGI: See? Science confirms what I've been saying.")
        game_state.ml_trust += 2
        game_state.bunny_affection += 1
    elif choice == 2:
        type_text("You feel a strange pulling sensation near the water.")
        type_text("BUNNY: Host! I'm detecting anomalous energy readings!")
        game_state.ml_trust += 3
        game_state.bunny_affection += 2
        game_state.supernatural_events += 1
    else:
        type_text("You find a strange shimmering residue on a nearby bench.")
        type_text("YOONGI: (excited) Now that's interesting. Let's get it analyzed.")
        game_state.ml_trust += 2
    
    # Researching the legend
    type_text("\nYoongi takes you to his archive of local legends.")
    type_text("YOONGI: Every supernatural case has a story behind it.")
    type_text("YOONGI: For the Han River, it's the tale of a grieving bride.")
    type_text("YOONGI: She lost her lover to the river and waits for him, taking others who remind her of him.")
    
    choice = make_choice("How do you approach the legend?", [
        "Dismiss it as folklore unrelated to the case",
        "Look for historical records that might confirm the story",
        "Consider it metaphorical for understanding the pattern"
    ])
    
    if choice == 1:
        type_text("YOONGI: (disappointed) Still clinging to your rational world, I see.")
        type_text("YOONGI: You'll learn. This case will teach you.")
        game_state.ml_trust += 1
    elif choice == 2:
        type_text("You find historical records of a woman who died grieving her river-lost love.")
        type_text("YOONGI: Impressive research skills. The dates match the legend.")
        game_state.ml_trust += 3
        game_state.bunny_affection += 2
    else:
        type_text("You analyze the pattern: always near water, always at night, always around full moons.")
        type_text("YOONGI: You're thinking like a paranormal investigator. Good.")
        game_state.ml_trust += 4
    
    # The first supernatural event
    type_text("\nAs night falls, strange things begin to happen.")
    type_text("A mist rises from the river despite the clear weather.")
    type_text("Whispers seem to come from the water itself.")
    
    type_text("YOONGI: (excited) Here we go. She's active tonight.")
    type_text("YOONGI: Get your recorder ready. This is what we came for.")
    
    choice = make_choice("How do you respond to the supernatural phenomena?", [
        "Record everything with scientific precision",
        "Try to communicate with whatever is causing this",
        "Retreat to a safer distance to observe"
    ])
    
    if choice == 1:
        type_text("You capture clear evidence of paranormal activity on multiple devices.")
        type_text("YOONGI: Excellent data! This will make a great podcast episode.")
        game_state.ml_trust += 2
        game_state.bunny_affection += 1
    elif choice == 2:
        type_text("You call out to the presence, asking what it wants.")
        type_text("The mist forms into a faint female shape before dissolving.")
        type_text("YOONGI: (astonished) I've never seen a manifestation that clear!")
        game_state.ml_trust += 4
        game_state.supernatural_events += 1
    else:
        type_text("You move back to observe from a safer position.")
        type_text("YOONGI: Smart. Never know when these things might turn dangerous.")
        game_state.ml_trust += 3
    
    # Analyzing the evidence
    type_text("\nBack at Yoongi's studio, you analyze the collected evidence.")
    type_text("The recordings contain clear whispers: 'Find him... bring him back...'")
    type_text("The residue from the bench tests as unknown organic material.")
    
    type_text("YOONGI: This is bigger than I thought. She's not just taking people.")
    type_text("YOONGI: She's trying to replace her lost love with similar-looking victims.")
    
    choice = make_choice("How do you proceed with this information?", [
        "Set up a trap using yourself as bait",
        "Research ways to put restless spirits to peace",
        "Try to find the historical identity of the lost lover"
    ])
    
    if choice == 1:
        type_text("YOONGI: (concerned) Dangerous, but it might work.")
        type_text("YOONGI: I'll be watching your back. Don't worry.")
        game_state.ml_trust += 3
    elif choice == 2:
        type_text("You research traditional methods for helping lost spirits move on.")
        type_text("YOONGI: Compassionate approach. I like it.")
        game_state.ml_trust += 4
        game_state.bunny_affection += 2
    else:
        type_text("You dig through historical records to identify the lost lover.")
        type_text("After hours of research, you find a match: a sailor named Kim Min-jun.")
        type_text("YOONGI: This could be the key! His name might help her move on.")
        game_state.ml_trust += 5
        game_state.bunny_affection += 3
    
    # The full moon night
    type_text("\nThe night of the full moon arrives - the likely time for the next disappearance.")
    type_text("Yoongi sets up equipment all along the riverbank.")
    type_text("YOONGI: Tonight we end this. One way or another.")
    
    type_text("As midnight approaches, the temperature drops suddenly.")
    type_text("The mist rises again, thicker than before.")
    type_text("A figure appears in the mist - a woman in traditional wedding attire.")
    
    choice = make_choice("How do you approach the spirit?", [
        "Call out the name you found in historical records",
        "Present offerings traditional for restless spirits",
        "Attempt to capture the phenomenon with specialized equipment"
    ])
    
    if choice == 1:
        type_text("You call out: 'Kim Min-jun sends his love! He waits for you in peace!'")
        type_text("The spirit freezes, then begins to weep. The mist glows softly.")
        type_text("YOONGI: (whispering) It's working! She's responding!")
        game_state.ml_trust += 5
        game_state.supernatural_events += 1
    elif choice == 2:
        type_text("You lay out traditional offerings: rice, wine, and handwritten prayers.")
        type_text("The spirit approaches, examining the offerings with curiosity.")
        type_text("Her aggressive posture softens as she recognizes the gestures of respect.")
        game_state.ml_trust += 4
        game_state.supernatural_events += 1
    else:
        type_text("You activate the ghost-capturing equipment Yoongi designed.")
        type_text("The spirit shrieks in anger as the energy fields contain her.")
        type_text("YOONGI: Careful! She's fighting back!")
        game_state.ml_trust += 3
    
    # The resolution
    type_text("\nThe spirit either finds peace or is contained based on your approach.")
    type_text("Either way, the oppressive feeling lifts from the riverbank.")
    type_text("The temperature returns to normal, and the mist dissolves.")
    
    type_text("YOONGI: It's over. She's gone. The disappearances should stop now.")
    
    # Checking on the victims
    type_text("\nOver the next few days, the missing people are found.")
    type_text("They have no memory of where they were, only confused dreams.")
    type_text("All are physically unharmed, though psychologically shaken.")
    
    type_text("BUNNY: Host! All missing persons have been accounted for!")
    type_text("BUNNY: The Han River Phantom case is resolved!")
    
    # Debriefing with Yoongi
    type_text("\nYoongi invites you to his studio one last time.")
    type_text("YOONGI: You handled yourself well out there.")
    type_text("YOONGI: Most people would have run screaming.")
    
    choice = make_choice("How do you reflect on the case?", [
        "Admit the experience changed your view of the supernatural",
        "Maintain a skeptical but open-minded perspective",
        "Focus on the practical results rather than the explanations"
    ])
    
    if choice == 1:
        type_text("YOONGI: (smiling) Welcome to the world beyond what science can explain.")
        type_text("YOONGI: It's bigger and stranger than most people ever know.")
        game_state.ml_trust += 4
    elif choice == 2:
        type_text("YOONGI: A healthy balance. I can respect that.")
        type_text("YOONGI: The truth is usually somewhere in the middle anyway.")
        game_state.ml_trust += 3
    else:
        type_text("YOONGI: Practical. I like that. Results matter most.")
        game_state.ml_trust += 2
    
    type_text("YOONGI: I could use a partner with your skills.")
    type_text("YOONGI: This podcast isn't going to make itself.")
    
    choice = make_choice("How do you respond to Yoongi's offer?", [
        "Accept and join him as a paranormal investigator",
        "Decline but offer to consult on future cases",
        "Politely refuse, preferring more conventional work"
    ])
    
    if choice == 1:
        type_text("YOONGI: (pleased) Great! Our first episode will be about this case.")
        type_text("YOONGI: 'The Han River Phantom: Solved.' Has a nice ring to it.")
        game_state.ml_trust += 5
        game_state.mission_success = "Joined Yoongi's paranormal team"
    elif choice == 2:
        type_text("YOONGI: (nodding) Consulting works. I'll call when things get weird.")
        type_text("YOONGI: And things always get weird in this line of work.")
        game_state.ml_trust += 4
        game_state.mission_success = "Consulting arrangement with Yoongi"
    else:
        type_text("YOONGI: (shrugging) Your loss. It's never boring in my world.")
        type_text("YOONGI: But if you change your mind, you know where to find me.")
        game_state.ml_trust += 3
        game_state.mission_success = "Completed mission, returned to常规 (routine) work"
    
    # Final scene
    type_text("\nAs you prepare to leave, Yoongi hands you a small device.")
    type_text("YOONGI: A little something I cooked up. Detects supernatural energy.")
    type_text("YOONGI: Might come in handy, even in your 'normal' cases.")
    
    type_text("BUNNY: Host! This technology is incredibly advanced!")
    type_text("BUNNY: Yoongi-ssi is even more brilliant than his file indicated!")
    
    choice = make_choice("How do you say goodbye to Yoongi?", [
        "Thank him warmly and promise to stay in touch",
        "Share a moment of mutual respect and understanding",
        "Keep it professional with a formal farewell"
    ])
    
    if choice == 1:
        type_text("YOONGI: (unexpectedly soft) Take care of yourself out there.")
        type_text("YOONGI: The world needs more people who can handle the truth.")
        game_state.ml_trust += 3
    elif choice == 2:
        type_text("You share a look that communicates more than words could.")
        type_text("YOONGI: (nodding) Yeah. I get it. Until next time.")
        game_state.ml_trust += 4
    else:
        type_text("You thank him formally for his collaboration.")
        type_text("YOONGI: (smirking) Always the professional. Fine, have it your way.")
        game_state.ml_trust += 2
    
    type_text("BUNNY: Host! Mission complete! The disappearances have stopped!")
    
    game_state.ml_trust = min(game_state.ml_trust, 50)
    game_state.bunny_affection = min(game_state.bunny_affection, 20)
    
    return game_state

def show_mission_results(game_state, mission_number):
    """Display the results of the mission"""
    print_separator()
    
    if mission_number == 3:
        type_text("MISSION COMPLETE: THE IDOL'S SHADOW")
    else:
        type_text("MISSION COMPLETE: HAN RIVER PHANTOM")
    
    print_separator()
    
    type_text(f"Mission Status: {game_state.mission_success}")
    
    if mission_number == 3:
        type_text(f"Jungkook Trust Level: {game_state.ml_trust}/50")
    else:
        type_text(f"Yoongi Trust Level: {game_state.ml_trust}/50")
        
    game_state.update_relationship()
    
    if mission_number == 3:
        type_text(f"Relationship with Jungkook: {game_state.relationship.name}")
    else:
        type_text(f"Relationship with Yoongi: {game_state.relationship.name}")
        
    type_text(f"Bunny Affection: {game_state.bunny_affection}/20")
    
    if mission_number == 3 and game_state.idol_suspects:
        type_text("Suspects Identified: " + ", ".join(game_state.idol_suspects))
    
    if mission_number == 4:
        type_text(f"Supernatural Events Witnessed: {game_state.supernatural_events}")
    
    print_separator()
    
    # Relationship assessment
    if game_state.relationship.value >= RelationshipLevel.SOMETHING_MORE.value:
        if mission_number == 3:
            type_text("BUNNY: Host! The romantic tension with Jungkook-ssi is electric!")
        else:
            type_text("BUNNY: Host! Yoongi-ssi seems to have developed real feelings for you!")
    elif game_state.relationship.value >= RelationshipLevel.CLOSE_FRIENDS.value:
        if mission_number == 3:
            type_text("BUNNY: Host! Jungkook-ssi definitely considers you a close friend!")
        else:
            type_text("BUNNY: Host! Yoongi-ssi has opened up to you more than most people!")
    else:
        if mission_number == 3:
            type_text("BUNNY: Host, Jungkook-ssi seems to respect your professional skills.")
        else:
            type_text("BUNNY: Host, Yoongi-ssi appears to value your investigative abilities.")
    
    if mission_number == 3:
        type_text("BUNNY: The K-pop world was more dangerous than expected!")
    else:
        type_text("BUNNY: The supernatural is real! This changes everything!")
    
    time.sleep(1.5)
    type_text("BUNNY: Returning to the System Hub for debriefing.")

def main():
    """Main game function"""
    # Get player customization
    player_name, mission_choice = get_player_info()
    
    print_separator()
    type_text("CREATURES WORLD: SEASON 2")
    type_text("K-Pop Mystery & Supernatural Adventures")
    print_separator()
    type_text("Initializing system...")
    time.sleep(1)
    type_text("Connecting to Multiverse Network...")
    time.sleep(1.5)
    type_text(f"Loading host profile: {player_name.upper()}")
    time.sleep(1)
    type_text("System Guard: BUNNY activated")
    time.sleep(1)
    
    type_text("BUNNY: Welcome back, Host!")
    time.sleep(1)
    type_text("BUNNY: I've selected two exciting new missions for us!")
    time.sleep(1)
    type_text("BUNNY: Let's begin our adventure!")
    
    game_state = GameState(player_name, "Jungkook" if mission_choice == 1 else "Yoongi")
    
    # Play the selected mission
    if mission_choice == 1:
        game_state = mission_3_idols_shadow(game_state)
        show_mission_results(game_state, 3)
        
        # Ask if player wants to play the other mission
        choice = make_choice("Would you like to play the other mission too?", [
            "Yes, let's investigate the Han River Phantom!",
            "No, exit the game for now"
        ])
        
        if choice == 1:
            type_text("BUNNY: Excellent! Preparing supernatural investigation parameters...")
            game_state2 = GameState(player_name, "Yoongi")
            game_state2 = mission_4_han_river_phantom(game_state2)
            show_mission_results(game_state2, 4)
        else:
            type_text("BUNNY: Understood! We'll save that mission for another time.")
            
    else:
        game_state = mission_4_han_river_phantom(game_state)
        show_mission_results(game_state, 4)
        
        # Ask if player wants to play the other mission
        choice = make_choice("Would you like to play the other mission too?", [
            "Yes, let's investigate the K-pop mystery!",
            "No, exit the game for now"
        ])
        
        if choice == 1:
            type_text("BUNNY: Great! Preparing undercover operation parameters...")
            game_state2 = GameState(player_name, "Jungkook")
            game_state2 = mission_3_idols_shadow(game_state2)
            show_mission_results(game_state2, 3)
        else:
            type_text("BUNNY: Understood! We'll save that mission for another time.")
    
    type_text("Thank you for playing Creatures World: Season 2!")
    type_text("Game Over")

if __name__ == "__main__":
    main()