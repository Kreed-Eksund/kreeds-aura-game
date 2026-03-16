class Player:
    def __init__(self, name, health=100, score=0):
        self.name = name
        self.health = health
        self.score = score

    def take_damage(self, amount):
        self.health = max(0, self.health - amount)

    def add_score(self, points):
        self.score += points

    def is_alive(self):
        return self.health > 0

    def __str__(self):
        return f"Player(name={self.name}, health={self.health}, score={self.score})"
    
    def heal(self, amount):
        self.health = min(100, self.health + amount)


class PandaDoctor(Player):
    def __init__(self, name, health=100, score=0):
        super().__init__(name, health, score)
        self.patients_helped = 0

    def help_animal(self, animal):
        if animal.is_sick():
            animal.heal()
            self.patients_helped += 1
            self.add_score(10)


class Animal:
    def __init__(self, species, health=100):
        self.species = species
        self.health = health

    def is_sick(self):
        return self.health < 100

    def heal(self):
        self.health = 100

    def __str__(self):
        return f"Animal(species={self.species}, health={self.health})"


class Store:
    def __init__(self):
        self.items = {
            "Health Potion": {"cost": 10, "effect": "Restore 25 health"},
            "Energy Drink": {"cost": 15, "effect": "Restore 50 health"},
            "Magic Scroll": {"cost": 50, "effect": "Double score for next action"},
        }

    def display(self, player):
        print("\n" + "="*50)
        print("🏪 WELCOME TO THE STORE 🏪")
        print("="*50)
        print(f"Your current score (currency): {player.score}")
        print("\nAvailable items:")
        for idx, (item_name, details) in enumerate(self.items.items(), 1):
            print(f"{idx}. {item_name} - Cost: {details['cost']} | {details['effect']}")
        print("0. Exit Store")
        print("="*50)

    def purchase(self, player, item_choice):
        items_list = list(self.items.items())
        if 1 <= item_choice <= len(items_list):
            item_name, details = items_list[item_choice - 1]
            if player.score >= details["cost"]:
                player.score -= details["cost"]
                print(f"\n✓ Purchased {item_name}!")
                if "25" in details["effect"]:
                    player.heal(25)
                elif "50" in details["effect"]:
                    player.heal(50)
                return True
            else:
                print(f"\n✗ Not enough score! Need {details['cost']}, you have {player.score}")
                return False
        return False


class Zoo:
    def __init__(self):
        self.animals = [
            {"name": "Zane the Zebra", "species": "Zebra", "health": 60, "injury": "High fever"},
            {"name": "Ellie the Elephant", "species": "Elephant", "health": 50, "injury": "Broken leg"},
            {"name": "Tweety the Bird", "species": "Bird", "health": 30, "injury": "Broken wings"},
            {"name": "Leo the Lion", "species": "Lion", "health": 40, "injury": "Deep gashes from rocks"},
        ]
        self.current_animal_idx = 0

    def get_current_animal(self):
        if self.current_animal_idx < len(self.animals):
            return self.animals[self.current_animal_idx]
        return None

    def heal_current_animal(self):
        animal = self.get_current_animal()
        if animal:
            animal["health"] = 100
            self.current_animal_idx += 1
            return True
        return False

    def has_more_animals(self):
        return self.current_animal_idx < len(self.animals)

    def remaining_animals(self):
        return len(self.animals) - self.current_animal_idx


