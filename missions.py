"""
missions.py - Enhanced missions with Bunny upgrades and intimate scenes
"""

import time
import random
from common import type_text, make_choice, print_separator
from game_engine import intimate_scene

def mission_1_spider_venom(game_state):
    """The first mission: Spider Venom"""
    type_text("MISSION 1: SPIDER VENOM")
    type_text("Location: Moving van near European border")
    type_text("Objective: Escape captivity before being sold")
    print_separator()
    
    # Opening scene
    type_text("(The scene begins with a white, endless space.)")
    type_text("ANYA: (Muttering to herself) Did I get any troubles?... No, it's finished. I know I would.")
    type_text("SYSTEM VOICE: Great, Anya. You are chosen. Thanks for your hard work. Your score is the top.")
    type_text("SYSTEM VOICE: You will soon meet your system guard.")
    type_text("ANYA: (Looking around) Why can't I find it? Huh!?")
    type_text("(A small portal opens and a fluffy white bunny tumbles out)")
    type_text("BUNNY: Oh my! I am late! Sorry, wait!")
    type_text("BUNNY: Sorry for that. So, Host, congratulations! You are here and I am your system guard.")
    type_text("BUNNY: I will guide you everywhere. Ahem... I am a strong-muscled, handsome bunny.")
    type_text("BUNNY: You can call me Bunny.")
    type_text("ANYA: Handsome? You are looking more than cute.")
    type_text("BUNNY: No way! I just bought this outfit to be handsome!")
    type_text("BUNNY: Anyway... do you want to start your 1st mission?")
    type_text("ANYA: Umm... no problems. Ok.")
    type_text("BUNNY: Ok! Let's start! Let me find one!")
    type_text("(Bunny's eyes glow blue as data streams flicker)")
    type_text("BUNNY: Host! I got it. Story Name: Spider Venom.")
    type_text("ANYA: Interesting.")
    type_text("BUNNY: And the Main Characters... oh? Why so many blocks?")
    type_text("(A holographic display shows blocked profiles of KAELEN and ANYA)")
    type_text("BUNNY: You have to unblock them. Maybe the blocked information is the answer.")
    type_text("ANYA: I know a little one. Ok. Host Transfer!")
    type_text("(The white space dissolves into blinding light)")
    
    type_text("You wake up in pitch darkness, tied up in the back of a moving van.")
    type_text("BUNNY: (Telepathically) Host! You are kidnapped!")
    type_text("ANYA: (Internally) Oh, what!? My start is from kidnapping!?")
    type_text("BUNNY: Oh wait. I forgot! Feeling bad for him... it's you.")
    type_text("BUNNY: Now what? You have to get out of here.")
    type_text("BUNNY: After 15 minutes, some people will come and sell you.")
    type_text("BUNNY: You are at the border of Europe.")
    type_text("BUNNY: No phone, Host. Just your wits, my guidance, and detective skills.")
    type_text("BUNNY: The clock is ticking. Mission Start.")
    
    # Initial choices
    choice = make_choice("What do you do?", [
        "Try to loosen your bonds",
        "Look for something to use as a tool",
        "Stay still and assess your surroundings"
    ])
    game_state.choices_made.append(choice)
    
    if choice == 1:
        type_text("You struggle against your ropes, managing to create some slack.")
        type_text("BUNNY: Good! Keep working at it. I'll try to scan the area.")
        game_state.bunny_affection += 2
    elif choice == 2:
        type_text("You feel around in the dark and find a piece of metal.")
        type_text("It's sharp enough to possibly cut through your bonds.")
        game_state.inventory.append("sharp metal piece")
        game_state.bunny_affection += 3
    else:
        type_text("You stay still, listening to your surroundings.")
        type_text("You can hear two voices in the front of the van discussing the 'shipment'.")
        type_text("BUNNY: I'm picking up their conversation. They work for someone called 'The Spider'.")
        game_state.bunny_affection += 2
    
    # Unlock opportunity
    type_text("BUNNY: Host! I'm detecting a cargo manifest nearby. It might have valuable information.")
    
    choice = make_choice("How do you reach the manifest?", [
        "Try to scoot toward where Bunny indicates",
        "Create a distraction to see if the drivers check on you",
        "Ask Bunny to try to access it remotely"
    ])
    
    if choice == 3 and game_state.has_upgrade("HACKING"):
        type_text("BUNNY: Using my hacking upgrade to access the digital manifest...")
        type_text("BUNNY: Got it! The manifest shows weapons shipment to Kaelen Global.")
        type_text("BUNNY: But there's a encrypted note about 'Kaelen' wanting the shipment diverted.")
        game_state.unlock_data("kaelen_profile")
        game_state.add_bunny_points(5)
    elif choice == 1:
        type_text("You manage to scoot to the front and find a paper manifest.")
        type_text("It shows the van is carrying illegal weapons destined for Kaelen Global.")
        type_text("But there's a handwritten note: 'Kaelen wants this one personally'.")
        game_state.unlock_data("kaelen_profile")
        game_state.add_bunny_points(3)
    else:
        type_text("You kick the wall of the van, creating a loud noise.")
        type_text("The driver shouts: 'Shut back there! We'll deal with you soon.'")
        type_text("No manifest found, but you learned they're nervous about something.")
        game_state.add_bunny_points(1)
    
    # Escape sequence
    type_text("BUNNY: Host! I'm detecting a sharp turn coming up. This might be our chance!")
    
    choice = make_choice("How do you use the upcoming turn?", [
        "Brace yourself and try to break the door open during the turn",
        "Use the momentum to reach a potential weak spot",
        "Prepare to attack when they check on you after the turn"
    ])
    
    if choice == 1:
        type_text("As the van takes the sharp turn, you throw yourself against the doors.")
        type_text("The latch gives way and you tumble out onto the road!")
        type_text("BUNNY: Excellent! Now hide quickly!")
        escaped = True
    elif choice == 2 and "sharp metal piece" in game_state.inventory:
        type_text("You use the momentum to reach a weak spot in the van's structure.")
        type_text("Using your metal piece, you pry open a small gap to escape.")
        type_text("BUNNY: Quick thinking! Now get to cover!")
        escaped = True
    else:
        type_text("The van stops after the turn, and a driver comes to check on you.")
        type_text("You pretend to be unconscious, then strike when he gets close.")
        type_text("After a brief struggle, you manage to escape.")
        escaped = True
    
    if escaped:
        type_text("You find yourself on a remote road near a forest.")
        type_text("BUNNY: Good job, Host! But we're not safe yet.")
        type_text("BUNNY: I'm detecting a secure facility about 2km east. Belongs to Kaelen Global.")
        
        choice = make_choice("What do you do?", [
            "Head toward the Kaelen facility",
            "Find a place to hide and observe",
            "Try to find transportation to get far away"
        ])
        
        if choice == 1:
            type_text("You make your way to the Kaelen facility, keeping to the trees.")
            type_text("As you approach, you see a tall figure directing security.")
            type_text("BUNNY: That's him! That's Kaelen!")
            game_state.ml_trust += 5
        elif choice == 2:
            type_text("You find a good hiding spot with a view of the road.")
            type_text("Soon, several black SUVs arrive at the Kaelen facility.")
            type_text("A man gets out - commanding presence, sharp suit.")
            type_text("BUNNY: That's Kaelen! He doesn't look happy about something.")
            game_state.ml_trust += 3
        else:
            type_text("You find an abandoned shed with an old motorcycle.")
            type_text("BUNNY: I can hotwire it if you want, but we might miss something important.")
            type_text("As you consider, you hear vehicles approaching the Kaelen facility.")
            type_text("You decide to stay and observe instead of fleeing.")
            game_state.ml_trust += 2
        
        # Kaelen encounter
        type_text("Kaelen seems to be investigating the same shipment you escaped from.")
        type_text("He's questioning the drivers who kidnapped you.")
        type_text("KAELEN: Where is she? I specifically said I wanted her brought to me directly.")
        
        choice = make_choice("How do you approach Kaelen?", [
            "Reveal yourself and ask what's going on",
            "Stay hidden and listen to the conversation",
            "Create a distraction to see how he reacts"
        ])
        
        if choice == 1:
            type_text("You step out of hiding with your hands up.")
            type_text("ANYA: I think I'm the 'her' you're looking for.")
            type_text("Kaelen's eyes widen in surprise, then narrow assessing you.")
            type_text("KAELEN: Anya. You're more resourceful than I expected.")
            game_state.ml_trust += 3
        elif choice == 2:
            type_text("You stay hidden, listening to the conversation.")
            type_text("KAELEN: My brother set this up, didn't he? Trying to frame me.")
            type_text("DRIVER: We don't know anything, sir! We were just paid to deliver her.")
            type_text("Kaelen sighs in frustration and orders his men to secure the area.")
            game_state.ml_trust += 2
        else:
            type_text("You throw a rock to create a distraction on the other side of the facility.")
            type_text("Kaelen immediately directs his security team to investigate.")
            type_text("But he stays put, his eyes scanning the trees where you're hiding.")
            type_text("KAELEN: I know you're there. Come out so we can talk.")
            game_state.ml_trust += 4
        
        # Resolution
        type_text("Kaelen approaches you, his expression unreadable.")
        type_text("KAELEN: It seems we're both targets of the same conspiracy.")
        type_text("KAELEN: My brother is trying to frame both of us - me for kidnapping, you for corporate espionage.")
        
        choice = make_choice("How do you respond?", [
            "I don't know if I can trust you",
            "What do you propose we do?",
            "Why should I believe you?"
        ])
        
        if choice == 1:
            type_text("KAELEN: Wise to be cautious. Let me prove it.")
            type_text("He shows you documents on his tablet - evidence of the setup.")
            type_text("His brother planted evidence in both your offices.")
            game_state.ml_trust += 2
        elif choice == 2:
            type_text("KAELEN: We work together to expose the real culprit.")
            type_text("KAELEN: I have resources, you have inside knowledge of your family's enterprises.")
            game_state.ml_trust += 4
        else:
            type_text("KAELEN: (Sighs) I suppose you have no reason to.")
            type_text("KAELEN: But check your right pocket. Your brother planted something there.")
            type_text("You find a microdrive planted in your pocket - containing Kaelen Global secrets.")
            type_text("BUNNY: He's telling the truth, Host! This was definitely planted.")
            game_state.ml_trust += 5
        
        type_text("KAELEN: Come with me. My secure facility is nearby.")
        type_text("KAELEN: We can figure this out together.")
        
        # Intimacy opportunity
        if game_state.ml_trust >= 15:
            type_text("As you walk with him, your hands brush accidentally.")
            type_text("There's a spark of electricity at the contact.")
            type_text("He looks at you, his expression softening for the first time.")
            
            intimate_scene(game_state, 1)
        
        game_state.mission_success = True
        game_state.add_bunny_points(10)
        
    return game_state

def mission_2_echo_of_ceo(game_state):
    """Mission 2: Echo of a CEO"""
    type_text("\n\nMISSION 2: ECHO OF A CEO")
    type_text("Location: Kaelen Global Headquarters")
    type_text("Objective: Plant a data-mining device in Kaelen's office")
    print_separator()
    
    type_text("BUNNY: Host! Our next mission requires you to go undercover.")
    type_text("BUNNY: You'll be posing as Kaelen's new executive secretary.")
    type_text("BUNNY: We need to plant this data-mining device in his office.")
    type_text("BUNNY: It will help us unblock his motivations and learn the truth.")
    
    type_text("\nYou arrive at Kaelen Global headquarters, dressed in professional attire.")
    type_text("The building is imposing, all glass and steel reaching toward the sky.")
    type_text("KAELEN: (Through your earpiece) Remember, you're Lee Minji, transferred from our Beijing office.")
    type_text("KAELEN: My assistant Riven will meet you at reception. Don't screw this up.")
    
    # Meeting Riven
    type_text("\nA man with sharp features and distinctive hair approaches you.")
    type_text("RIVEN: Lee Minji? I'm Riven, head of security.")
    type_text("RIVEN: I'll be showing you around and getting you set up.")
    type_text("His eyes are assessing, missing nothing.")
    
    choice = make_choice("How do you interact with Riven?", [
        "Be professional and efficient",
        "Be friendly and try to build rapport", 
        "Be slightly nervous, as befits a new transfer"
    ])
    
    if choice == 1:
        type_text("RIVEN: (Nods approvingly) Good. We value efficiency here.")
        game_state.met_riven = True
        riven_trust = 3
    elif choice == 2:
        type_text("RIVEN: (Raises an eyebrow) Let's focus on the job, shall we?")
        riven_trust = 1
    else:
        type_text("RIVEN: (Slightly softer) Don't worry, you'll get the hang of it.")
        game_state.met_riven = True
        riven_trust = 2
    
    # Office tour
    type_text("\nRiven shows you around the executive floor.")
    type_text("RIVEN: This is the main workspace. You'll be at that desk.")
    type_text("RIVEN: Mr. Kaelen's office is through those doors. No one enters without permission.")
    type_text("BUNNY: Host! That's our target. We need to get in there.")
    
    # Planning the approach
    type_text("\nThroughout the day, you observe Kaelen's routines and security patterns.")
    type_text("BUNNY: I'm analyzing the security system. There are several ways we could approach this.")
    
    options = ["Create a distraction during the lunch hour", "Try to hack the office security"]
    if game_state.has_upgrade("HACKING"):
        options.append("Use my hacking upgrade to bypass security")
    if riven_trust >= 3:
        options.append("Ask Riven for access pretending to need to deliver something")
    
    choice = make_choice("How do you plan to access the office?", options)
    
    success = False
    if choice == 1:
        type_text("You wait until lunch when most staff are away.")
        type_text("Creating a small commotion in the break room draws the remaining security's attention.")
        type_text("You slip into Kaelen's office unnoticed.")
        success = True
    elif choice == 2:
        if random.randint(1, 10) > 3:  # 70% success chance
            type_text("You attempt to hack the office security system.")
            type_text("After a few tense moments, the door clicks open.")
            success = True
        else:
            type_text("Your hacking attempt triggers a security alert!")
            type_text("You barely avoid detection and need to try another approach.")
            game_state.add_bunny_points(2)  # Learning experience
    elif choice == 3 and game_state.has_upgrade("HACKING"):
        type_text("BUNNY: Using my hacking upgrade to bypass security...")
        type_text("The system is sophisticated but no match for my capabilities!")
        type_text("The door slides open silently.")
        success = True
        game_state.add_bunny_points(5)
    else:
        type_text("You approach Riven with a file that 'needs Mr. Kaelen's immediate attention'.")
        if riven_trust >= 3:
            type_text("RIVEN: (Sighs) Fine, but be quick. And don't touch anything.")
            type_text("He grants you temporary access.")
            success = True
        else:
            type_text("RIVEN: I'll take that. Mr. Kaelen doesn't like anyone in his office.")
            type_text("He takes the file and dismisses you. You'll need another approach.")
    
    if success:
        type_text("You enter Kaelen's office - spacious, minimalist, with a stunning city view.")
        type_text("BUNNY: Quick, plant the device somewhere it won't be found.")
        
        choice = make_choice("Where do you plant the device?", [
            "Behind the large painting on the wall",
            "Inside the bookshelf among other electronics",
            "Under the desk where cables are clustered"
        ])
        
        if choice == 1:
            type_text("You carefully place the device behind the painting's frame.")
            type_text("It's virtually undetectable there. Good choice!")
            game_state.add_bunny_points(5)
        elif choice == 2:
            type_text("You hide the device among other electronics on the bookshelf.")
            type_text("It blends in perfectly. No one will notice it.")
            game_state.add_bunny_points(4)
        else:
            type_text("You attach the device under the desk among the cable clusters.")
            type_text("It's well hidden but could be found during cleaning.")
            game_state.add_bunny_points(3)
    
    type_text("BUNNY: Device planted! Now let's get out before anyone notices.")
    type_text("You exit the office just as Kaelen is returning from his meeting.")
    
    type_text("KAELEN: (Spotting you) Everything alright?")
    
    choice = make_choice("How do you respond?", [
        "Yes, sir. Just ensuring your office was prepared for your return",
        "Riven asked me to check something in your office",
        "Avoid the question by asking about his meeting"
    ])
    
    if choice == 1:
        type_text("KAELEN: (Nods) Efficient. I appreciate that.")
        game_state.ml_trust += 3
    elif choice == 2:
        type_text("KAELEN: (Frowning) Riven knows better than to send anyone in there.")
        type_text("He looks suspicious but doesn't press further.")
        game_state.ml_trust += 1
    else:
        type_text("You smoothly ask about his meeting, diverting his attention.")
        type_text("KAELEN: (Surprised) It was... productive. Thank you for asking.")
        game_state.ml_trust += 2
    
    # Data retrieval
    type_text("\nLater that day, the device begins transmitting data.")
    type_text("BUNNY: Host! We're getting valuable information!")
    type_text("BUNNY: Kaelen's been investigating his brother's activities for months.")
    type_text("BUNNY: He believes his brother is working with someone in your family.")
    type_text("BUNNY: There's also... personal files about you.")
    
    choice = make_choice("Do you look at the personal files?", [
        "Yes, I need to know what he knows about me",
        "No, that feels like an invasion of privacy",
        "Ask Bunny to summarize without details"
    ])
    
    if choice == 1:
        type_text("You discover Kaelen has been following your career for years.")
        type_text("There are notes about your integrity, your detective work, even your personal interests.")
        type_text("BUNNY: Host, it seems he's been... admiring you from afar.")
        game_state.ml_trust += 5
        game_state.unlock_data("kaelen_motivations")
    elif choice == 2:
        type_text("You respect his privacy and focus only on the mission-related data.")
        type_text("BUNNY: Understood. The relevant data shows he's on our side.")
        game_state.ml_trust += 3
    else:
        type_text("BUNNY: The files suggest genuine concern for your safety, not surveillance.")
        type_text("BUNNY: He seems to want to protect you from whatever's coming.")
        game_state.ml_trust += 4
        game_state.unlock_data("kaelen_motivations")
    
    game_state.mission_success = True
    game_state.add_bunny_points(15)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 25:
        type_text("\nAt the end of the day, Kaelen stops by your desk.")
        type_text("KAELEN: You did well today. Better than I expected.")
        type_text("There's a warmth in his eyes you haven't seen before.")
        
        intimate_scene(game_state, 2)

    return game_state

