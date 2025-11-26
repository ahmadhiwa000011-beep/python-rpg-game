import time
import random

# Player setup
name = input("Please enter your name to begin: ")
player = {
    "name": "Hero " + name,
    "health": 25,
    "attack": 10,
    "defense": 5,
    "defending": False
}

max_health = 25

# Floor monsters
floors = [
    {"name": "Goblin", "health": 10, "attack": 5, "defense": 2},
    {"name": "Spider", "health": 15, "attack": 7, "defense": 3},
    {"name": "Skeleton", "health": 20, "attack": 8, "defense": 4},
    {"name": "Orc", "health": 25, "attack": 10, "defense": 5},
    {"name": "Zombie", "health": 30, "attack": 12, "defense": 6},
    {"name": "Wolf", "health": 25, "attack": 11, "defense": 5},
    {"name": "Troll", "health": 35, "attack": 14, "defense": 7},
    {"name": "Fire Imp", "health": 30, "attack": 13, "defense": 6},
    {"name": "Stone Golem", "health": 40, "attack": 15, "defense": 10},
    {"name": "Dragon", "health": 50, "attack": 20, "defense": 15}
]

# Intro
time.sleep(1)
print(f"Welcome to the game, {player['name']}, the mechanics are simple: attack, heavy attack, and defend.")
time.sleep(5)
print(f"You are a hero stuck in a dungeon with your best friend Emma captured by monsters waiting for rescue.")
time.sleep(4)
print(f"Stats - Health: {player['health']}, Attack: {player['attack']}, Defense: {player['defense']}")
time.sleep(4)
print("You are currently in the basement of the monster's den. Your best friend is 10 floors above you, you need to save her!")
time.sleep(4)
print("Each floor gives you a chance to upgrade your gear!")

# Attack function
def attack(attacker, defender, attack_type="normal"):
    damage = 0
    if attack_type == "heavy":
        if random.random() < 0.3:  # 30% miss chance
            print(f"{attacker['name']} missed the heavy attack!")
            return
        damage = attacker['attack'] * 1.5 - defender['defense']
    elif attack_type == "defend":
        attacker['defending'] = True
        print(f"{attacker['name']} is defending this turn!")
        return
    else:
        damage = attacker['attack'] - defender['defense']

    if 'defending' in defender and defender['defending']:
        damage /= 2
        defender['defending'] = False

    damage = max(1, int(damage))
    defender['health'] -= damage
    print(f"{attacker['name']} deals {damage} damage to {defender['name']}!")

# Main game
for floor_num, monster in enumerate(floors, start=1):
    print(f"\n-- Floor {floor_num} --")
    time.sleep(1)
    print(f"You encounter a {monster['name']}! Stats: Health: {monster['health']}, Attack: {monster['attack']}, Defense: {monster['defense']}")

    while monster['health'] > 0 and player['health'] > 0:
        action = input("Choose your action: Normal Attack (a), Heavy Attack (h), Defend (d): ").lower()
        if action == "a":
            attack_type = "normal"
        elif action == "h":
            attack_type = "heavy"
        elif action == "d":
            attack_type = "defend"
        else:
            print("Invalid choice, defaulting to normal attack.")
            attack_type = "normal"

        attack(player, monster, attack_type)

        if monster['health'] <= 0:
            print(f"\nCongratulations! You defeated the {monster['name']}!")
            upgrade = input("Upgrade your gear - Health +3 (h), Attack +2 (a), Defense +1 (d): ").lower()
            if upgrade == "h":
                player['health'] += 3
            elif upgrade == "a":
                player['attack'] += 2
            elif upgrade == "d":
                player['defense'] += 1
            print(f"New stats - Health: {player['health']}, Attack: {player['attack']}, Defense: {player['defense']}")
            break

        attack(monster, player)

        if player['health'] <= 0:
            print("You died... your friend Emma just died too...")
            exit("Better luck next time!")

        print(f"Your health: {player['health']} | {monster['name']} health: {monster['health']}")