class Minigame:
    def __init__(self):
        # Word lists by character - difficulty increases with health
        self.character_words = {
            "Dr. Panda": {  # 100 health - medium difficulty
                "words": [
                    "medication", "healing", "treatment", "recovery", "diagnosis",
                    "patience", "wellness", "vitality", "remedy", "therapy",
                    "care", "relief", "strength", "energy", "health"
                ]
            },
            "Dr. Giraffe": {  # 85 health - easier difficulty (shorter words)
                "words": [
                    "heal", "cure", "help", "aide", "pain", "sick", "mend",
                    "care", "rest", "calm", "hope", "good", "kind", "warm", "safe"
                ]
            },
            "Dr. Alligator": {  # 130 health - hard difficulty (complex words)
                "words": [
                    "pharmaceutical", "physiotherapy", "rehabilitation", "pathology",
                    "immunotherapy", "cardiologist", "dermatology", "neurology",
                    "orthopedic", "anesthesiology", "gastroenterology", "endocrinology",
                    "rheumatology", "oncology", "hematology"
                ]
            }
        }

    def play_healing_game(self, player, animal):
        """Route to appropriate minigame based on animal"""
        if animal['species'] == "Lion":
            return self.play_strength_challenge(player, animal)
        elif animal['species'] == "Elephant":
            return self.play_memory_game(player, animal)
        elif animal['species'] == "Bird":
            return self.play_typing_game(player, animal)
        elif animal['species'] == "Zebra":
            return self.play_rhythm_game(player, animal)
        else:
            return self.play_typing_game(player, animal)

    def show_celebration(self, animal):
        """Display a celebration screen after completing a minigame"""
        import time
        
        celebration_messages = [
            f"🌟 Amazing! You saved {animal['name']}! 🌟",
            f"✨ Incredible work, Doctor! {animal['name']} is healthy again! ✨",
            f"🎊 You're a true healer! {animal['name']} is overjoyed! 🎊",
            f"🏆 Victory! {animal['name']} owes you their life! 🏆",
            f"💫 Fantastic job! {animal['name']} thanks you from the bottom of their heart! 💫",
        ]
        
        import random
        message = random.choice(celebration_messages)
        
        print("\n" + "🎪" * 30)
        time.sleep(0.5)
        print(message)
        time.sleep(0.5)
        print("🎪" * 30)
        print("\nThe animal glows with healing energy!")
        print(f"{animal['name']} springs back to life with full vitality!")
        print("\n" + "="*60 + "\n")
        input("Press Enter to continue to the next patient...")


    def play_typing_game(self, player, animal):
        """Tweety the Bird: Speed Typing Minigame"""
        import time
        import random
        
        # Get the word list for this character
        words = self.character_words.get(player.name, self.character_words["Dr. Panda"])["words"]
        
        print("\n" + "="*60)
        print("⚡ SPEED TYPING MINIGAME - TWEETY THE BIRD ⚡")
        print("="*60)
        print("""
              ,
             /|\\
            / | \\
              | |
             /   \\
            |     |
            |_____|
        """)
        print("="*60)
        print(f"\nPatient: {animal['name']} the {animal['species']}")
        print(f"Injury: {animal['injury']}")
        print(f"Current Health: {animal['health']}/100")
        print(f"Your Doctor Health: {player.health}/100")
        print("\n" + "="*60)
        print("Type the words as fast as possible to heal the patient!")
        print("Each correct word increases health by 10.")
        print("Each mistake or timeout decreases health by 20.")
        print("="*60)
        
        input("\nPress Enter to start...")
        
        words_typed = 0
        mistakes = 0
        time_limit = 5 + (player.health - 100) / 20  # More health (harder difficulty) = significantly more time per word
        
        while animal["health"] < 100:
            word = random.choice(words)
            print(f"\n📝 Type this word ({time_limit:.1f}s): {word}")
            print(f"   Animal Health: {animal['health']}/100")
            
            start_time = time.time()
            user_input = input("Your answer: ").strip().lower()
            elapsed_time = time.time() - start_time
            
            if user_input == word and elapsed_time <= time_limit:
                print(f"✓ Correct! ({elapsed_time:.2f}s)")
                animal["health"] = min(100, animal["health"] + 10)
                player.add_score(10)
                words_typed += 1
            else:
                if elapsed_time > time_limit:
                    print(f"✗ Too slow! (Took {elapsed_time:.2f}s, limit was {time_limit:.1f}s)")
                else:
                    print(f"✗ Wrong! The word was '{word}'")
                animal["health"] = max(0, animal["health"] - 20)
                mistakes += 1
                
                # Small chance for the animal to attack you after a mistake
                if random.random() < 0.04:  # 4% chance
                    print(f"\n⚠️ {animal['name']} is enraged and lunges at you!")
                    player.take_damage(player.health)  # Instant death
                    print(f"💀 You were defeated by {animal['name']}!")
                    return False
                
                if mistakes >= 5:
                    print(f"\n❌ You've made too many mistakes! Game Over!")
                    return False
            
            if animal["health"] <= 0:
                print(f"\n❌ Oh no! {animal['name']} fainted from the injury!")
                player.take_damage(20)
                print(f"You lost 20 health from the emotional trauma. Current health: {player.health}")
                return False
        
        print("\n" + "="*60)
        print(f"🎉 SUCCESS! {animal['name']} is fully healed!")
        print(f"Words typed: {words_typed}")
        print(f"Mistakes: {mistakes}")
        print(f"Total points earned: {words_typed * 10}")
        print("="*60)
        self.show_celebration(animal)
        return True

    def play_strength_challenge(self, player, animal):
        """Leo the Lion: Quick Math Challenge - Solve problems under pressure"""
        import random
        
        print("\n" + "="*60)
        print("🧮 QUICK MATH CHALLENGE - LEO THE LION 🧮")
        print("="*60)
        print("""
             /\\___/\\
           ( o o )
           (  =^= )
           (         )
          (   \\___/    )
         (_/         \\_)
        """)
        print("="*60)
        print(f"\nPatient: {animal['name']} the {animal['species']}")
        print(f"Injury: {animal['injury']}")
        print(f"Current Health: {animal['health']}/100")
        print(f"Your Doctor Health: {player.health}/100")
        print("\n" + "="*60)
        print("Leo is testing your intellect with quick math problems!")
        print("Solve the problems correctly and quickly to prove yourself!")
        print("Each correct answer increases health by 12.")
        print("Each wrong answer decreases health by 20.")
        print("="*60)
        
        input("\nPress Enter to start...")
        
        problems_solved = 0
        mistakes = 0
        
        while animal["health"] < 100:
            # Generate random math problem
            num1 = random.randint(5, 50)
            num2 = random.randint(2, 20)
            operation = random.choice(['+', '-', '*', '//'])
            
            if operation == '+':
                answer = num1 + num2
                problem = f"{num1} + {num2}"
            elif operation == '-':
                answer = num1 - num2
                problem = f"{num1} - {num2}"
            elif operation == '*':
                answer = num1 * num2
                problem = f"{num1} * {num2}"
            else:  # Division - ensure divisible
                answer = random.randint(2, 12)  # Answer between 2-12
                num1 = answer * num2  # Make sure num1 is divisible by num2
                problem = f"{num1} / {num2}"
            
            print(f"\n🧠 Problem: {problem} = ?")
            print(f"   Animal Health: {animal['health']}/100")
            
            try:
                user_answer = int(input("   Your answer: "))
                
                if user_answer == answer:
                    print(f"✓ Correct! Leo is impressed by your intellect!")
                    animal["health"] = min(100, animal["health"] + 12)
                    player.add_score(12)
                    problems_solved += 1
                    
                    if animal["health"] >= 100:
                        break
                else:
                    print(f"✗ Wrong! The answer was {answer}")
                    animal["health"] = max(0, animal["health"] - 20)
                    mistakes += 1
                    
                    if random.random() < 0.05:
                        print(f"\n⚠️ {animal['name']} is angered by your foolishness!")
                        player.take_damage(player.health)
                        print(f"💀 You were defeated by {animal['name']}!")
                        return False
                    
                    if mistakes >= 4:
                        print(f"\n❌ You've made too many mistakes! Game Over!")
                        return False
            except ValueError:
                print(f"✗ Invalid input! Please enter a number.")
                mistakes += 1
                if mistakes >= 4:
                    print(f"\n❌ You've made too many mistakes! Game Over!")
                    return False
            
            if animal["health"] <= 0:
                print(f"\n❌ Oh no! {animal['name']} fainted from the injury!")
                player.take_damage(20)
                print(f"You lost 20 health from the emotional trauma. Current health: {player.health}")
                return False
        
        print("\n" + "="*60)
        print(f"🎉 SUCCESS! {animal['name']} is fully healed!")
        print(f"Problems solved: {problems_solved}")
        print(f"Total points earned: {problems_solved * 12}")
        print("="*60)
        self.show_celebration(animal)
        return True

    def play_memory_game(self, player, animal):
        """Ellie the Elephant: Memory Game - Recall sequences"""
        import random
        import time
        
        print("\n" + "="*60)
        print("🧠 MEMORY CHALLENGE - ELLIE THE ELEPHANT 🧠")
        print("="*60)
        print("""
          .-''''''-.
         /  o  o    \\
        |      >      |
        |   \\_____/   |
         \\    ~W~    /
          \\____~~~__/
             |  |
             |  |
        """)
        print("="*60)
        print(f"\nPatient: {animal['name']} the {animal['species']}")
        print(f"Injury: {animal['injury']}")
        print(f"Current Health: {animal['health']}/100")
        print(f"Your Doctor Health: {player.health}/100")
        print("\n" + "="*60)
        print("Recall and reproduce the memory sequences!")
        print("Watch the pattern, then type the sequence of colors.")
        print("Each correct sequence increases health by 12.")
        print("Each mistake decreases health by 18.")
        print("="*60)
        
        input("\nPress Enter to start...")
        
        colors = ["RED", "BLUE", "GREEN", "YELLOW", "PURPLE"]
        sequence = []
        sequences_correct = 0
        mistakes = 0
        
        while animal["health"] < 100:
            # Add new color to sequence
            sequence.append(random.choice(colors))
            
            print(f"\n📝 Remember this sequence ({len(sequence)} colors):")
            for i, color in enumerate(sequence, 1):
                time.sleep(0.5)
                print(f"  {i}. {color}")
            
            print(f"\n   Animal Health: {animal['health']}/100")
            print("Type the sequence back (space-separated, e.g., 'RED BLUE GREEN'):")
            
            user_input = input("Your answer: ").strip().upper()
            user_sequence = user_input.split()
            
            if user_sequence == sequence:
                print(f"✓ Perfect memory! Ellie is impressed!")
                animal["health"] = min(100, animal["health"] + 12)
                player.add_score(12)
                sequences_correct += 1
            else:
                print(f"✗ Incorrect! The sequence was: {' '.join(sequence)}")
                animal["health"] = max(0, animal["health"] - 18)
                mistakes += 1
                sequence = []  # Reset sequence on mistake
                
                if random.random() < 0.06:
                    print(f"\n⚠️ {animal['name']} is confused and attacks!")
                    player.take_damage(player.health)
                    print(f"💀 You were defeated by {animal['name']}!")
                    return False
                
                if mistakes >= 4:
                    print(f"\n❌ You've made too many mistakes! Game Over!")
                    return False
            
            if animal["health"] <= 0:
                print(f"\n❌ Oh no! {animal['name']} fainted from the injury!")
                player.take_damage(20)
                print(f"You lost 20 health from the emotional trauma. Current health: {player.health}")
                return False
        
        print("\n" + "="*60)
        print(f"🎉 SUCCESS! {animal['name']} is fully healed!")
        print(f"Sequences recalled: {sequences_correct}")
        print(f"Total points earned: {sequences_correct * 12}")
        print("="*60)
        self.show_celebration(animal)
        return True

    def play_rhythm_game(self, player, animal):
        """Zane the Zebra: Quick Decision Game - Choose the correct answer fast"""
        import random
        
        print("\n" + "="*60)
        print("⚡ QUICK DECISION GAME - ZANE THE ZEBRA ⚡")
        print("="*60)
        print("""
            |\\ /|
            ) ^ (
           =\\   /=
             )==(
            /     \\
            |     |
           /|     |\\
          ~ | ~ ~ ~ ~
        """)
        print("="*60)
        print(f"\nPatient: {animal['name']} the {animal['species']}")
        print(f"Injury: {animal['injury']}")
        print(f"Current Health: {animal['health']}/100")
        print(f"Your Doctor Health: {player.health}/100")
        print("\n" + "="*60)
        print("Zane is testing your instincts with rapid-fire choices!")
        print("Pick the correct answer from multiple options quickly.")
        print("Each correct choice increases health by 10.")
        print("Each wrong choice decreases health by 15.")
        print("="*60)
        
        input("\nPress Enter to start...")
        
        correct_answers = 0
        mistakes = 0
        
        # Question bank with multiple choice options
        questions = [
            {"q": "What is 7 + 5?", "options": ["11", "12", "13"], "answer": "12"},
            {"q": "Which animal is fastest?", "options": ["Zebra", "Elephant", "Bird"], "answer": "Zebra"},
            {"q": "What is the capital of France?", "options": ["London", "Paris", "Berlin"], "answer": "Paris"},
            {"q": "2 * 8 = ?", "options": ["14", "16", "18"], "answer": "16"},
            {"q": "What color are zebra stripes?", "options": ["Black and White", "Brown and White", "Gray and Black"], "answer": "Black and White"},
            {"q": "Largest planet?", "options": ["Saturn", "Jupiter", "Neptune"], "answer": "Jupiter"},
            {"q": "9 - 4 = ?", "options": ["4", "5", "6"], "answer": "5"},
            {"q": "Who is the fastest land animal?", "options": ["Lion", "Cheetah", "Zebra"], "answer": "Cheetah"},
            {"q": "3 * 6 = ?", "options": ["17", "18", "19"], "answer": "18"},
            {"q": "What is 20 / 4?", "options": ["4", "5", "6"], "answer": "5"},
        ]
        
        used_questions = []
        available_questions = questions.copy()
        
        while animal["health"] < 100:
            # Reset available questions if we've used them all
            if not available_questions:
                available_questions = questions.copy()
            
            question_data = random.choice(available_questions)
            available_questions.remove(question_data)
            
            question = question_data["q"]
            options = question_data["options"]
            correct_answer = question_data["answer"]
            
            # Shuffle options
            shuffled_options = options.copy()
            random.shuffle(shuffled_options)
            
            print(f"\n🤔 Question: {question}")
            print(f"   Animal Health: {animal['health']}/100")
            for idx, option in enumerate(shuffled_options, 1):
                print(f"   {idx}. {option}")
            
            try:
                user_choice = input("   Choose (1-3): ").strip()
                
                if user_choice in ["1", "2", "3"]:
                    selected_option = shuffled_options[int(user_choice) - 1]
                    
                    if selected_option == correct_answer:
                        print(f"✓ Correct! Zane is impressed by your quick thinking!")
                        animal["health"] = min(100, animal["health"] + 10)
                        player.add_score(10)
                        correct_answers += 1
                        
                        if animal["health"] >= 100:
                            break
                    else:
                        print(f"✗ Wrong! The correct answer was '{correct_answer}'")
                        animal["health"] = max(0, animal["health"] - 15)
                        mistakes += 1
                        
                        if random.random() < 0.05:
                            print(f"\n⚠️ {animal['name']} is frustrated by your mistakes!")
                            player.take_damage(player.health)
                            print(f"💀 You were defeated by {animal['name']}!")
                            return False
                        
                        if mistakes >= 4:
                            print(f"\n❌ You've made too many mistakes! Game Over!")
                            return False
                else:
                    print(f"✗ Invalid choice! Please enter 1, 2, or 3.")
                    mistakes += 1
                    if mistakes >= 4:
                        print(f"\n❌ You've made too many mistakes! Game Over!")
                        return False
            except ValueError:
                print(f"✗ Invalid input! Please enter 1, 2, or 3.")
                mistakes += 1
                if mistakes >= 4:
                    print(f"\n❌ You've made too many mistakes! Game Over!")
                    return False
            
            if animal["health"] <= 0:
                print(f"\n❌ Oh no! {animal['name']} fainted from the injury!")
                player.take_damage(20)
                print(f"You lost 20 health from the emotional trauma. Current health: {player.health}")
                return False
        
        print("\n" + "="*60)
        print(f"🎉 SUCCESS! {animal['name']} is fully healed!")
        print(f"Correct answers: {correct_answers}")
        print(f"Total points earned: {correct_answers * 10}")
        print("="*60)
        self.show_celebration(animal)
        return True