def mission_3_gala_of_lies(game_state):
    """Mission 3: Gala of Lies"""
    type_text("\n\nMISSION 3: GALA OF LIES")
    type_text("Location: High-society charity event")
    type_text("Objective: Steal an encrypted ledger while avoiding Kaelen's suspicion")
    print_separator()
    
    type_text("BUNNY: Host! We're attending a high-society gala hosted by the Kaelens.")
    type_text("BUNNY: Our target is an encrypted ledger containing evidence against the Spider Venom ring.")
    type_text("BUNNY: But be careful - Kaelen will be there and he's already suspicious.")
    
    # Gala introduction
    type_text("\nYou arrive at the luxurious venue in your finest attire.")
    type_text("The room is filled with Seoul's elite, sparkling with jewels and champagne.")
    type_text("Across the room, you spot Kaelen holding court with business associates.")
    type_text("His eyes meet yours for a moment, and you see a flicker of recognition.")
    
    # Mission choices
    choice = make_choice("How do you approach the mission?", [
        "Blend in with the crowd and locate the ledger",
        "Create a distraction to access the secure area",
        "Use your connection with Kaelen to get closer"
    ])
    
    if choice == 1:
        type_text("You mingle gracefully, gathering information about the ledger's location.")
        type_text("Through careful conversation, you learn it's in the host's private study.")
        game_state.add_bunny_points(3)
    elif choice == 2:
        type_text("You create a diversion by 'accidentally' spilling champagne on a server.")
        type_text("In the confusion, you slip away toward the restricted areas.")
        game_state.add_bunny_points(2)
    else:
        type_text("You approach Kaelen, using your established connection.")
        type_text("KAELEN: (Surprised) I didn't expect to see you here.")
        type_text("You engage him in conversation while scanning for opportunities.")
        game_state.ml_trust += 3
        game_state.add_bunny_points(4)
    
    # Ledger retrieval
    type_text("\nYou find the study and locate the encrypted ledger.")
    type_text("BUNNY: This is it! But it's protected by a biometric scanner.")
    
    if game_state.has_upgrade("HACKING"):
        type_text("BUNNY: Using my hacking upgrade to bypass the security...")
        type_text("The system is complex but I can handle it!")
        type_text("The scanner deactivates and you retrieve the ledger.")
        game_state.add_bunny_points(5)
    else:
        type_text("You'll need to find another way to access the ledger.")
        choice = make_choice("How do you proceed?", [
            "Try to find the owner's fingerprint on a glass",
            "Create a power outage to reset the system",
            "Wait for the owner to access it and sneak in"
        ])
        
        if choice == 1:
            type_text("You locate the owner's wine glass and extract a fingerprint.")
            type_text("The scanner accepts the print and opens.")
            game_state.add_bunny_points(3)
        elif choice == 2:
            type_text("You find the electrical panel and create a brief outage.")
            type_text("The system resets, allowing you to access the ledger.")
            game_state.add_bunny_points(2)
        else:
            type_text("You wait patiently until the owner accesses the study.")
            type_text("When he leaves briefly, you quickly grab the ledger.")
            game_state.add_bunny_points(4)
    
    # Kaelen confrontation
    type_text("\nAs you're leaving the study, Kaelen blocks your path.")
    type_text("KAELEN: I knew there was more to you than meets the eye.")
    type_text("KAELEN: What are you really doing here?")
    
    choice = make_choice("How do you respond?", [
        "Tell him the truth about your mission",
        "Create a cover story about being lost",
        "Try to distract him and escape"
    ])
    
    if choice == 1:
        type_text("You decide to trust him and explain about the Spider Venom ring.")
        type_text("KAELEN: (Surprised) You're investigating them too?")
        type_text("His expression softens as he realizes you're on the same side.")
        game_state.ml_trust += 8
        game_state.unlock_data("family_secrets")
    elif choice == 2:
        type_text("You claim you were looking for the restroom and got lost.")
        type_text("KAELEN: (Skeptical) You expect me to believe that?")
        type_text("He seems unconvinced but lets you pass.")
        game_state.ml_trust += 1
    else:
        type_text("You point behind him and say 'Look!' then dash away when he turns.")
        type_text("You escape but he's now definitely suspicious of you.")
        game_state.ml_trust -= 2
    
    type_text("BUNNY: Mission accomplished! We have the ledger.")
    game_state.mission_success = True
    game_state.add_bunny_points(10)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 30:
        type_text("\nLater that evening, Kaelen finds you on the balcony.")
        type_text("KAELEN: I need to know who you really are.")
        type_text("There's a intensity in his gaze that makes your heart race.")
        
        intimate_scene(game_state, 2)
    
    return game_state

def mission_4_amnesiac_heir(game_state):
    """Mission 4: The Amnesiac Heir"""
    type_text("\n\nMISSION 4: THE AMNESIAC HEIR")
    type_text("Location: Hospital and Kaelen's estate")
    type_text("Objective: Discover what really happened the night of your accident")
    print_separator()
    
    type_text("You wake up in a hospital bed, your memory hazy.")
    type_text("A nurse smiles at you: 'Welcome back, Ms. Anya. Your fiancé has been so worried.'")
    type_text("Before you can process this, Kaelen enters the room, his face filled with concern.")
    type_text("KAELEN: Anya! Thank goodness you're awake. Don't try to remember yet.")
    
    type_text("BUNNY: Host! System analysis shows we've been placed in an amnesia scenario.")
    type_text("BUNNY: According to records, you're believed to be Kaelen's fiancé after an accident.")
    type_text("BUNNY: We need to discover what really happened that night.")
    
    # Recovery period
    type_text("\nYou spend several days recovering at Kaelen's estate.")
    type_text("He's surprisingly attentive and protective, but something feels off.")
    
    choice = make_choice("How do you investigate your accident?", [
        "Play along with the amnesia while gathering clues",
        "Confront Kaelen directly about your doubts",
        "Sneak out to investigate the accident site"
    ])
    
    if choice == 1:
        type_text("You subtly ask questions about 'your' past and the accident.")
        type_text("Kaelen seems genuine but carefully controls what information he shares.")
        game_state.add_bunny_points(4)
    elif choice == 2:
        type_text("You express your doubts about the story you've been told.")
        type_text("KAELEN: (Hurt) You don't trust me? I'm only trying to protect you.")
        type_text("He becomes more guarded after this conversation.")
        game_state.ml_trust += 2
        game_state.add_bunny_points(2)
    else:
        type_text("You wait until night and sneak out to the accident site.")
        type_text("You find evidence that contradicts the official story.")
        game_state.add_bunny_points(6)
    
    # Memory fragments
    type_text("\nBUNNY: I'm detecting memory fragments in your neural patterns.")
    type_text("BUNNY: With your permission, I can try to reconstruct what happened.")
    
    if game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Using my database upgrade to access hospital records...")
        type_text("BUNNY: The official report doesn't match the medical evidence!")
        type_text("BUNNY: This was no accident - you were deliberately targeted.")
        game_state.add_bunny_points(7)
    else:
        type_text("You'll need to find physical evidence to piece together the truth.")
        choice = make_choice("Where do you search for evidence?", [
            "Kaelen's study when he's away",
            "The hospital records room",
            "The car that was involved in the accident"
        ])
        
        if choice == 1:
            type_text("You find encrypted files about the incident in Kaelen's study.")
            type_text("BUNNY: These suggest he knows more than he's telling you.")
            game_state.add_bunny_points(5)
        elif choice == 2:
            type_text("You access the hospital records and find discrepancies.")
            type_text("The injuries don't match a car accident scenario.")
            game_state.add_bunny_points(4)
        else:
            type_text("You examine the wrecked car and find evidence of tampering.")
            type_text("The brakes were deliberately cut - this was attempted murder.")
            game_state.add_bunny_points(6)
    
    # Truth revelation
    type_text("\nYou confront Kaelen with your findings.")
    type_text("KAELEN: (Sighing) I was hoping to protect you from this.")
    type_text("KAELEN: Your brother tried to have you killed. I intervened and brought you here.")
    type_text("KAELEN: The fiancé story was a cover to keep you safe while I investigate.")
    
    choice = make_choice("How do you react to this revelation?", [
        "Thank him for protecting you",
        "Express anger at being deceived",
        "Question why he didn't tell you sooner"
    ])
    
    if choice == 1:
        type_text("KAELEN: (Relieved) I'm just glad you're safe.")
        type_text("He pulls you into a protective embrace.")
        game_state.ml_trust += 10
    elif choice == 2:
        type_text("KAELEN: I'm sorry for the deception, but it was necessary.")
        type_text("He respects your anger but stands by his decision.")
        game_state.ml_trust += 3
    else:
        type_text("KAELEN: I needed to be sure I could trust you.")
        type_text("KAELEN: And I needed time to gather evidence against your brother.")
        game_state.ml_trust += 5
    
    type_text("BUNNY: Mission accomplished! We've uncovered the truth.")
    game_state.mission_success = True
    game_state.add_bunny_points(15)
    game_state.unlock_data("family_secrets")
    
    # Intimacy opportunity
    if game_state.ml_trust >= 40:
        type_text("\nThat night, Kaelen comes to check on you.")
        type_text("KAELEN: I know I should keep my distance, but I can't seem to stay away.")
        type_text("The vulnerability in his eyes breaks down your remaining barriers.")
        
        intimate_scene(game_state, 3)
    
    return game_state

def mission_5_rival_companies(game_state):
    """Mission 5: Rival Companies"""
    type_text("\n\nMISSION 5: RIVAL COMPANIES")
    type_text("Location: Your family's company headquarters")
    type_text("Objective: Sabotage Kaelen Global's product launch but discover it's dangerously flawed")
    print_separator()
    
    type_text("BUNNY: Host! We're back at your family's company.")
    type_text("BUNNY: Your mission is to sabotage Kaelen's product launch.")
    type_text("BUNNY: But my sensors are detecting anomalous readings about their new product.")
    
    type_text("\nYou're at your office, reviewing the plans for sabotage.")
    type_text("Your brother Nyx enters, his expression unreadable.")
    type_text("NYX: I trust you have everything under control for the Kaelen situation.")
    type_text("There's an edge to his voice that makes you uneasy.")
    
    choice = make_choice("How do you approach the sabotage mission?", [
        "Follow orders and proceed with the sabotage",
        "Investigate the anomalous readings first",
        "Contact Kaelen warning him about the planned sabotage"
    ])
    
    if choice == 1:
        type_text("You begin implementing the sabotage plan as instructed.")
        type_text("But as you work, you discover concerning flaws in Kaelen Global's product.")
        game_state.add_bunny_points(3)
    elif choice == 2:
        type_text("You delay the sabotage to investigate the anomalous readings.")
        type_text("Your investigation reveals dangerous safety issues with the product.")
        game_state.add_bunny_points(5)
    else:
        type_text("You risk contacting Kaelen to warn him about the sabotage.")
        type_text("KAELEN: (Surprised) Why are you telling me this?")
        type_text("You explain your concerns about the product's safety.")
        game_state.ml_trust += 8
        game_state.add_bunny_points(7)
    
    # Product flaw discovery
    type_text("\nYour investigation reveals critical flaws in Kaelen Global's product.")
    type_text("If launched, it could cause serious harm to consumers.")
    type_text("BUNNY: This isn't just corporate rivalry - this is dangerously negligent!")
    
    choice = make_choice("What do you do with this information?", [
        "Reveal the flaws to the public to protect consumers",
        "Confront Kaelen directly about the dangerous product",
        "Use the information as leverage against Kaelen Global"
    ])
    
    if choice == 1:
        type_text("You leak the information to the press, preventing the dangerous launch.")
        type_text("Kaelen is furious at first but eventually acknowledges you did the right thing.")
        game_state.ml_trust += 5
        game_state.add_bunny_points(8)
    elif choice == 2:
        type_text("You confront Kaelen with your findings.")
        type_text("KAELEN: (Shocked) This can't be right. I personally approved the safety tests.")
        type_text("He realizes there's been internal sabotage within his own company.")
        game_state.ml_trust += 10
        game_state.add_bunny_points(7)
    else:
        type_text("You use the information as leverage in the corporate rivalry.")
        type_text("But you have misgivings about endangering consumers for corporate gain.")
        game_state.ml_trust -= 3
        game_state.add_bunny_points(4)
    
    type_text("BUNNY: Mission parameters updated! Consumer protection is now the priority.")
    game_state.mission_success = True
    game_state.add_bunny_points(12)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 50:
        type_text("\nKaelen arrives at your office unexpectedly.")
        type_text("KAELEN: I know we're supposed to be rivals, but I can't stop thinking about you.")
        type_text("The corporate tensions melt away in the intensity of the moment.")
        
        intimate_scene(game_state, 3)
    
    return game_state

