import nltk
from nltk.corpus import wordnet
import json

# Ensure WordNet data is available
nltk.download('wordnet')
nltk.download('omw-1.4') # Support for open multilingual wordnet/special chars

def get_wordolio_data(input_filename):
    words_list = []
    
    # Read the file with UTF-8 to handle special characters
    with open(input_filename, 'r', encoding='utf-8') as f:
        for line in f:
            word = line.strip().lower()
            # Skip empty lines or source tags like 
            if word and not word.startswith('['):
                words_list.append(word)
    
    dict_output = {}
    defs_output = {}

    for i, word in enumerate(words_list, 1):
        # Handle WordNet lookup
        synsets = wordnet.synsets(word.replace(' ', '_'))
        
        if synsets:
            definition = synsets[0].definition()
        else:
            definition = "Definition adrift; not found in the Ledger."
            
        dict_output[i] = word
        defs_output[i] = definition

    return dict_output, defs_output

def save_to_js(data, var_name, output_filename):
    # Convert dictionary to a JSON string and wrap in JS variable syntax
    with open(output_filename, 'w', encoding='utf-8') as f:
        json_data = json.dumps(data, indent=4, ensure_ascii=False)
        f.write(f"const {var_name} = {json_data};")

# --- EXECUTION ---
# Combine your words into one list for the app
input_files = ['dict.txt', 'additions.txt']
all_words = []

# Process files
for file in input_files:
    try:
        with open(file, 'r', encoding='utf-8') as f:
            all_words.extend([line.strip() for line in f if line.strip() and not line.startswith('[')])
    except FileNotFoundError:
        print(f"Skipping {file}: File not found.")

# Deduplicate while preserving order
seen = set()
unique_words = [x for x in all_words if not (x in seen or seen.add(x))]

# Generate the dictionaries
w3_dict = {i+1: word for i, word in enumerate(unique_words)}
w3_defs = {}

print("Sailing through WordNet definitions...")
for i, word in w3_dict.items():
    # Fix common typos found in your list during lookup
    lookup_word = word.replace('cogonomen', 'cognomen').replace(' ', '_')
    syns = wordnet.synsets(lookup_word)
    w3_defs[i] = syns[0].definition() if syns else "Definition not found."

# Save to separate files
save_to_js(w3_dict, "w3_dict", "w3_dict.js")
save_to_js(w3_defs, "w3_defs", "w3_defs.js")

print("Success! 'w3_dict.js' and 'w3_defs.js' have been created.")