class CharacterSelection:
    def __init__(self):
        self.characters = {
            "1": {"name": "Dr. Panda", "class": "PandaDoctor", "health": 100, "difficulty": "Advanced"},
            "2": {"name": "Dr. Giraffe", "class": "DrGiraffe", "health": 85, "difficulty": "Easy"},
            "3": {"name": "Dr. Alligator", "class": "DrAlligator", "health": 130, "difficulty": "Expert"},
        }

    def display(self):
        print("\n" + "="*50)
        print("👤 CHARACTER SELECTION 👤")
        print("="*50)
        for key, char in self.characters.items():
            print(f"{key}. {char['name']} ({char['class']}) - Difficulty: {char['difficulty']}")
        print("="*50)

    def select(self, choice):
        if choice in self.characters:
            char = self.characters[choice]
            return Player(char["name"], health=char["health"], score=10)
        return None


class Game:
    def __init__(self):
        self.player = None
        self.store = Store()
        self.character_selection = CharacterSelection()
        self.zoo = Zoo()
        self.minigame = Minigame()

    def main_menu(self):
        while True:
            print("\n" + "="*50)
            print("🎮 KREED'S AURA GAME 🎮")
            print("="*50)
            print("1. Start Game (Character Selection)")
            print("2. Go to Store")
            print("3. View Player Stats")
            print("4. Exit Game")
            print("="*50)

            choice = input("Enter your choice (1-4): ").strip()

            if choice == "1":
                self.start_game()
            elif choice == "2":
                if self.player:
                    self.visit_store()
                else:
                    print("\n✗ Please select a character first!")
            elif choice == "3":
                if self.player:
                    print(f"\n{self.player}")
                else:
                    print("\n✗ No character selected yet!")
            elif choice == "4":
                print("\nThanks for playing!")
                break
            else:
                print("\n✗ Invalid choice! Please enter 1-4.")

    def start_game(self):
        self.character_selection.display()
        choice = input("Select your character (1-3): ").strip()
        self.player = self.character_selection.select(choice)
        if self.player:
            print(f"\n✓ Welcome, {self.player.name}!")
            self.show_intro()
        else:
            print("\n✗ Invalid selection!")

    def show_intro(self):
        print("\n" + "="*60)
        print("📖 STORY INTRODUCTION 📖")
        print("="*60)
        print(f"\nDear Dr. {self.player.name},")
        print("\nYou have been summoned to the Grand Wildlife Zoo on an urgent")
        print("mission. Multiple injured animals have arrived at the zoo")
        print("gates, wounded from various incidents in the wild.")
        print("\n🦁 Injured Animals Awaiting Your Care:")
        print("  • A wounded lion with deep gashes")
        print("  • An elephant with a leg injury")
        print("  • Several birds with broken wings")
        print("  • A zebra suffering from illness")
        print("\nThe animals are in critical condition and need immediate")
        print("medical attention. You must use your skills and resources to")
        print("heal them before it's too late!")
        print("\n💡 TIP: Visit the store to purchase healing items if needed.")
        print("Your score will serve as currency for supplies.")
        print("="*60)
        input("\nPress Enter to begin your mission...")
        self.help_animals()

    def help_animals(self):
        if not self.zoo.has_more_animals():
            print("\n" + "="*60)
            print("🎉 CONGRATULATIONS! 🎉")
            print("="*60)
            print("\nYou have successfully healed all the animals in the zoo!")
            print(f"Final Score: {self.player.score}")
            print(f"Final Health: {self.player.health}")
            print("\nThe animals are now healthy and happy!")
            print("="*60)
            return

        animal = self.zoo.get_current_animal()
        print(f"\n🦁 Animals remaining to help: {self.zoo.remaining_animals()}")
        
        success = self.minigame.play_healing_game(self.player, animal)
        
        if success:
            # Reset difficulty modifiers after using them
            self.easy_words_active = False
            self.extra_time_active = False
            self.skip_pass_active = False
        
        if success:
            self.player.add_score(15)  # Reward coins for healing an animal
            print(f"\n💰 You earned 15 coins! Current coins: {self.player.score}")
            self.zoo.heal_current_animal()
            if not self.zoo.has_more_animals():
                self.help_animals()
        else:
            print(f"\nWould you like to try again with {animal['name']}? (yes/no): ")
            if input().strip().lower() in ["yes", "y"]:
                self.help_animals()



    def visit_store(self):
        while True:
            self.store.display(self.player)
            choice = input("What would you like to buy? (0 to exit): ").strip()
            
            if choice == "0":
                print("\nThanks for shopping!")
                break
            
            try:
                item_choice = int(choice)
                self.store.purchase(self.player, item_choice)
            except ValueError:
                print("\n✗ Please enter a valid number!")


if __name__ == "__main__":
    game = Game()
    game.main_menu()