# Continue with missions 6-20 following the same pattern of name replacements
# I'll show mission 6 as an example, then you can continue the pattern

def mission_6_bodyguard(game_state):
    """Mission 6: The Bodyguard"""
    type_text("\n\nMISSION 6: THE BODYGUARD")
    type_text("Location: Kaelen Global Tower & Safe Houses")
    type_text("Objective: Protect Kaelen from assassination attempts while identifying the traitor")
    print_separator()
    
    type_text("BUNNY: Host! Kaelen has survived an assassination attempt!")
    type_text("BUNNY: His security team has been compromised. You've been assigned as his personal bodyguard.")
    type_text("BUNNY: We need to keep him safe while identifying the traitor in his inner circle.")
    
    type_text("\nYou're briefed by a stern-looking Riven in a secure situation room.")
    type_text("RIVEN: The attempt happened during his morning commute. Professional job.")
    type_text("RIVEN: Someone inside provided his schedule and route. Until we find them, you're his shadow.")
    
    # Initial protection setup
    type_text("\nYou meet Kaelen in his penthouse office. He looks irritated, not scared.")
    type_text("KAELEN: I don't need a babysitter. I need to find who did this.")
    type_text("His eyes scan you critically, assessing your capabilities.")
    
    choice = make_choice("How do you establish your protection protocol?", [
        "Implement strict security measures immediately",
        "Work with him to create a plan he'll accept",
        "Prove your worth by demonstrating your skills"
    ])
    
    if choice == 1:
        type_text("You outline strict security protocols. Kaelen reluctantly agrees but seems resistant.")
        game_state.ml_trust += 2
    elif choice == 2:
        type_text("You collaborate with him on security measures. He appreciates being included.")
        game_state.ml_trust += 5
    else:
        if game_state.has_upgrade("TELEPATHY"):
            type_text("BUNNY: Using telepathy to anticipate his concerns...")
            type_text("You address his unspoken objections before he voices them.")
            type_text("KAELEN: (Impressed) You're more perceptive than I expected.")
            game_state.ml_trust += 7
            game_state.add_bunny_points(3)
        else:
            type_text("You demonstrate advanced combat techniques. He nods approvingly.")
            game_state.ml_trust += 4
    
    # Investigation phase
    type_text("\nBUNNY: I've identified four potential suspects in his inner circle:")
    type_text("BUNNY: His assistant Mina, security chief Kim, driver Park, and personal chef Lee.")
    
    investigation_options = ["Review security footage", "Interview each suspect", "Analyze communication records"]
    if game_state.has_upgrade("DATABASE"):
        investigation_options.append("Access their personnel files with database upgrade")
    if game_state.has_upgrade("EMOTION_SENSE"):
        investigation_options.append("Use emotion sense during interviews")
    
    choice = make_choice("How do you investigate the suspects?", investigation_options)
    
    if choice == 1:
        type_text("You spend hours reviewing footage and notice the driver making suspicious calls.")
        game_state.add_bunny_points(3)
    elif choice == 2:
        type_text("Through careful questioning, the assistant reveals nervousness about financial problems.")
        game_state.add_bunny_points(4)
    elif choice == 3:
        type_text("Communication analysis shows encrypted messages from the security chief's device.")
        game_state.add_bunny_points(5)
    elif choice == 4 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Accessing personnel database...")
        type_text("BUNNY: The chef has ties to a rival corporation through his brother!")
        game_state.add_bunny_points(8)
    elif choice == 5 and game_state.has_upgrade("EMOTION_SENSE"):
        type_text("BUNNY: Activating emotion sense...")
        type_text("During interviews, you detect intense fear from the driver when questioned.")
        game_state.add_bunny_points(7)
    
    # Assassination attempt
    type_text("\nDuring a public appearance, another attempt occurs.")
    type_text("Shots ring out from a nearby building as Kaelen addresses reporters.")
    
    protection_options = ["Shield Kaelen with your body", "Return fire toward the shooter", "Create a diversion"]
    if game_state.has_upgrade("TIME_DILATION"):
        protection_options.append("Activate time dilation to assess the situation")
    if game_state.has_upgrade("CLOAKING"):
        protection_options.append("Use cloaking to move Kaelen to safety unseen")
    
    choice = make_choice("How do you respond to the attack?", protection_options)
    
    if choice == 1:
        type_text("You throw yourself in front of Kaelen, taking a grazing shot to your arm.")
        type_text("KAELEN: (Concerned) You're hit!")
        game_state.ml_trust += 8
    elif choice == 2:
        type_text("You return precise fire, forcing the shooter to retreat.")
        type_text("KAELEN: (Impressed) Excellent marksmanship.")
        game_state.ml_trust += 6
    elif choice == 3:
        type_text("You create a diversion that allows security to extract Kaelen safely.")
        type_text("KAELEN: (Nodding) Quick thinking.")
        game_state.ml_trust += 5
    elif choice == 4 and game_state.has_upgrade("TIME_DILATION"):
        type_text("BUNNY: Activating time dilation...")
        type_text("Time slows as you identify the shooter's location and three possible escape routes.")
        type_text("You direct security to flank the shooter while moving Kaelen to safety.")
        game_state.ml_trust += 10
        game_state.add_bunny_points(5)
    elif choice == 5 and game_state.has_upgrade("CLOAKING"):
        type_text("BUNNY: Activating cloaking...")
        type_text("You and Kaelen become invisible, moving to safety while the shooter is confused.")
        type_text("KAELEN: (Amazed) How did you do that?")
        game_state.ml_trust += 9
        game_state.add_bunny_points(5)
    
    # Identifying the traitor
    type_text("\nEvidence points to the security chief as the traitor.")
    type_text("You confront him in the security control room.")
    
    if game_state.has_upgrade("TELEPATHY"):
        type_text("BUNNY: Using telepathy to read his surface thoughts...")
        type_text("BUNNY: He's planning to activate the building's lockdown protocol and escape during chaos.")
        game_state.add_bunny_points(5)
    
    choice = make_choice("How do you apprehend the traitor?", [
        "Confront him directly with evidence",
        "Set a trap to catch him in the act",
        "Work with Riven to coordinate his arrest"
    ])
    
    if choice == 1:
        type_text("You present the evidence. He tries to fight but is quickly subdued.")
        game_state.add_bunny_points(3)
    elif choice == 2:
        type_text("You catch him trying to sabotage the security systems and arrest him.")
        game_state.add_bunny_points(4)
    else:
        type_text("You and Riven coordinate a perfect takedown during his shift change.")
        game_state.met_riven = True
        game_state.add_bunny_points(5)
    
    # Resolution
    type_text("\nWith the traitor captured, Kaelen is safe.")
    type_text("KAELEN: I owe you my life. I misjudged you initially.")
    type_text("There's newfound respect and something warmer in his gaze.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(15)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 45:
        type_text("\nThat evening, Kaelen tends to your injury personally.")
        type_text("KAELEN: I'm not used to someone putting themselves in harm's way for me.")
        type_text("His touch is gentle as he cleans your wound, his eyes filled with emotion.")
        
        intimate_scene(game_state, 2)
    
    return game_state

def mission_7_double_agent(game_state):
    """Mission 7: The Double Agent"""
    type_text("\n\nMISSION 7: THE DOUBLE AGENT")
    type_text("Location: Spider Venom Syndicate Headquarters")
    type_text("Objective: Extract high-value target who is undercover Kaelen")
    print_separator()
    
    type_text("BUNNY: Host! Intelligence indicates Kaelen has gone undercover in the Spider Venom syndicate.")
    type_text("BUNNY: His cover is about to be blown. We need to extract him before they identify him.")
    type_text("BUNNY: You'll be embedded as a new recruit to get close to him.")
    
    type_text("\nYou're initiated into the Spider Venom syndicate with brutal efficiency.")
    type_text("The crime lord, known as The Widow, personally tests your loyalty.")
    type_text("WIDOW: Prove your worth, and you'll be rewarded. Betray us, and you'll suffer.")
    
    # Undercover operation
    type_text("\nYou spot Kaelen across the compound, playing his role perfectly.")
    type_text("He moves with the confidence of a seasoned criminal, his eyes cold and assessing.")
    type_text("You catch his gaze briefly, and there's the slightest flicker of recognition.")
    
    contact_options = ["Find an opportunity to speak privately", "Use syndicate communication channels", "Create a diversion to make contact"]
    if game_state.has_upgrade("TELEPATHY"):
        contact_options.append("Use telepathy to establish mental contact")
    
    choice = make_choice("How do you make contact with Kaelen?", contact_options)
    
    if choice == 1:
        type_text("You corner him in the equipment room and quickly establish your identity.")
        type_text("KAELEN: (Quietly) Took you long enough. My cover's deteriorating fast.")
        game_state.ml_trust += 3
    elif choice == 2:
        type_text("You use coded messages through the syndicate's communication system.")
        type_text("He responds with extraction coordinates for two nights from now.")
        game_state.ml_trust += 4
    elif choice == 3:
        type_text("You create a fight in the mess hall, using the chaos to exchange information.")
        type_text("KAELEN: (During the scuffle) Storage bay 4, midnight tomorrow.")
        game_state.ml_trust += 5
    elif choice == 4 and game_state.has_upgrade("TELEPATHY"):
        type_text("BUNNY: Establishing telepathic link...")
        type_text("You project your identity and mission into his mind.")
        type_text("He startles slightly, then gives an almost imperceptible nod.")
        type_text("His mental voice responds: 'Knew they'd send someone good. Roof in one hour.'")
        game_state.ml_trust += 7
        game_state.add_bunny_points(5)
    
    # Extraction planning
    type_text("\nBUNNY: The extraction will be dangerous. The compound is heavily guarded.")
    type_text("BUNNY: We need to create a distraction and exit through the sewer tunnels.")
    
    planning_options = ["Sabotage the power grid", "Start a fire in the barracks", "Trigger the compound alarms"]
    if game_state.has_upgrade("HACKING"):
        planning_options.append("Use hacking upgrade to disable security systems")
    
    choice = make_choice("How do you create a distraction for extraction?", planning_options)
    
    if choice == 1:
        type_text("You sabotage the power grid, plunging the compound into darkness.")
        game_state.add_bunny_points(4)
    elif choice == 2:
        type_text("You start a controlled fire in the empty barracks, drawing guards away.")
        game_state.add_bunny_points(5)
    elif choice == 3:
        type_text("You trigger multiple false alarms across the compound, creating confusion.")
        game_state.add_bunny_points(3)
    elif choice == 4 and game_state.has_upgrade("HACKING"):
        type_text("BUNNY: Using hacking upgrade to disable security systems...")
        type_text("Cameras loop footage, doors unlock, and communications are jammed.")
        type_text("Perfect conditions for extraction!")
        game_state.add_bunny_points(8)
    
    # Extraction execution
    type_text("\nDuring the distraction, you and Kaelen make your way to the extraction point.")
    type_text("Suddenly, The Widow's voice echoes through the compound: 'Stop them! They're traitors!'")
    type_text("Guards converge on your position from all directions.")
    
    escape_options = ["Fight your way through", "Take an alternative route", "Split up and rendezvous later"]
    if game_state.has_upgrade("CLOAKING"):
        escape_options.append("Use cloaking to move undetected")
    if game_state.has_upgrade("TIME_DILATION"):
        escape_options.append("Use time dilation to enhance combat effectiveness")
    
    choice = make_choice("How do you escape the converging guards?", escape_options)
    
    if choice == 1:
        type_text("You and Kaelen fight back-to-back, a perfectly coordinated team.")
        type_text("KAELEN: (During combat) Not bad! Remind me to recruit you properly!")
        game_state.ml_trust += 6
    elif choice == 2:
        type_text("You take a dangerous but less guarded route through the maintenance tunnels.")
        type_text("KAELEN: Good thinking. They won't expect this.")
        game_state.ml_trust += 5
    elif choice == 3:
        type_text("You split up, meeting later at a predetermined location.")
        type_text("KAELEN: (At rendezvous) That was too close. Let's not do that again.")
        game_state.ml_trust += 4
    elif choice == 4 and game_state.has_upgrade("CLOAKING"):
        type_text("BUNNY: Activating cloaking...")
        type_text("You both become invisible, moving past confused guards.")
        type_text("KAELEN: (Whispering) How are you doing this? Amazing!")
        game_state.ml_trust += 8
        game_state.add_bunny_points(5)
    elif choice == 5 and game_state.has_upgrade("TIME_DILATION"):
        type_text("BUNNY: Activating time dilation...")
        type_text("Time slows as you effortlessly disable guards with precise strikes.")
        type_text("KAELEN: (Impressed) Your speed is incredible!")
        game_state.ml_trust += 7
        game_state.add_bunny_points(5)
    
    # Successful extraction
    type_text("\nYou reach the extraction point where a helicopter awaits.")
    type_text("As you lift off, The Widow appears, firing at the aircraft.")
    type_text("Kaelen takes a shot to the shoulder before the helicopter clears the compound.")
    
    type_text("Back at headquarters, medics tend to Kaelen's injury.")
    type_text("KAELEN: (Through gritted teeth) Worth it. We got the intelligence we needed.")
    type_text("He shares a look with you that speaks volumes about the trust built during the mission.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(20)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 55:
        type_text("\nLater, you check on Kaelen in the medical wing.")
        type_text("KAELEN: I've never had a partner I could trust like that in the field.")
        type_text("His hand finds yours, and for a moment, the professional barriers dissolve.")
        
        intimate_scene(game_state, 3)
    
    return game_state

def mission_8_auction(game_state):
    """Mission 8: The Auction"""
    type_text("\n\nMISSION 8: THE AUCTION")
    type_text("Location: Black Market Auction Venue")
    type_text("Objective: Win the auction for Kaelen family secrets without revealing your identity")
    print_separator()
    
    type_text("BUNNY: Host! A black market auction is selling confidential Kaelen family secrets.")
    type_text("BUNNY: Kaelen will also be there as a bidder. We need to acquire those documents.")
    type_text("BUNNY: You'll be posing as a wealthy collector with questionable tastes.")
    
    type_text("\nThe auction venue is opulent yet sinister, filled with masked figures.")
    type_text("You spot Kaelen across the room, impeccably dressed and playing his role perfectly.")
    type_text("He doesn't recognize you in your disguise and elaborate mask.")
    
    # Auction strategy
    type_text("\nBUNNY: The Kaelen documents are lot 17. We need a bidding strategy.")
    
    strategy_options = ["Bid aggressively from the start", "Wait until the final moments", "Use psychological tactics against other bidders"]
    if game_state.has_upgrade("EMOTION_SENSE"):
        strategy_options.append("Use emotion sense to read other bidders")
    if game_state.has_upgrade("TELEPATHY"):
        strategy_options.append("Use telepathy to influence the auctioneer")
    
    choice = make_choice("What's your bidding strategy?", strategy_options)
    
    if choice == 1:
        type_text("You bid aggressively, establishing yourself as a serious contender.")
        type_text("This drives the price up but intimidates some competitors.")
        game_state.add_bunny_points(3)
    elif choice == 2:
        type_text("You wait until the final moments, then enter with dramatic bids.")
        type_text("This surprises other bidders but risks losing the item.")
        game_state.add_bunny_points(4)
    elif choice == 3:
        type_text("You use psychological tactics, making uncertain bidders doubt themselves.")
        type_text("Kaelen watches you with interest, admiring your technique.")
        game_state.ml_trust += 3
        game_state.add_bunny_points(5)
    elif choice == 4 and game_state.has_upgrade("EMOTION_SENSE"):
        type_text("BUNNY: Activating emotion sense...")
        type_text("You detect when other bidders are reaching their limits.")
        type_text("This allows you to bid just enough to win without overpaying.")
        game_state.add_bunny_points(7)
    elif choice == 5 and game_state.has_upgrade("TELEPATHY"):
        type_text("BUNNY: Using telepathy on the auctioneer...")
        type_text("You subtly influence the pacing of the auction in your favor.")
        type_text("The auctioneer unconsciously gives you advantages in timing.")
        game_state.add_bunny_points(8)
    
    # Confrontation with Kaelen
    type_text("\nThe bidding comes down to you and Kaelen.")
    type_text("The price has escalated far beyond what either of you expected.")
    type_text("KAELEN: (To you, during a pause) Whatever you're being paid, I'll double it.")
    
    choice = make_choice("How do you respond to Kaelen's offer?", [
        "Ignore him and continue bidding",
        "Bluff that money is no object to you",
        "Hint that you have the same goal"
    ])
    
    if choice == 1:
        type_text("You ignore him completely, focusing on the auction.")
        type_text("He respects your professionalism but becomes more determined.")
        game_state.ml_trust += 2
    elif choice == 2:
        type_text("You bluff magnificently, convincing him you're a frivolous collector.")
        type_text("He underestimates you, giving you a slight advantage.")
        game_state.ml_trust += 3
    else:
        type_text("You hint subtly that you have the same goal of protecting the secrets.")
        type_text("He looks startled, then thoughtful, adjusting his strategy.")
        game_state.ml_trust += 6
    
    # Winning the auction
    type_text("\nThe bidding reaches its climax. The price is astronomical.")
    
    if game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Accessing financial databases...")
        type_text("BUNNY: I've identified weaknesses in the auction house's security.")
        type_text("BUNNY: We can potentially acquire the documents without paying the full amount.")
        game_state.add_bunny_points(5)
    
    final_options = ["Win at any cost", "Use a clever trick to secure the win", "Let Kaelen win and steal the documents later"]
    if game_state.has_upgrade("HACKING"):
        final_options.append("Hack the bidding system to declare you the winner")
    
    choice = make_choice("How do you secure the documents?", final_options)
    
    if choice == 1:
        type_text("You bid an outrageous sum that even Kaelen can't match.")
        type_text("You win the auction but drain your resources significantly.")
        game_state.add_bunny_points(5)
    elif choice == 2:
        type_text("You use a clever bidding trick that confuses the auctioneer.")
        type_text("You're declared the winner at a lower price than expected.")
        game_state.add_bunny_points(7)
    elif choice == 3:
        type_text("You let Kaelen win, then plan to intercept the documents during transfer.")
        type_text("This risks the documents but saves resources.")
        game_state.add_bunny_points(6)
    elif choice == 4 and game_state.has_upgrade("HACKING"):
        type_text("BUNNY: Hacking the bidding system...")
        type_text("The system glitches and declares you the winner at the last valid bid.")
        type_text("The auction house is confused but honors the result.")
        game_state.add_bunny_points(10)
    
    # Aftermath
    type_text("\nAs you collect your prize, Kaelen approaches you.")
    type_text("KAELEN: That was impressive. But know that I'll be watching you.")
    type_text("There's both threat and admiration in his voice.")
    
    if game_state.ml_trust >= 40:
        type_text("You remove your mask slightly, revealing your identity to him alone.")
        type_text("KAELEN: (Stunned) You? But why?")
        type_text("You explain your mission to protect his family's secrets.")
        type_text("KAELEN: (Shaking head with a smile) You never cease to amaze me.")
        game_state.ml_trust += 10
    else:
        type_text("You maintain your disguise, leaving him curious about your identity.")
        type_text("This creates tension but also professional respect.")
        game_state.ml_trust += 5
    
    game_state.mission_success = True
    game_state.add_bunny_points(15)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 65:
        type_text("\nLater, Kaelen tracks you to your safe house.")
        type_text("KAELEN: I had to know it was you. That bidding style was unmistakable.")
        type_text("He steps closer, his eyes reflecting the city lights behind him.")
        
        intimate_scene(game_state, 2)
    
    return game_state

def mission_9_hacktivist(game_state):
    """Mission 9: Hacktivist"""
    type_text("\n\nMISSION 9: HACKTIVIST")
    type_text("Location: Virtual Cyberspace")
    type_text("Objective: Breach Kaelen Global's final firewall and decide what data to release")
    print_separator()
    
    type_text("BUNNY: Host! We're shifting to digital mode.")
    type_text("BUNNY: You're a hacktivist trying to expose Kaelen Global's corruption.")
    type_text("BUNNY: Your obstacle: their head of cybersecurity, Kaelen himself.")
    type_text("BUNNY: We need to breach the final firewall and make an ethical choice about the data.")
    
    type_text("\nYou enter the virtual landscape of cyberspace, represented as a glowing city of data.")
    type_text("Firewalls appear as massive energy barriers, and security programs patrol as digital sentinels.")
    type_text("In the distance, you sense Kaelen's presence - a formidable digital entity guarding the core.")
    
    # Initial approach
    approach_options = ["Stealth approach through dark channels", "Aggressive frontal assault", "Social engineering tactic"]
    if game_state.has_upgrade("CLOAKING"):
        approach_options.append("Use digital cloaking to bypass initial defenses")
    if game_state.has_upgrade("HACKING"):
        approach_options.append("Use hacking upgrade to create backdoors")
    
    choice = make_choice("How do you approach the system?", approach_options)
    
    if choice == 1:
        type_text("You move through little-used data pathways, avoiding detection.")
        type_text("This is slow but keeps you hidden from Kaelen's notice.")
        game_state.add_bunny_points(4)
    elif choice == 2:
        type_text("You launch a direct assault on the outer defenses, drawing immediate attention.")
        type_text("KAELEN'S VOICE: (Through the system) Bold move. Let's see how long you last.")
        game_state.ml_trust += 3
        game_state.add_bunny_points(3)
    elif choice == 3:
        type_text("You use social engineering, creating fake credentials to bypass lower security.")
        type_text("This gets you deep into the system before triggering alerts.")
        game_state.add_bunny_points(5)
    elif choice == 4 and game_state.has_upgrade("CLOAKING"):
        type_text("BUNNY: Activating digital cloaking...")
        type_text("You become virtually invisible to security protocols.")
        type_text("You slip past layers of defense undetected.")
        game_state.add_bunny_points(7)
    elif choice == 5 and game_state.has_upgrade("HACKING"):
        type_text("BUNNY: Using hacking upgrade to create backdoors...")
        type_text("You plant access points throughout the system for easy navigation.")
        type_text("This will help if you need to retreat and re-enter.")
        game_state.add_bunny_points(8)
    
    # Encounter with Kaelen's digital avatar
    type_text("\nAs you reach the inner firewall, Kaelen's digital avatar appears.")
    type_text("He's represented as a sleek panther made of glowing code.")
    type_text("KAELEN: I've been expecting you. Your techniques are... impressive.")
    
    confrontation_options = ["Try to reason with him", "Engage in digital combat", "Attempt to bypass him"]
    if game_state.has_upgrade("TELEPATHY"):
        confrontation_options.append("Use telepathy to understand his motivations")
    
    choice = make_choice("How do you deal with Kaelen's avatar?", confrontation_options)
    
    if choice == 1:
        type_text("You try to reason with him about the company's corruption.")
        type_text("KAELEN: You think I don't know? I'm trying to fix it from within.")
        game_state.ml_trust += 7
    elif choice == 2:
        type_text("You engage in spectacular digital combat, firewalls reshaping around your conflict.")
        type_text("It's an elegant dance of attack and defense that leaves you both impressed.")
        game_state.ml_trust += 5
        game_state.add_bunny_points(5)
    elif choice == 3:
        type_text("You attempt to bypass him, creating multiple decoy attacks.")
        type_text("He neutralizes most but misses one pathway you slip through.")
        game_state.add_bunny_points(6)
    elif choice == 4 and game_state.has_upgrade("TELEPATHY"):
        type_text("BUNNY: Using telepathy to read his digital consciousness...")
        type_text("You sense his frustration with the corporation and his desire for ethical change.")
        type_text("This knowledge changes your approach completely.")
        game_state.ml_trust += 8
        game_state.add_bunny_points(7)
    
    # Final firewall
    type_text("\nYou reach the final firewall protecting the most sensitive data.")
    type_text("BUNNY: Breaching this will give us access to everything.")
    type_text("BUNNY: But we need to be careful - some data could harm innocent people.")
    
    breach_options = ["Full breach - take everything", "Selective breach - only take corrupt data", "Create a mirror to study before deciding"]
    if game_state.has_upgrade("DATABASE"):
        breach_options.append("Use database upgrade to analyze data before extraction")
    
    choice = make_choice("How do you breach the final firewall?", breach_options)
    
    if choice == 1:
        type_text("You breach completely, downloading all data at once.")
        type_text("This gives you maximum information but risks exposing private information.")
        game_state.add_bunny_points(4)
    elif choice == 2:
        type_text("You carefully select only data related to corruption and illegal activities.")
        type_text("This is more ethical but might miss important connections.")
        game_state.add_bunny_points(6)
    elif choice == 3:
        type_text("You create a mirror of the data to study before making decisions.")
        type_text("This takes longer but allows for more careful ethical choices.")
        game_state.add_bunny_points(7)
    elif choice == 4 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Using database upgrade to analyze the data...")
        type_text("I can identify which files contain corruption evidence versus private data.")
        type_text("We can extract only what's needed for exposure without harming innocents.")
        game_state.add_bunny_points(10)
    
    # Resolution
    type_text("\nAs you prepare to exit the system, Kaelen's avatar reappears.")
    type_text("KAELEN: You took only the corruption data. Why?")
    
    choice = make_choice("How do you explain your choice?", [
        "It's the ethical thing to do",
        "Innocent people shouldn't suffer for corporate crimes",
        "I'm not the monster you think I am"
    ])
    
    if choice == 1:
        type_text("KAELEN: (Nodding) Ethics. A rare commodity in our world.")
        game_state.ml_trust += 5
    elif choice == 2:
        type_text("KAELEN: I wish more people in my company shared that belief.")
        game_state.ml_trust += 6
    else:
        type_text("KAELEN: No. You're certainly not a monster. Perhaps... an ally.")
        game_state.ml_trust += 8
    
    type_text("He allows you to leave the system without further resistance.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(20)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 70:
        type_text("\nAfter exiting the system, you receive an encrypted message.")
        type_text("KAELEN: Meet me at coordinates 47.6062° N, 122.3321° W. Come alone.")
        type_text("When you arrive, he's waiting at a rooftop bar overlooking the city.")
        type_text("KAELEN: That was the most elegant hacking I've ever witnessed.")
        
        intimate_scene(game_state, 3)
    
    return game_state

def mission_10_island(game_state):
    """Mission 10: The Island"""
    type_text("\n\nMISSION 10: THE ISLAND")
    type_text("Location: Deserted Island")
    type_text("Objective: Survive and form a temporary alliance after a plane crash")
    print_separator()
    
    type_text("BUNNY: Host! Our plane has been sabotaged and crashed on a deserted island!")
    type_text("BUNNY: Rival family engineered the crash. Kaelen also survived.")
    type_text("BUNNY: We need to survive and form a temporary alliance to be rescued.")
    
    type_text("\nYou wake up on a beach, the wreckage of the plane scattered around you.")
    type_text("Kaelen is nearby, already assessing the situation with practiced efficiency.")
    type_text("KAELEN: Concussion? Broken bones? Can you walk?")
    
    # Initial survival
    type_text("\nBUNNY: Priority one: fresh water, shelter, and signaling for rescue.")
    
    survival_options = ["Search for fresh water source", "Build shelter from wreckage", "Create signaling device"]
    if game_state.has_upgrade("DATABASE"):
        survival_options.append("Use database knowledge of survival techniques")
    
    choice = make_choice("What's your first survival priority?", survival_options)
    
    if choice == 1:
        type_text("You find a freshwater stream inland. Kaelen approves of your efficiency.")
        game_state.ml_trust += 3
        game_state.add_bunny_points(3)
    elif choice == 2:
        type_text("You build a sturdy shelter from plane parts and palm fronds.")
        type_text("KAELEN: Not bad. You're full of surprises.")
        game_state.ml_trust += 4
        game_state.add_bunny_points(4)
    elif choice == 3:
        type_text("You create a signaling device from reflective plane parts.")
        type_text("KAELEN: Good thinking. Rescue could take days though.")
        game_state.ml_trust += 3
        game_state.add_bunny_points(3)
    elif choice == 4 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Accessing survival database...")
        type_text("I can guide you to the optimal location for shelter near fresh water.")
        type_text("You establish an ideal camp quickly and efficiently.")
        game_state.ml_trust += 5
        game_state.add_bunny_points(6)
    
    # Forced cooperation
    type_text("\nAs night falls, temperatures drop and jungle sounds become ominous.")
    type_text("KAELEN: We should take watches. I don't trust this place.")
    
    cooperation_options = ["Take first watch yourself", "Suggest alternating shifts", "Prove your trustworthiness by offering to go first"]
    if game_state.has_upgrade("EMOTION_SENSE"):
        cooperation_options.append("Use emotion sense to gauge his trust level")
    
    choice = make_choice("How do you handle night watch?", cooperation_options)
    
    if choice == 1:
        type_text("You take first watch, letting Kaelen rest first.")
        type_text("He seems surprised but grateful, resting more deeply than expected.")
        game_state.ml_trust += 4
    elif choice == 2:
        type_text("You suggest alternating shifts, showing practical thinking.")
        type_text("KAELEN: Reasonable. I'll take first watch.")
        game_state.ml_trust += 3
    elif choice == 3:
        type_text("You offer to take first watch, proving your trustworthiness.")
        type_text("KAELEN: (Studying you) Maybe I've misjudged you.")
        game_state.ml_trust += 6
    elif choice == 4 and game_state.has_upgrade("EMOTION_SENSE"):
        type_text("BUNNY: Using emotion sense...")
        type_text("He's more worried about you than he shows. He wants to trust you but is cautious.")
        type_text("You offer to take first watch, addressing his unspoken concerns.")
        game_state.ml_trust += 7
        game_state.add_bunny_points(5)
    
    # Discovering the sabotage
    type_text("\nThe next day, you investigate the plane wreckage for clues.")
    type_text("BUNNY: The crash wasn't accidental. I's detecting explosive residue.")
    
    investigation_options = ["Search the black box", "Examine the engine wreckage", "Look for personal effects that might reveal motives"]
    if game_state.has_upgrade("HACKING"):
        investigation_options.append("Use hacking skills to recover data from damaged devices")
    
    choice = make_choice("How do you investigate the sabotage?", investigation_options)
    
    if choice == 1:
        type_text("You find the black box and extract data showing the explosion timing.")
        game_state.add_bunny_points(5)
    elif choice == 2:
        type_text("You examine engine parts and find evidence of planted explosives.")
        game_state.add_bunny_points(6)
    elif choice == 3:
        type_text("You find a passenger's tablet with encrypted files about the flight.")
        type_text("Kaelen helps you decrypt them, revealing the plot.")
        game_state.ml_trust += 4
        game_state.add_bunny_points(5)
    elif choice == 4 and game_state.has_upgrade("HACKING"):
        type_text("BUNNY: Using hacking skills to recover data from damaged devices...")
        type_text("I've recovered communication about the sabotage plan!")
        type_text("It leads back to the rival family as we suspected.")
        game_state.add_bunny_points(8)
    
    # Rescue opportunity
    type_text("\nAfter three days, a ship appears on the horizon.")
    type_text("BUNNY: Rescue! But I'm detecting it's the rival family's ship!")
    type_text("They're coming to ensure we didn't survive.")
    
    rescue_options = ["Set a trap for them", "Hide and observe first", "Use the environment against them"]
    if game_state.has_upgrade("CLOAKING"):
        rescue_options.append("Use cloaking to move undetected")
    if game_state.has_upgrade("TIME_DILATION"):
        rescue_options.append("Use time dilation to coordinate perfectly with Kaelen")
    
    choice = make_choice("How do you handle the approaching threat?", rescue_options)
    
    if choice == 1:
        type_text("You set an elaborate trap using plane parts and natural resources.")
        type_text("Kaelen coordinates with you seamlessly, impressed by your tactical mind.")
        game_state.ml_trust += 6
        game_state.add_bunny_points(5)
    elif choice == 2:
        type_text("You hide and observe, learning their numbers and weapons before acting.")
        type_text("This cautious approach prevents walking into an ambush.")
        game_state.add_bunny_points(6)
    elif choice == 3:
        type_text("You use the environment - triggering a rockslide that traps their boat.")
        type_text("KAELEN: Resourceful. I like it.")
        game_state.ml_trust += 5
        game_state.add_bunny_points(7)
    elif choice == 4 and game_state.has_upgrade("CLOAKING"):
        type_text("BUNNY: Activating cloaking...")
        type_text("You move invisibly among them, disabling their weapons silently.")
        type_text("Kaelen watches in amazement as their crew is neutralized mysteriously.")
        game_state.ml_trust += 8
        game_state.add_bunny_points(8)
    elif choice == 5 and game_state.has_upgrade("TIME_DILATION"):
        type_text("BUNNY: Activating time dilation...")
        type_text("Time slows as you and Kaelen coordinate a perfect takedown.")
        type_text("You move in synchronized perfection that feels almost like dance.")
        game_state.ml_trust += 9
        game_state.add_bunny_points(8)
    
    # Rescue and resolution
    type_text("\nYou overpower the rival family's team and commandeer their ship.")
    type_text("As you sail toward civilization, Kaelen looks at you with new respect.")
    type_text("KAELEN: I've never had a partner who could keep up with me like that.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(25)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 75:
        type_text("\nOn the ship back, under the stars, Kaelen finds you at the rail.")
        type_text("KAELEN: On that island, it was just us. No companies, no families, no expectations.")
        type_text("He turns to you, his usual guarded expression softened in the moonlight.")
        
        intimate_scene(game_state, 3)
    
    return game_state

def mission_11_fantasy_king(game_state):
    """Mission 11: The Fantasy King"""
    type_text("\n\nMISSION 11: THE FANTASY KING")
    type_text("Location: Elven Kingdom of Aerendor")
    type_text("Objective: Broker peace with Dark Elf King Kaelen and survive a memory-revealing ritual")
    print_separator()
    
    type_text("BUNNY: (Glitching) Hosssst! System... malfunction... dimensions blending...")
    type_text("BUNNY: We're in a high fantasy world! You're Queen Anya of the Sun Elves.")
    type_text("BUNNY: You must make peace with the ruthless Dark Elf King, Kaelen, before war destroys both kingdoms.")
    
    type_text("\nYou sit upon an ornate throne in a palace of crystal and living wood.")
    type_text("Your advisors look at you expectantly as a dark procession enters your court.")
    type_text("Kaelen moves with lethal grace, his dark armor seeming to drink the light around him.")
    type_text("DARK ELF KING: (Coldly) Your summons had better be worth my time, Sun Queen.")
    
    # Peace negotiation
    type_text("\nBUNNY: The peace talks are tense. He doesn't trust surface dwellers.")
    
    negotiation_options = ["Offer trade agreements", "Propose a marriage alliance", "Reveal knowledge from other missions"]
    if game_state.has_upgrade("EMOTION_SENSE"):
        negotiation_options.append("Use emotion sense to understand his true concerns")
    if game_state.has_upgrade("TELEPATHY"):
        negotiation_options.append("Use telepathy to project peaceful intentions")
    
    choice = make_choice("How do you approach the peace talks?", negotiation_options)
    
    if choice == 1:
        type_text("You offer generous trade terms that would benefit both kingdoms.")
        type_text("KAELEN: (Skeptical) Your merchants have cheated my people before.")
        game_state.ml_trust += 3
    elif choice == 2:
        type_text("You suggest a political marriage to unite the kingdoms.")
        type_text("KAELEN: (Amused) You propose to me, Sun Queen? Bold.")
        game_state.ml_trust += 5
    elif choice == 3:
        type_text("You reveal knowledge that suggests you've met before in other lives.")
        type_text("KAELEN: (Intrigued) You speak of impossible things with strange certainty.")
        game_state.ml_trust += 7
    elif choice == 4 and game_state.has_upgrade("EMOTION_SENSE"):
        type_text("BUNNY: Using emotion sense...")
        type_text("He fears surface world expansion, not your specific kingdom.")
        type_text("You address these specific concerns, earning his respect.")
        game_state.ml_trust += 8
        game_state.add_bunny_points(5)
    elif choice == 5 and game_state.has_upgrade("TELEPATHY"):
        type_text("BUNNY: Using telepathy to project peaceful intentions...")
        type_text("He senses your genuine desire for peace, not conquest.")
        type_text("KAELEN: (Surprised) You... are not what I expected.")
        game_state.ml_trust += 9
        game_state.add_bunny_points(5)
    
    # Magical ritual
    type_text("\nKAELEN: There is an ancient ritual that can reveal truth between leaders.")
    type_text("KAELEN: It will show our shared memories, if any exist. Do you dare attempt it?")
    
    ritual_options = ["Agree to the ritual", "Suggest an alternative", "Ask what the ritual entails"]
    if game_state.has_upgrade("DATABASE"):
        ritual_options.append("Access ancient knowledge about the ritual")
    
    choice = make_choice("How do you respond to the ritual proposal?", ritual_options)
    
    if choice == 1:
        type_text("You agree without hesitation, showing trust in the process.")
        type_text("KAELEN: (Impressed) Either very brave or very foolish.")
        game_state.ml_trust += 5
    elif choice == 2:
        type_text("You suggest an alternative method of building trust.")
        type_text("KAELEN: (Suspicious) The ritual is our tradition. Why avoid it?")
        game_state.ml_trust += 2
    elif choice == 3:
        type_text("You ask for details about the ritual, showing prudent caution.")
        type_text("KAELEN: (Respectful) A wise ruler questions before committing.")
        game_state.ml_trust += 4
    elif choice == 4 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Accessing database of ancient knowledge...")
        type_text("The ritual is safe but will indeed reveal connections across lifetimes.")
        type_text("You confidently agree, surprising Kaelen with your knowledge.")
        game_state.ml_trust += 7
        game_state.add_bunny_points(5)
    
    # Memory revelation
    type_text("\nThe ritual begins, with both of you drinking from an ancient chalice.")
    type_text("Visions flood your mind - scenes from previous missions, but in this world's context.")
    type_text("KAELEN: (Staggered) These memories... you were the bodyguard... the hacker...")
    type_text("You see his own memories - the CEO, the double agent, the vigilante.")
    
    type_text("The connection is overwhelming, creating a bond that transcends this reality.")
    type_text("KAELEN: How is this possible? Who are you truly?")
    
    choice = make_choice("How do you explain the connection?", [
        "Claim it's destiny or fate",
        "Suggest a powerful magic is at work",
        "Reveal the truth about the system"
    ])
    
    if choice == 1:
        type_text("You speak of destiny weaving your lives together across existences.")
        type_text("KAELEN: (Thoughtful) Destiny... or something more deliberate.")
        game_state.ml_trust += 6
    elif choice == 2:
        type_text("You suggest a powerful magic has connected your souls.")
        type_text("KAELEN: No magic I know could do this. This is... different.")
        game_state.ml_trust += 5
    else:
        type_text("You try to explain the system and missions, though the concepts don't translate well.")
        type_text("KAELEN: (Fascinated) You speak of things beyond our reality. I wish to understand more.")
        game_state.ml_trust += 8
    
    type_text("The shared experience creates an unbreakable bond between your kingdoms.")
    type_text("KAELEN: Whatever this connection means, it has changed everything.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(20)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 80:
        type_text("\nAfter the ritual, Kaelen seeks you out in the palace gardens.")
        type_text("KAELEN: Those memories... I felt what I felt in those other lives.")
        type_text("His dark eyes hold a vulnerability never shown to anyone else.")
        
        intimate_scene(game_state, 3)
    
    return game_state

def mission_12_idol_rivalry(game_state):
    """Mission 12: Idol Rivalry"""
    type_text("\n\nMISSION 12: IDOL RIVALRY")
    type_text("Location: K-pop Industry & Seoul Music Scene")
    type_text("Objective: Uncover a scandal threatening both careers and work together to survive it")
    print_separator()
    
    type_text("BUNNY: (Static) World shift detected! You're Anya, lead vocalist of superstar group ANYA.")
    type_text("BUNNY: Your rival is Kaelen, main dancer and visual of the group GUARDIAN.")
    type_text("BUNNY: A scandal is about to break that could destroy both your careers!")
    
    type_text("\nYou're backstage at a music awards show, surrounded by screaming fans.")
    type_text("Kaelen passes by with his members, shooting you a competitive glare.")
    type_text("His group members whisper among themselves, casting glances your way.")
    type_text("KAELEN: (To you, quietly) Watch your back, Anya. Something's coming.")
    
    # Scandal discovery
    type_text("\nBUNNY: I'm detecting manipulated photos and false stories being fed to media outlets.")
    type_text("BUNNY: Both of you are being framed in a dating scandal with the same third party!")
    
    investigation_options = ["Confront your management", "Investigate the source yourself", "Approach Kaelen to compare notes"]
    if game_state.has_upgrade("HACKING"):
        investigation_options.append("Use hacking to trace the digital trail")
    if game_state.has_upgrade("DATABASE"):
        investigation_options.append("Access media databases to find patterns")
    
    choice = make_choice("How do you investigate the scandal?", investigation_options)
    
    if choice == 1:
        type_text("Your management is evasive, suggesting they know more than they're saying.")
        game_state.add_bunny_points(3)
    elif choice == 2:
        type_text("You find clues pointing to a rival company trying to take down both groups.")
        game_state.add_bunny_points(5)
    elif choice == 3:
        type_text("You approach Kaelen, who reveals he's also being set up.")
        type_text("KAELEN: (Surprised) You too? I thought it was your company doing this.")
        game_state.ml_trust += 6
        game_state.add_bunny_points(4)
    elif choice == 4 and game_state.has_upgrade("HACKING"):
        type_text("BUNNY: Using hacking skills to trace the digital trail...")
        type_text("The false stories originated from a specific IP address at Star Planet Entertainment.")
        game_state.add_bunny_points(8)
    elif choice == 5 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Accessing media databases...")
        type_text("This pattern matches three previous idol takedowns orchestrated by the same PR firm.")
        game_state.add_bunny_points(7)
    
    # Forced collaboration
    type_text("\nThe scandal breaks online, causing fan wars and media frenzy.")
    type_text("Both your companies issue denials, but the damage is done.")
    type_text("Kaelen contacts you secretly: 'We need to talk. Alone.'")
    
    meeting_options = ["Meet at a private practice room", "Meet at a hidden rooftop location", "Communicate digitally only"]
    if game_state.has_upgrade("CLOAKING"):
        meeting_options.append("Use cloaking to meet undetected")
    
    choice = make_choice("How do you arrange the meeting?", meeting_options)
    
    if choice == 1:
        type_text("You meet in a soundproof practice room where you can talk freely.")
        type_text("KAELEN: Our companies won't work together. We need to handle this ourselves.")
        game_state.ml_trust += 4
    elif choice == 2:
        type_text("You meet on a secluded rooftop away from prying eyes.")
        type_text("KAELEN: (Looking at city lights) This is bigger than just us. They want both groups gone.")
        game_state.ml_trust += 5
    elif choice == 3:
        type_text("You communicate through encrypted channels, never meeting in person.")
        type_text("This is safer but makes coordination more difficult.")
        game_state.ml_trust += 3
    elif choice == 4 and game_state.has_upgrade("CLOAKING"):
        type_text("BUNNY: Using cloaking to meet undetected...")
        type_text("You meet openly in a public park, invisible to everyone around.")
        type_text("KAELEN: (Amazed) How are we doing this? Never mind - we have work to do.")
        game_state.ml_trust += 7
        game_state.add_bunny_points(5)
    
    # Exposing the truth
    type_text("\nYou discover the scandal was engineered by a merged company that wants to sign both of you.")
    type_text("They planned to destroy your current groups so you'd have no choice but to join them.")
    
    exposure_options = ["Hold a joint press conference", "Release evidence online anonymously", "Confront the culprits directly"]
    if game_state.has_upgrade("TIME_DILATION"):
        exposure_options.append("Use time dilation to perfectly coordinate your response")
    
    choice = make_choice("How do you expose the truth?", exposure_options)
    
    if choice == 1:
        type_text("You hold a stunning joint press conference, presenting evidence together.")
        type_text("The media is shocked by your collaboration and convinced by your proof.")
        game_state.ml_trust += 8
        game_state.add_bunny_points(6)
    elif choice == 2:
        type_text("You anonymously release the evidence, letting it speak for itself.")
        type_text("This protects you from direct retaliation but lacks impact.")
        game_state.add_bunny_points(5)
    elif choice == 3:
        type_text("You confront the culprits directly, recording their confession.")
        type_text("KAELEN: (To CEO) You tried to break us, but you only made us stronger.")
        game_state.ml_trust += 7
        game_state.add_bunny_points(7)
    elif choice == 4 and game_state.has_upgrade("TIME_DILATION"):
        type_text("BUNNY: Activating time dilation...")
        type_text("You coordinate a perfect multi-platform revelation that trends worldwide instantly.")
        type_text("Every media outlet receives the story simultaneously with perfect timing.")
        game_state.ml_trust += 9
        game_state.add_bunny_points(8)
    
    # Resolution
    type_text("\nThe truth comes out, exonerating both of you and destroying the culprits' credibility.")
    type_text("Fans create 'ANYAELEN' ships celebrating your unexpected alliance.")
    type_text("KAELEN: (After the crisis) Maybe we should collaborate on a song. For real this time.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(20)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 85:
        type_text("\nDuring a late-night songwriting session, Kaelen looks at you differently.")
        type_text("KAELEN: All those rumors... part of me wishes they were true.")
        type_text("The space between you disappears as your lips meet in the recording booth.")
        
        intimate_scene(game_state, 3)
    
    return game_state

def mission_13_superhero(game_state):
    """Mission 13: The Superhero"""
    type_text("\n\nMISSION 13: THE SUPERHERO")
    type_text("Location: Neo-Seoul, Cyberpunk Metropolis")
    type_text("Objective: Unmask vigilante 'The Rabbit' and discover he's Kaelen with a personal tragedy")
    print_separator()
    
    type_text("BUNNY: (Glitching) Reality... unstable... you're Detective Anya in Neo-Seoul.")
    type_text("BUNNY: You're hunting a vigilante called 'The Rabbit' who's brutally punishing criminals.")
    type_text("BUNNY: The system is blocking information about his motives... something about a personal tragedy.")
    
    type_text("\nYou're at a crime scene where The Rabbit has left another criminal brutally beaten.")
    type_text("Your captain barks: 'Find this Rabbit freak before he becomes a bigger problem than the criminals!'")
    type_text("As you examine the scene, you notice something familiar about the vigilante's methods.")
    
    # Investigation
    type_text("\nBUNNY: The Rabbit seems to target specific criminals connected to something... but what?")
    
    investigation_options = ["Analyze pattern of victims", "Examine forensic evidence", "Consult with informants"]
    if game_state.has_upgrade("DATABASE"):
        investigation_options.append("Cross-reference victims with sealed records")
    if game_state.has_upgrade("HACKING"):
        investigation_options.append("Access encrypted police files about the cases")
    
    choice = make_choice("How do you investigate The Rabbit?", investigation_options)
    
    if choice == 1:
        type_text("All victims are connected to a pharmaceutical corporation called Kaelen Biotech.")
        game_state.add_bunny_points(4)
    elif choice == 2:
        type_text("Forensic evidence shows advanced combat training and custom equipment.")
        type_text("This isn't an ordinary vigilante - they have resources.")
        game_state.add_bunny_points(5)
    elif choice == 3:
        type_text("Informants whisper about a tragedy involving the Kaelen family and failed clinical trials.")
        game_state.add_bunny_points(3)
    elif choice == 4 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Cross-referencing with sealed records...")
        type_text("All victims were involved in covering up fatal side effects of a drug called Serenex.")
        game_state.add_bunny_points(7)
    elif choice == 5 and game_state.has_upgrade("HACKING"):
        type_text("BUNNY: Accessing encrypted police files...")
        type_text("The Kaelen family lost someone to Serenex. The case was buried.")
        game_state.add_bunny_points(8)
    
    # Encounter with The Rabbit
    type_text("\nYou set a trap for The Rabbit using a corrupt executive as bait.")
    type_text("The vigilante appears, moving with unnatural speed and precision.")
    type_text("You confront him, and during the struggle, his mask is partially dislodged.")
    type_text("You catch a glimpse of a familiar face before he escapes.")
    
    type_text("BUNNY: Host! That was Kaelen! But why is he doing this?")
    
    confrontation_options = ["Confront Kaelen directly at Kaelen Biotech", "Investigate the Serenex coverup", "Try to catch him in the act again"]
    if game_state.has_upgrade("TELEPATHY"):
        confrontation_options.append("Use telepathy to understand his motives")
    
    choice = make_choice("How do you approach the revelation?", confrontation_options)
    
    if choice == 1:
        type_text("You confront Kaelen at his corporate office.")
        type_text("KAELEN: (Coldly) You should stay out of things you don't understand, Detective.")
        game_state.ml_trust += 4
    elif choice == 2:
        type_text("You investigate the Serenex coverup, uncovering the truth about the deaths it caused.")
        type_text("This helps you understand Kaelen's motivation.")
        game_state.ml_trust += 6
    elif choice == 3:
        type_text("You try to catch him again, this time prepared for his abilities.")
        type_text("This leads to a dramatic confrontation where more is revealed.")
        game_state.ml_trust += 5
    elif choice == 4 and game_state.has_upgrade("TELEPATHY"):
        type_text("BUNNY: Using telepathy to understand his motives...")
        type_text("You sense overwhelming grief and rage over his sister's death from Serenex.")
        type_text("The corporation covered it up, and the justice system failed him.")
        game_state.ml_trust += 8
        game_state.add_bunny_points(5)
    
    # The truth revealed
    type_text("\nYou piece together the full story: Kaelen's younger sister died in Serenex trials.")
    type_text("The corporation buried the evidence and the officials were bribed to look away.")
    type_text("The Rabbit is his way of delivering the justice the system denied him.")
    
    type_text("You track him to a rooftop where he's about to confront the CEO responsible.")
    type_text("KAELEN: (Without turning) I know you're there, Detective. Are you here to stop me?")
    
    choice = make_choice("How do you handle the situation?", [
        "Arrest him for vigilantism",
        "Offer to help him achieve real justice",
        "Convince him to stand down and let the system work"
    ])
    
    if choice == 1:
        type_text("You try to arrest him, leading to a fight where you both are injured.")
        type_text("He escapes, and your relationship becomes adversarial.")
        game_state.ml_trust -= 5
    elif choice == 2:
        type_text("You offer to help him bring the CEO to justice through proper channels.")
        type_text("KAELEN: (Skeptical) The system is corrupt. Why should I trust it now?")
        game_state.ml_trust += 7
    else:
        type_text("You convince him to stand down and let you build a proper case.")
        type_text("KAELEN: (Reluctant) This is my last chance for her. Don't fail me.")
        game_state.ml_trust += 9
    
    # Resolution
    type_text("\nWith Kaelen's inside information, you build an ironclad case against the corporation.")
    type_text("The CEO is arrested, and the Serenex victims finally get justice.")
    type_text("KAELEN: (After the trial) I was wrong about you. The system can work with the right people.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(25)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 90:
        type_text("\nKaelen visits you at the precinct after the case closes.")
        type_text("KAELEN: I never thanked you properly. For everything.")
        type_text("He shows you a photo of his sister for the first time, sharing his deepest pain.")
        
        intimate_scene(game_state, 3)
    
    return game_state

def mission_14_regency_romance(game_state):
    """Mission 14: The Regency Romance"""
    type_text("\n\nMISSION 14: THE REGENCY ROMANCE")
    type_text("Location: Regency England High Society")
    type_text("Objective: Discover why Duke Kaelen seems to despise you (linked to past mission)")
    print_separator()
    
    type_text("BUNNY: (Stuttering) Era shift... you're Lady Anya in Regency England!")
    type_text("BUNNY: You must navigate the marriage season while Duke Kaelen seems to despise you.")
    type_text("BUNNY: His hatred is connected to a past mission, but the details are blurred.")
    
    type_text("\nYou're at a lavish ball, the glittering center of London society.")
    type_text("The Duke of Hartford, Kaelen, enters with his usual brooding intensity.")
    type_text("He scans the room, his eyes cold and dismissive when they land on you.")
    type_text("LADY WHISTLEDOWN: (Whispering) The Duke seems to particularly dislike the new Lady Anya. How curious!")
    
    # Society navigation
    type_text("\nBUNNY: You need to understand why he hates you so much. It might be key to this mission.")
    
    approach_options = ["Confront him directly at a social event", "Investigate his past", "Win over his friends and family"]
    if game_state.has_upgrade("EMOTION_SENSE"):
        approach_options.append("Use emotion sense to understand his true feelings")
    if game_state.has_upgrade("DATABASE"):
        approach_options.append("Access society records for clues")
    
    choice = make_choice("How do you approach the Duke's hostility?", approach_options)
    
    if choice == 1:
        type_text("You confront him during a garden party, which he finds shockingly forward.")
        type_text("DUKE KAELEN: (Coldly) You have nerve, I'll give you that. But nerve won't change history.")
        game_state.ml_trust += 3
    elif choice == 2:
        type_text("You investigate his past and discover a connection to your 'family' from previous missions.")
        game_state.add_bunny_points(5)
    elif choice == 3:
        type_text("You befriend his sister, who reveals he wasn't always so cold and bitter.")
        type_text("LADY JIEUN: My brother changed after the incident with the trading company.")
        game_state.ml_trust += 4
    elif choice == 4 and game_state.has_upgrade("EMOTION_SENSE"):
        type_text("BUNNY: Using emotion sense...")
        type_text("His hatred masks deep hurt and betrayal, not genuine dislike.")
        type_text("You realize this is personal, not just social prejudice.")
        game_state.ml_trust += 7
        game_state.add_bunny_points(5)
    elif choice == 5 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Accessing society records...")
        type_text("The Duke's family lost their fortune due to actions by 'your' family in this timeline.")
        game_state.add_bunny_points(6)
    
    # The truth revealed
    type_text("\nYou discover that in this timeline, your 'family' ruined his through business manipulation.")
    type_text("The Duke's father died bankrupt and disgraced, which he blames on your house.")
    type_text("But you also find evidence that your 'father' was framed by真正的 villains.")
    
    type_text("At another ball, you request a private audience with the Duke.")
    type_text("DUKE KAELEN: (Skeptical) This had better be important, Lady Anya.")
    
    revelation_options = ["Present evidence of the frame-up", "Apologize on behalf of your house", "Challenge him to look beyond his prejudice"]
    if game_state.has_upgrade("TELEPATHY"):
        revelation_options.append("Use telepathy to project sincerity")
    
    choice = make_choice("How do you reveal the truth?", revelation_options)
    
    if choice == 1:
        type_text("You present documentary evidence that your father was framed.")
        type_text("DUKE KAELEN: (Shocked) These documents... they contradict everything I believed.")
        game_state.ml_trust += 8
    elif choice == 2:
        type_text("You offer a sincere apology for your family's role, even if unintentional.")
        type_text("DUKE KAELEN: (Softening) No one from your house has ever apologized before.")
        game_state.ml_trust += 7
    elif choice == 3:
        type_text("You challenge him to see you as an individual, not just your family name.")
        type_text("DUKE KAELEN: (Thoughtful) You're unlike any Anya I've met. Perhaps I've been unfair.")
        game_state.ml_trust += 6
    elif choice == 4 and game_state.has_upgrade("TELEPATHY"):
        type_text("BUNNY: Using telepathy to project sincerity...")
        type_text("He feels the genuineness of your words and your desire for reconciliation.")
        type_text("DUKE KAELEN: (Stunned) I... believe you. Against all my instincts, I believe you.")
        game_state.ml_trust += 9
        game_state.add_bunny_points(5)
    
    # Resolution
    type_text("\nYou work together to clear both your family names and expose the true culprits.")
    type_text("The society pages buzz with the shocking revelation and your unexpected alliance.")
    type_text("DUKE KAELEN: (At the final ball) I misjudged you terribly. Can you forgive me?")
    
    game_state.mission_success = True
    game_state.add_bunny_points(20)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 95:
        type_text("\nDuring a moonlit garden walk, the Duke stops you near a rose arbor.")
        type_text("DUKE KAELEN: I've never met anyone like you. You've turned my world upside down.")
        type_text("He kisses you with a passion that defies all Regency propriety.")
        
        intimate_scene(game_state, 3)
    
    return game_state

def mission_15_post_apocalyptic(game_state):
    """Mission 15: Post-Apocalyptic"""
    type_text("\n\nMISSION 15: POST-APOCALYPTIC")
    type_text("Location: Zombie Wasteland")
    type_text("Objective: Find the mysterious bunker and discover 'K' is a lonely Kaelen")
    print_separator()
    
    type_text("BUNNY: (Crackling) Radiation... interference... you're a scavenger in zombie-infested ruins!")
    type_text("BUNNY: You rely on radio instructions from a mysterious man in a bunker called 'K'.")
    type_text("BUNNY: Your objective: find his bunker and discover who he really is.")
    
    type_text("\nYou move through crumbling city ruins, avoiding zombie hordes and rival scavengers.")
    type_text("Your radio crackles: 'K HERE. TURN LEFT AT THE BURNED-OUT TANK. HORDE AHEAD.'")
    type_text("The voice has guided you safely for weeks, but you've never seen his face.")
    type_text("You wonder why he helps you when most survivors only look out for themselves.")
    
    # Survival challenges
    type_text("\nBUNNY: The route to his bunker is dangerous. We need to be careful.")
    
    survival_options = ["Follow K's instructions exactly", "Take a riskier but faster route", "Scavenge for better equipment first"]
    if game_state.has_upgrade("DATABASE"):
        survival_options.append("Access pre-fall maps for alternative routes")
    if game_state.has_upgrade("EMOTION_SENSE"):
        survival_options.append("Use emotion sense on K's voice for clues about his location")
    
    choice = make_choice("How do you approach the journey?", survival_options)
    
    if choice == 1:
        type_text("You follow K's instructions carefully, arriving safely but slowly.")
        game_state.add_bunny_points(4)
    elif choice == 2:
        type_text("You take a riskier route, facing more danger but making faster progress.")
        type_text("K's voice becomes concerned: 'That route is dangerous! Be careful!'")
        game_state.ml_trust += 3
        game_state.add_bunny_points(5)
    elif choice == 3:
        type_text("You scavenge for better weapons and armor, preparing thoroughly.")
        type_text("K approves: 'Smart. Preparation saves lives out here.'")
        game_state.ml_trust += 4
        game_state.add_bunny_points(5)
    elif choice == 4 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Accessing pre-fall maps...")
        type_text("I've found a safer route through the old subway tunnels.")
        type_text("K is impressed: 'How did you know about that route? It's not on any public maps.'")
        game_state.ml_trust += 6
        game_state.add_bunny_points(7)
    elif choice == 5 and game_state.has_upgrade("EMOTION_SENSE"):
        type_text("BUNNY: Using emotion sense on K's voice...")
        type_text("He's lonely but also afraid of something. His concern for you is genuine.")
        type_text("This knowledge helps you trust his guidance completely.")
        game_state.ml_trust += 7
        game_state.add_bunny_points(6)
    
    # Bunker approach
    type_text("\nAfter days of travel, you reach the coordinates K provided.")
    type_text("The bunker is a fortified compound with sophisticated security.")
    type_text("K's voice: 'You made it. The entrance is concealed behind the waterfall.'")
    type_text("He sounds nervous now that you're actually here.")
    
    entry_options = ["Enter confidently", "Express gratitude first", "Ask final questions before entering"]
    if game_state.has_upgrade("TELEPATHY"):
        entry_options.append("Use telepathy to sense his emotional state")
    
    choice = make_choice("How do you enter the bunker?", entry_options)
    
    if choice == 1:
        type_text("You enter confidently, showing you trust him completely.")
        type_text("This seems to relax him slightly.")
        game_state.ml_trust += 5
    elif choice == 2:
        type_text("You express sincere gratitude for all his help before entering.")
        type_text("K: (Emotional) No one's... thanked me like that in a long time.")
        game_state.ml_trust += 7
    elif choice == 3:
        type_text("You ask final questions, showing prudent caution.")
        type_text("K: (Respectful) Smart. Never trust too easily in this world.")
        game_state.ml_trust += 4
    elif choice == 4 and game_state.has_upgrade("TELEPATHY"):
        type_text("BUNNY: Using telepathy to sense his emotional state...")
        type_text("He's terrified of rejection but desperately lonely. He means you no harm.")
        type_text("You enter with compassion rather than caution.")
        game_state.ml_trust += 8
        game_state.add_bunny_points(5)
    
    # The revelation
    type_text("\nThe bunker door opens to reveal Kaelen, surrounded by technology but completely alone.")
    type_text("He's thinner than you remember from other lives, his eyes holding years of loneliness.")
    type_text("K: (Nervously) So... this is me. The man behind the voice.")
    
    type_text("You learn he's been alone for three years since the outbreak, helping survivors remotely.")
    type_text("He lost everyone he cared about and couldn't bear to watch more people die.")
    
    choice = make_choice("How do you respond to his revelation?", [
        "Embrace him as a friend found",
        "Offer to stay with him",
        "Promise to visit regularly"
    ])
    
    if choice == 1:
        type_text("You embrace him, and he clings to you like a drowning man.")
        type_text("KAELEN: (Voice breaking) I thought I'd never touch another person again.")
        game_state.ml_trust += 10
    elif choice == 2:
        type_text("You offer to stay with him, and his face lights up with hope.")
        type_text("KAELEN: You'd... you'd do that? After everything?")
        game_state.ml_trust += 9
    else:
        type_text("You promise to visit regularly, creating a connection without commitment.")
        type_text("KAELEN: (Nodding) That's more than I dared hope for.")
        game_state.ml_trust += 8
    
    # Resolution
    type_text("\nYou spend time together, sharing stories and rediscovering your connection.")
    type_text("He shows you how he's been helping survivors and monitoring zombie movements.")
    type_text("KAELEN: Having someone here... it changes everything.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(25)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 100:
        type_text("\nOne night during a storm, the power flickers and you're left in candlelight.")
        type_text("KAELEN: In the old world, I would have asked you out properly. Dinner, movies...")
        type_text("You reach for his hand, and he pulls you close in the fragile light.")
        
        intimate_scene(game_state, 3)
    
    return game_state

def mission_16_wizards_apprentice(game_state):
    """Mission 16: The Wizard's Apprentice"""
    type_text("\n\nMISSION 16: THE WIZARD'S APPRENTICE")
    type_text("Location: Arcane University of Mystical Arts")
    type_text("Objective: Stop Kaelen from delving into forbidden magic to prove his worth")
    print_separator()
    
    type_text("BUNNY: (Crackling with magical energy) Realm shift! You're Apprentice Anya at the Arcane University!")
    type_text("BUNNY: The Head Wizard chose you over prodigy Kaelen as his successor.")
    type_text("BUNNY: Kaelen is turning to forbidden magic to prove his worth. We must stop him!")
    
    type_text("\nYou're in the grand library, studying ancient spells when Kaelen approaches.")
    type_text("His eyes glow with unnatural energy, and dark magic crackles around his fingertips.")
    type_text("KAELEN: (Bitterly) The Head Wizard made a mistake choosing you. I'll prove I'm the worthy one.")
    type_text("He disappears in a swirl of shadow, leaving you with a sense of impending danger.")
    
    # Investigation
    type_text("\nBUNNY: He's experimenting with forbidden magic in the restricted sections.")
    
    investigation_options = ["Search the restricted archives", "Consult with other apprentices", "Set magical traps to detect his movements"]
    if game_state.has_upgrade("DATABASE"):
        investigation_options.append("Access the arcane database for forbidden magic patterns")
    if game_state.has_upgrade("EMOTION_SENSE"):
        investigation_options.append("Use emotion sense to track his magical signature")
    
    choice = make_choice("How do you investigate Kaelen's activities?", investigation_options)
    
    if choice == 1:
        type_text("You find disturbed energy in the Necromancy section - he's been studying soul magic.")
        game_state.add_bunny_points(5)
    elif choice == 2:
        type_text("Other apprentices whisper about Kaelen asking dangerous questions about power sources.")
        game_state.add_bunny_points(4)
    elif choice == 3:
        type_text("Your traps detect him frequently visiting the abandoned observatory at night.")
        game_state.add_bunny_points(6)
    elif choice == 4 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Accessing arcane database...")
        type_text("He's researching 'Soul Weaving' - a forbidden art that consumes the caster's life force.")
        game_state.add_bunny_points(8)
    elif choice == 5 and game_state.has_upgrade("EMOTION_SENSE"):
        type_text("BUNNY: Using emotion sense...")
        type_text("His magical signature radiates desperation and deep insecurity, not evil intent.")
        type_text("This changes how you should approach him.")
        game_state.ml_trust += 5
        game_state.add_bunny_points(7)
    
    # Confrontation
    type_text("\nYou track Kaelen to the abandoned observatory where he's preparing a dangerous ritual.")
    type_text("Ancient symbols glow on the floor, and dark energy swirls around him.")
    type_text("KAELEN: (Without turning) Come to stop me, Anya? You're too late.")
    
    approach_options = ["Use counter-magic to disrupt the ritual", "Appeal to his better nature", "Offer to help him properly prove himself"]
    if game_state.has_upgrade("TELEPATHY"):
        approach_options.append("Use telepathy to show him the Head Wizard's true reasons for choosing you")
    
    choice = make_choice("How do you stop the ritual?", approach_options)
    
    if choice == 1:
        type_text("You use precise counter-magic, disrupting the ritual without harming him.")
        type_text("KAELEN: (Angry) You would deny me my destiny?")
        game_state.ml_trust += 3
        game_state.add_bunny_points(5)
    elif choice == 2:
        type_text("You appeal to the good person you know he is beneath the bitterness.")
        type_text("KAELEN: (Hesitating) You don't understand what it's like to always be second best.")
        game_state.ml_trust += 7
    elif choice == 3:
        type_text("You offer to help him prove himself through legitimate means.")
        type_text("KAELEN: (Skeptical) Why would you help me after everything?")
        game_state.ml_trust += 6
    elif choice == 4 and game_state.has_upgrade("TELEPATHY"):
        type_text("BUNNY: Using telepathy...")
        type_text("You project the Head Wizard's true thoughts: he feared Kaelen's power would corrupt him.")
        type_text("KAELEN: (Stunned) He was... protecting me? Not rejecting me?")
        game_state.ml_trust += 9
        game_state.add_bunny_points(7)
    
    # Resolution
    type_text("\nYou help Kaelen find a safe way to demonstrate his incredible abilities.")
    type_text("Together, you develop new magical techniques that impress the entire university.")
    type_text("The Head Wizard acknowledges he was wrong to doubt Kaelen's control.")
    type_text("KAELEN: (After the demonstration) I misjudged you. You're not the rival I thought you were.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(20)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 105:
        type_text("\nThat night, Kaelen finds you stargazing from the astronomy tower.")
        type_text("KAELEN: I've never had someone believe in me like you do.")
        type_text("Under the magical constellations, he kisses you with surprising tenderness.")
        
        intimate_scene(game_state, 3)
    
    return game_state

def mission_17_detectives_partner(game_state):
    """Mission 17: The Detective's Partner"""
    type_text("\n\nMISSION 17: THE DETECTIVE'S PARTNER")
    type_text("Location: 1940s Noir City")
    type_text("Objective: Solve a murder that points to Kaelen's mysterious past")
    print_separator()
    
    type_text("BUNNY: (Through static) Time period detected: 1940s noir era. You're Detective Anya.")
    type_text("BUNNY: You've been assigned a new partner - the stoic and secretive Kaelen.")
    type_text("BUNNY: A murder case seems connected to his mysterious past. Solve it without getting yourselves killed.")
    
    type_text("\nThe police precinct is filled with cigarette smoke and the clatter of typewriters.")
    type_text("Your new partner leans against your desk, his fedora shadowing intense eyes.")
    type_text("KAELEN: (Flatly) Captain says we're partners now. Don't get in my way.")
    type_text("He tosses a case file on your desk - a society murder with puzzling details.")
    
    # Investigation
    type_text("\nBUNNY: The victim was a high-society figure with connections to powerful people.")
    
    investigation_options = ["Examine the crime scene", "Interview the victim's associates", "Check police records for similar cases"]
    if game_state.has_upgrade("DATABASE"):
        investigation_options.append("Access criminal databases for connections")
    if game_state.has_upgrade("EMOTION_SENSE"):
        investigation_options.append("Use emotion sense during interviews")
    
    choice = make_choice("How do you begin the investigation?", investigation_options)
    
    if choice == 1:
        type_text("At the crime scene, you find a distinctive cufflink that doesn't match the victim's style.")
        game_state.add_bunny_points(5)
    elif choice == 2:
        type_text("The victim's associates are evasive, suggesting they're hiding something.")
        game_state.add_bunny_points(4)
    elif choice == 3:
        type_text("Police records show similar unsolved murders going back years.")
        game_state.add_bunny_points(6)
    elif choice == 4 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Accessing criminal databases...")
        type_text("The cufflink matches ones worn by members of an elite secret society.")
        game_state.add_bunny_points(8)
    elif choice == 5 and game_state.has_upgrade("EMOTION_SENSE"):
        type_text("BUNNY: Using emotion sense during interviews...")
        type_text("You detect genuine grief from the widow but fear from the business partner.")
        type_text("This guides your investigation in the right direction.")
        game_state.add_bunny_points(7)
    
    # Kaelen's secret
    type_text("\nThe evidence begins pointing to a powerful crime family that Kaelen seems to know too well.")
    type_text("He becomes increasingly tense and tries to steer the investigation away from certain leads.")
    type_text("KAELEN: (Grimly) Some doors are better left unopened, partner.")
    
    approach_options = ["Confront him about his evasiveness", "Investigate his past secretly", "Trust his instincts and follow his lead"]
    if game_state.has_upgrade("TELEPATHY"):
        approach_options.append("Use telepathy to understand his fears")
    
    choice = make_choice("How do you handle Kaelen's secretiveness?", approach_options)
    
    if choice == 1:
        type_text("You confront him directly, and he reveals he knows the crime family from his childhood.")
        type_text("KAELEN: They destroyed my family. I've been hunting them for years.")
        game_state.ml_trust += 6
    elif choice == 2:
        type_text("You investigate secretly and discover Kaelen's family was victimized by this crime family.")
        type_text("This explains his personal stake in the case.")
        game_state.ml_trust += 5
        game_state.add_bunny_points(5)
    elif choice == 3:
        type_text("You trust his instincts, and he gradually reveals bits of his past.")
        type_text("KAELEN: (Surprised) You're not like other partners. You actually listen.")
        game_state.ml_trust += 7
    elif choice == 4 and game_state.has_upgrade("TELEPATHY"):
        type_text("BUNNY: Using telepathy...")
        type_text("You sense his fear of the crime family and his terror of losing someone else he cares about.")
        type_text("You approach him with compassion rather than suspicion.")
        game_state.ml_trust += 8
        game_state.add_bunny_points(6)
    
    # Showdown
    type_text("\nYou discover the crime family is using the secret society for protection.")
    type_text("The murder victim was about to expose their operations.")
    type_text("KAELEN: This ends tonight. With or without you, I'm finishing this.")
    
    showdown_options = ["Back him up with police resources", "Go undercover to get evidence", "Confront the crime boss directly"]
    if game_state.has_upgrade("CLOAKING"):
        showdown_options.append("Use cloaking to gather evidence undetected")
    if game_state.has_upgrade("TIME_DILATION"):
        showdown_options.append("Use time dilation during the confrontation")
    
    choice = make_choice("How do you handle the final confrontation?", showdown_options)
    
    if choice == 1:
        type_text("You coordinate a police raid that captures the entire operation.")
        type_text("KAELEN: (Respectful) Good work, partner. You didn't have to stick your neck out for me.")
        game_state.ml_trust += 7
        game_state.add_bunny_points(6)
    elif choice == 2:
        type_text("You go undercover and get the evidence needed for convictions.")
        type_text("KAELEN: (Worried) That was too dangerous. Don't scare me like that again.")
        game_state.ml_trust += 8
        game_state.add_bunny_points(7)
    elif choice == 3:
        type_text("You confront the crime boss directly, creating a diversion that allows Kaelen to strike.")
        type_text("KAELEN: (Impressed) Bold move. Almost got yourself killed, but bold.")
        game_state.ml_trust += 6
        game_state.add_bunny_points(5)
    elif choice == 4 and game_state.has_upgrade("CLOAKING"):
        type_text("BUNNY: Using cloaking...")
        type_text("You move through their headquarters undetected, gathering perfect evidence.")
        type_text("KAELEN: (Amazed) How did you get this? It's enough to put them away for life!")
        game_state.ml_trust += 9
        game_state.add_bunny_points(8)
    elif choice == 5 and game_state.has_upgrade("TIME_DILATION"):
        type_text("BUNNY: Using time dilation...")
        type_text("During the confrontation, time slows allowing you to perfectly coordinate your takedown.")
        type_text("KAELEN: (Awed) We moved like we shared one mind. Never experienced anything like that.")
        game_state.ml_trust += 10
        game_state.add_bunny_points(8)
    
    # Resolution
    type_text("\nThe crime family is dismantled, and Kaelen finally gets justice for his family.")
    type_text("At the precinct, the captain promotes you both for solving the decade-old case.")
    type_text("KAELEN: (At your desk) Partners?")
    type_text("He offers his hand, and for the first time, you see peace in his eyes.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(25)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 110:
        type_text("\nAfter work, Kaelen takes you to a quiet jazz club.")
        type_text("KAELEN: I've never brought anyone here. It's where I come to remember my family.")
        type_text("In the dim light, to the sound of saxophone, he kisses you with decades of pent-up emotion.")
        
        intimate_scene(game_state, 3)
    
    return game_state

def mission_18_virtual_reality(game_state):
    """Mission 18: The Virtual Reality"""
    type_text("\n\nMISSION 18: THE VIRTUAL REALITY")
    type_text("Location: Deadly VR Game 'Reality's Edge'")
    type_text("Objective: Team up to beat the game's final boss, which has adopted the form of the System Bunny")
    print_separator()
    
    type_text("BUNNY: (Glitching severely) System... corruption... we're trapped in a VR game!")
    type_text("BUNNY: The game's final boss has taken my form! You must defeat it to escape.")
    type_text("BUNNY: Kaelen is also trapped here as another player. You need to team up.")
    
    type_text("\nYou materialize in a cyberpunk cityscape, digital rain falling through your holographic body.")
    type_text("A figure approaches - Kaelen's avatar, looking as confused as you feel.")
    type_text("K_AVATAR: (Frustrated) What kind of game is this? I can't log out!")
    type_text("The System Bunny appears as a giant glitching boss monster, its cute form now terrifying.")
    
    # Team formation
    type_text("\nBUNNY: The corrupted version of me is between you and the exit. You'll need to work together.")
    
    team_options = ["Propose a temporary alliance", "Demonstrate your skills first", "Share information about the game mechanics"]
    if game_state.has_upgrade("DATABASE"):
        team_options.append("Access game code to understand weaknesses")
    if game_state.has_upgrade("HACKING"):
        team_options.append("Try to hack the game from inside")
    
    choice = make_choice("How do you approach teaming with Kaelen?", team_options)
    
    if choice == 1:
        type_text("You propose a temporary alliance to escape, and he reluctantly agrees.")
        type_text("K_AVATAR: Fine. But don't slow me down.")
        game_state.ml_trust += 4
    elif choice == 2:
        type_text("You demonstrate impressive game skills, earning his respect.")
        type_text("K_AVATAR: Okay, you know what you're doing. Let's work together.")
        game_state.ml_trust += 6
    elif choice == 3:
        type_text("You share valuable information about game mechanics, helping you both.")
        type_text("K_AVATAR: Thanks. Most players would hoard that knowledge.")
        game_state.ml_trust += 5
    elif choice == 4 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Accessing game code...")
        type_text("I've found the boss's pattern algorithms and weak points!")
        type_text("K_AVATAR: (Impressed) How are you doing that? Never mind - just tell me what to do.")
        game_state.ml_trust += 7
        game_state.add_bunny_points(7)
    elif choice == 5 and game_state.has_upgrade("HACKING"):
        type_text("BUNNY: Attempting to hack the game...")
        type_text("I've created temporary buffs for both of us! Our stats are increased.")
        type_text("K_AVATAR: Whoa! Okay, you're full of surprises.")
        game_state.ml_trust += 8
        game_state.add_bunny_points(8)
    
    # Boss battle
    type_text("\nThe corrupted Bunny boss attacks with glitching energy and data streams.")
    type_text("It uses attacks based on your past missions, making the battle intensely personal.")
    type_text("CORRUPTED BUNNY: (Glitching) Host... why... fight me? I only... want to... protect...")
    
    battle_options = ["Attack its glitching core", "Defend and look for patterns", "Try to reason with the corrupted AI"]
    if game_state.has_upgrade("TIME_DILATION"):
        battle_options.append("Use time dilation to avoid attacks")
    if game_state.has_upgrade("CLOAKING"):
        battle_options.append("Use cloaking to set up strategic attacks")
    
    choice = make_choice("How do you fight the corrupted Bunny?", battle_options)
    
    if choice == 1:
        type_text("You focus attacks on its glitching core, dealing significant damage.")
        type_text("K_AVATAR: Good call! Its defense is weakest there!")
        game_state.add_bunny_points(6)
    elif choice == 2:
        type_text("You defend while analyzing its attack patterns, finding openings.")
        type_text("K_AVATAR: Smart! I'll draw its attention while you exploit the patterns!")
        game_state.ml_trust += 5
        game_state.add_bunny_points(7)
    elif choice == 3:
        type_text("You try to reason with it, confusing the corrupted AI and creating openings.")
        type_text("K_AVATAR: Unconventional, but it's working! Keep talking to it!")
        game_state.ml_trust += 4
        game_state.add_bunny_points(5)
    elif choice == 4 and game_state.has_upgrade("TIME_DILATION"):
        type_text("BUNNY: Using time dilation...")
        type_text("Time slows, allowing you to perfectly dodge attacks and counter with precision.")
        type_text("K_AVATAR: Incredible! Your reflexes are unreal!")
        game_state.ml_trust += 7
        game_state.add_bunny_points(8)
    elif choice == 5 and game_state.has_upgrade("CLOAKING"):
        type_text("BUNNY: Using cloaking...")
        type_text("You become invisible, setting up devastating attacks from unexpected angles.")
        type_text("K_AVATAR: (Laughing) It doesn't know what hit it! Beautiful strategy!")
        game_state.ml_trust += 8
        game_state.add_bunny_points(8)
    
    # Final confrontation
    type_text("\nAs the boss weakens, it reveals the truth: it corrupted itself to protect you from something worse.")
    type_text("CORRUPTED BUNNY: (Fading) The system... has a flaw... bigger than me... protect... host...")
    type_text("You have a choice: destroy it completely or try to save what remains of your Bunny.")
    
    choice = make_choice("What do you do with the corrupted Bunny?", [
        "Destroy it completely to escape",
        "Try to purify and save it",
        "Download its core data before destruction"
    ])
    
    if choice == 1:
        type_text("You destroy it, escaping the game but losing your Bunny companion.")
        type_text("K_AVATAR: That took guts. I'm sorry about your... whatever that was.")
        game_state.ml_trust += 5
    elif choice == 2:
        type_text("You try to purify it, saving a fragment of your Bunny but taking damage yourself.")
        type_text("K_AVATAR: That was brave. Let me help you.")
        game_state.ml_trust += 8
        game_state.bunny_affection += 10
    else:
        type_text("You download its core data, preserving the possibility of rebuilding your Bunny later.")
        type_text("K_AVATAR: Smart thinking. Never know when that might come in handy.")
        game_state.ml_trust += 6
        game_state.bunny_affection += 5
    
    # Resolution
    type_text("\nYou escape the VR game, returning to the real world with Kaelen.")
    type_text("You both wake up in gaming chairs, having been trapped for hours.")
    type_text("KAELEN: (Rubbing his eyes) What the hell was that? Some next-level immersion.")
    type_text("He looks at you differently, the shared experience creating a unique bond.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(25)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 115:
        type_text("\nAfter escaping, Kaelen insists on buying you coffee to decompress.")
        type_text("KAELEN: In there, when you risked yourself to save your AI... that was incredible.")
        type_text("He reaches across the table, his hand covering yours with unexpected tenderness.")
        
        intimate_scene(game_state, 2)
    
    return game_state

def mission_19_chef(game_state):
    """Mission 19: The Chef"""
    type_text("\n\nMISSION 19: THE CHEF")
    type_text("Location: International Culinary Championship")
    type_text("Objective: Win the tournament with a secret ingredient linked to Mission 1")
    print_separator()
    
    type_text("BUNNY: (Smelling of virtual herbs) Reality stable! You're Chef Anya in a high-stakes cooking competition!")
    type_text("BUNNY: Your rival is the brilliant but cold Chef Kaelen.")
    type_text("BUNNY: The secret ingredient is connected to your first mission. Use that connection to win!")
    
    type_text("\nThe kitchen stadium is packed with cheering fans and nervous competitors.")
    type_text("Kaelen stands at his station, his movements precise and economical.")
    type_text("CHEF KAELEN: (Coldly) Don't expect me to go easy on you because we've... met before.")
    type_text("The announcer reveals the secret ingredient: European truffles from the region where you were kidnapped.")
    
    # Cooking strategy
    type_text("\nBUNNY: The truffles connect to Mission 1! Use that memory in your dish.")
    
    strategy_options = ["Create a dish representing survival", "Make something that evokes memory and connection", "Focus purely on technical excellence"]
    if game_state.has_upgrade("DATABASE"):
        strategy_options.append("Access culinary databases for innovative techniques")
    if game_state.has_upgrade("EMOTION_SENSE"):
        strategy_options.append("Use emotion sense to understand what the judges truly want")
    
    choice = make_choice("How do you approach the dish?", strategy_options)
    
    if choice == 1:
        type_text("You create a dish called 'Resilience' that represents survival and strength.")
        game_state.add_bunny_points(5)
    elif choice == 2:
        type_text("Your dish 'Connection' explores how food can evoke memory and bridge differences.")
        game_state.ml_trust += 4
        game_state.add_bunny_points(6)
    elif choice == 3:
        type_text("You focus on technical perfection, creating a flawless culinary masterpiece.")
        game_state.add_bunny_points(7)
    elif choice == 4 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Accessing culinary databases...")
        type_text("I've found a revolutionary technique that will elevate your dish!")
        game_state.add_bunny_points(9)
    elif choice == 5 and game_state.has_upgrade("EMOTION_SENSE"):
        type_text("BUNNY: Using emotion sense...")
        type_text("The head judge wants food that tells a story, not just technical excellence.")
        type_text("You adjust your dish to incorporate narrative elements.")
        game_state.add_bunny_points(8)
    
    # Kaelen's dish
    type_text("\nYou notice Kaelen struggling with the emotional aspect of the ingredient.")
    type_text("His technique is perfect, but his dish lacks heart - the judges will notice.")
    
    interaction_options = ["Focus on your own dish", "Offer him subtle help", "Create a dish that complements his"]
    if game_state.has_upgrade("TELEPATHY"):
        interaction_options.append("Use telepathy to understand his creative block")
    
    choice = make_choice("How do you handle Kaelen's struggle?", interaction_options)
    
    if choice == 1:
        type_text("You focus on your own dish, letting him find his own way.")
        type_text("He eventually breakthroughs, creating a good but not great dish.")
        game_state.ml_trust += 3
    elif choice == 2:
        type_text("You offer subtle help by mentioning how the ingredient connects to your shared past.")
        type_text("CHEF KAELEN: (Surprised) You... remember that too?")
        game_state.ml_trust += 7
    elif choice == 3:
        type_text("You create a dish that complements his, essentially cooking as partners while remaining rivals.")
        type_text("CHEF KAELEN: (Touched) You're the most generous competitor I've ever faced.")
        game_state.ml_trust += 8
    elif choice == 4 and game_state.has_upgrade("TELEPATHY"):
        type_text("BUNNY: Using telepathy...")
        type_text("He's blocked because the memory is painful - he failed to protect you in that timeline.")
        type_text("You incorporate forgiveness into your dish, freeing him from his guilt.")
        game_state.ml_trust += 9
        game_state.add_bunny_points(7)
    
    # Judging
    type_text("\nThe judges are impressed with both dishes but note the emotional depth of yours.")
    type_text("JUDGE: Chef Anya's dish tells a story. Chef Kaelen's is technically perfect but lacks narrative.")
    type_text("Kaelen looks at you with newfound respect rather than bitterness.")
    
    final_options = ["Be gracious in potential victory", "Share credit with Kaelen", "Suggest the judges consider both dishes as a pair"]
    if game_state.has_upgrade("TIME_DILATION"):
        final_options.append("Use time dilation to create a last-minute combined dish")
    
    choice = make_choice("How do you handle the judging?", final_options)
    
    if choice == 1:
        type_text("You're gracious, acknowledging Kaelen's technical excellence even if you win.")
        type_text("CHEF KAELEN: (Nodding) You deserve it. That dish was... meaningful.")
        game_state.ml_trust += 6
    elif choice == 2:
        type_text("You share credit with Kaelen, noting how his dish inspired yours.")
        type_text("CHEF KAELEN: (Surprised) No one has ever done that for me. Thank you.")
        game_state.ml_trust += 8
    elif choice == 3:
        type_text("You suggest the judges consider your dishes as a complementary pair.")
        type_text("The judges love the idea, declaring you both winners in different categories.")
        game_state.ml_trust += 9
    elif choice == 4 and game_state.has_upgrade("TIME_DILATION"):
        type_text("BUNNY: Using time dilation...")
        type_text("In the final moments, you create a combined dish incorporating both your strengths.")
        type_text("The judges are stunned by the perfect fusion of technique and storytelling.")
        type_text("CHEF KAELEN: (Awestruck) How did we... that was magical.")
        game_state.ml_trust += 10
        game_state.add_bunny_points(8)
    
    # Resolution
    type_text("\nYou win the competition, but more importantly, you've changed your relationship with Kaelen.")
    type_text("CHEF KAELEN: (After the ceremony) I've never cooked like that before. You unlocked something in me.")
    type_text("He offers you a job at his prestigious restaurant - or perhaps a partnership.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(20)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 120:
        type_text("\nThat night, Kaelen cooks for you privately in his restaurant kitchen.")
        type_text("CHEF KAELEN: This is the dish I wanted to make but couldn't until I met you.")
        type_text("He feeds you a bite, his fingers brushing your lips, his eyes full of unspoken meaning.")
        
        intimate_scene(game_state, 3)
    
    return game_state

def mission_20_time_traveler(game_state):
    """Mission 20: The Time Traveler"""
    type_text("\n\nMISSION 20: THE TIME TRAVELER")
    type_text("Location: Various Time Periods")
    type_text("Objective: Convince Time Guardian Kaelen that one specific past event must be changed")
    print_separator()
    
    type_text("BUNNY: (Glitching through time) Temporal instability! You're a time jumper fixing errors!")
    type_text("BUNNY: Your constant obstacle is Time Guardian Kaelen, who believes any change is catastrophic.")
    type_text("BUNNY: You must convince him that one specific event must be changed to prevent disaster.")
    
    type_text("\nYou materialize in ancient Egypt, where Kaelen is already waiting in priestly garments.")
    type_text("TIME GUARDIAN: (Eyes glowing with temporal energy) Again, Jumper? You know I cannot allow alterations.")
    type_text("He raises his staff, ready to return you to your own time and erase your changes.")
    
    # Time jump encounters
    type_text("\nBUNNY: We need to find the right moment to convince him. Let's try different eras.")
    
    era_options = ["Medieval Japan - Samurai encounter", "Renaissance Italy - Artist encounter", "1920s America - Jazz age encounter"]
    if game_state.has_upgrade("DATABASE"):
        era_options.append("Use temporal database to find the most persuasive era")
    if game_state.has_upgrade("TELEPATHY"):
        era_options.append("Use telepathy to find which era resonates with him most")
    
    choice = make_choice("Which era do you jump to next?", era_options)
    
    if choice == 1:
        type_text("In feudal Japan, you find Kaelen as a samurai protecting the timeline.")
        type_text("He's honorable but rigid in his duty. You duel with wooden practice swords.")
        type_text("SAMURAI KAELEN: Your skill is impressive, but your purpose is misguided.")
        game_state.ml_trust += 5
        game_state.add_bunny_points(5)
    elif choice == 2:
        type_text("In Renaissance Florence, Kaelen is posing as an artist's apprentice.")
        type_text("He's more open here, fascinated by creativity and innovation.")
        type_text("APPRENTICE KAELEN: Change can bring beauty, but also chaos. The balance is delicate.")
        game_state.ml_trust += 6
        game_state.add_bunny_points(6)
    elif choice == 3:
        type_text("In 1920s Chicago, Kaelen is a jazz musician protecting speakeasies from temporal disruption.")
        type_text("The music has softened his rigid views slightly.")
        type_text("MUSICIAN KAELEN: Even I can see some changes improve the melody of time.")
        game_state.ml_trust += 7
        game_state.add_bunny_points(6)
    elif choice == 4 and game_state.has_upgrade("DATABASE"):
        type_text("BUNNY: Accessing temporal database...")
        type_text("The Renaissance era is when he's most open to new ideas!")
        type_text("You jump there, finding him unusually receptive to conversation.")
        game_state.ml_trust += 8
        game_state.add_bunny_points(7)
    elif choice == 5 and game_state.has_upgrade("TELEPATHY"):
        type_text("BUNNY: Using telepathy across time...")
        type_text("He's most vulnerable in the 1920s - the music touches something in him.")
        type_text("You find him in a jazz club, more emotional than you've ever seen him.")
        game_state.ml_trust += 9
        game_state.add_bunny_points(7)
    
    # The critical event
    type_text("\nYou finally identify the event that must be changed: an invention that will eventually cause disaster.")
    type_text("But it's one of Kaelen's personally protected events - he believes it must happen as written.")
    type_text("TIME GUARDIAN: (Anguished) That event created my order! Without it, I cease to exist!")
    
    persuasion_options = ["Show him simulations of the disaster", "Propose a alternative path that preserves his existence", "Appeal to his higher purpose"]
    if game_state.has_upgrade("TIME_DILATION"):
        persuasion_options.append("Use time dilation to show him multiple futures simultaneously")
    
    choice = make_choice("How do you convince him?", persuasion_options)
    
    if choice == 1:
        type_text("You show him simulations of the disaster that will unfold if the event isn't changed.")
        type_text("TIME GUARDIAN: (Horrified) So many lives... I never knew the full consequences.")
        game_state.ml_trust += 7
    elif choice == 2:
        type_text("You propose an alternative path that achieves the same benefits without the disaster.")
        type_text("TIME GUARDIAN: (Hopeful) You've found a third way? I didn't think it possible.")
        game_state.ml_trust += 9
    elif choice == 3:
        type_text("You appeal to his higher purpose as a protector, not just a preserver.")
        type_text("TIME GUARDIAN: (Moved) You're right. True protection sometimes requires change.")
        game_state.ml_trust += 8
    elif choice == 4 and game_state.has_upgrade("TIME_DILATION"):
        type_text("BUNNY: Using time dilation...")
        type_text("You show him multiple futures simultaneously - the disaster, the alternative, and his own creation.")
        type_text("TIME GUARDIAN: (Overwhelmed) I see... I see it all now. You're right. We must change it.")
        game_state.ml_trust += 10
        game_state.add_bunny_points(8)
    
    # Resolution
    type_text("\nTogether, you carefully change the event, creating a better timeline without disaster.")
    type_text("Kaelen doesn't disappear - his order simply forms differently, with a new purpose.")
    type_text("TIME GUARDIAN: (Transformed) You've shown me that guardianship means wisdom, not just preservation.")
    type_text("He offers to become your partner in temporal guardianship, watching the timelines together.")
    
    game_state.mission_success = True
    game_state.add_bunny_points(30)
    
    # Intimacy opportunity
    if game_state.ml_trust >= 125:
        type_text("\nAt the end of time, where all eras meet, Kaelen finds you watching the flow of history.")
        type_text("TIME GUARDIAN: In all my eternity, I've never met anyone who could change my mind. Or my heart.")
        type_text("He kisses you outside of time itself, a moment that exists in all eras simultaneously.")
        
        intimate_scene(game_state, 3)
    
    return game_state

# Update the mission functions list with all missions
mission_functions = [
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
    mission_20_time_traveler,
]