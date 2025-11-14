# Base class
class Metal:
    def properties(self):
        return "General metal properties: solid, lustrous, good conductor of heat and electricity."

# Subclass for Alkali Metals
class AlkaliMetal(Metal):
    def properties(self):
        return "Alkali Metals: soft, highly reactive, low melting points, react strongly with water."

# Subclass for Transition Metals
class TransitionMetal(Metal):
    def properties(self):
        return "Transition Metals: hard, high melting points, form colored compounds, good catalysts."

# Subclass for Noble Metals
class NobleMetal(Metal):
    def properties(self):
        return "Noble Metals: resistant to corrosion and oxidation, include gold, silver, platinum."

# Demonstrating polymorphism
def show_properties(metal_obj):
    print(metal_obj.properties())

# Create objects of different metal categories
metals = [Metal(), AlkaliMetal(), TransitionMetal(), NobleMetal()]

print("🔬 Metal Categories and Their Properties:\n")
for m in metals:
    show_properties(m)

    # Dictionary of common ions and their oxidation states
oxidation_states = {
    "Fe2+": "+2",
    "Fe3+": "+3",
    "Cu2+": "+2",
    "Na+": "+1",
    "Cl-": "-1"
}

def get_oxidation_state(ion):
    return oxidation_states.get(ion, "Unknown ion")

# Example usage
print("Oxidation state of Fe2+:", get_oxidation_state("Fe2+"))
print("Oxidation state of Fe3+:", get_oxidation_state("Fe3+"))

# Dictionary of English words and their German translations
translations = {
    "hello": "hallo",
    "goodbye": "auf wiedersehen",
    "please": "bitte",
    "thank you": "danke",
    "yes": "ja",
    "no": "nein",
    "friend": "freund",
    "love": "liebe",
    "food": "essen",
    "water": "wasser"
}

def translate_word(word):
    # Convert to lowercase to avoid case sensitivity issues
    return translations.get(word.lower(), "Translation not found")

# User input
english_word = input("Enter an English word: ")
german_word = translate_word(english_word)

print(f"The German translation of '{english_word}' is: {german_word}")