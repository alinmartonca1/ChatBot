import spacy
import json
import random

# We need the English language model to understand text.
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Oops! I can't find the English language model. Please run this command to get it: python -m spacy download en_core_web_sm")
    exit()

# Take the list of questions and answers from a JSON file.
with open('intents.json', 'r', encoding='utf-8') as file:
    intents = json.load(file)


def preprocess_text(text):
    """
    This function cleans up the user's message.
    It makes everything lowercase and finds the root word ( "running" becomes "run").
    """
    doc = nlp(text.lower())
    # We only care about the root words, not punctuation or spaces.
    return [token.lemma_ for token in doc if not token.is_punct and not token.is_space]


def find_intent(user_input):

    processed_input = preprocess_text(user_input)
    best_match_score = 0
    best_match_tag = "unknown"

    for intent in intents['intents']:
        if "patterns" in intent:
            for pattern in intent['patterns']:
                processed_pattern = preprocess_text(pattern)

                #  Count how many words match between your message and this pattern.
                match_score = len(set(processed_input) & set(processed_pattern))

                # If this pattern is a better match than the last one, remember it.
                if match_score > best_match_score:
                    best_match_score = match_score
                    best_match_tag = intent['tag']

    return best_match_tag


def get_response(user_input):

    intent_tag = find_intent(user_input)

    #  Look through the answers and find the right one for this category.
    for intent in intents['intents']:
        if intent['tag'] == intent_tag:
            return random.choice(intent['responses'])


    return "I'm sorry, I don't get that. Could you try saying it a different way?"


