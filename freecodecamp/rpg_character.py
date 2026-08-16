full_dot = '✅'
empty_dot = '⬜'
try:
    def create_character(character_name, strength, intelligence, charisma):

        stats = (strength, intelligence, charisma)
        if not isinstance(character_name, str):
            return "The character name should be a string"
        elif character_name == "":
            return "The character should have a name"
        elif len(character_name) > 10:
            return "The character name is too long"
        elif " " in character_name:
            return "The character name should not contain spaces"

        for s in stats:
            if not isinstance(s, int):
                return "All stats should be integers"
            elif s < 1:
                return "All stats should be no less than 1"
            elif s > 4:
                return "All stats should be no more than 4"
    
        if sum(stats) != 7:
            return "The character should start with 7 points"

        str_dots = full_dot * strength + empty_dot * (10 - strength)
        int_dots = full_dot * intelligence + empty_dot * (10 - intelligence)
        cha_dots = full_dot * charisma + empty_dot * (10 - charisma)

        return f"{character_name}\nSTR {str_dots}\nINT {int_dots}\nCHA {cha_dots}"
    final_character = create_character("indi", 7)
    print(final_character)
except TypeError:
    print("Invalid Entry. Please enter the character name as a string and the stats as integers.")