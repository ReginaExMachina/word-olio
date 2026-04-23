import json
import re
import os

def extract_json_from_js(filename):
    """Extracts the JSON object from a .js file formatted as 'const var = {...};'"""
    if not os.path.exists(filename):
        print(f"❌ Error: {filename} not found.")
        return None
        
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
            # Find the first '{' and the last '}'
            start = content.find('{')
            end = content.rfind('}') + 1
            if start != -1 and end != -1:
                json_str = content[start:end]
                return json.loads(json_str)
    except Exception as e:
        print(f"❌ Error parsing {filename}: {e}")
    return None

def run_audit():
    # Load the generated files
    words = extract_json_from_js('w3_dict.js')
    definitions = extract_json_from_js('w3_defs.js')

    if not words or not definitions:
        print("Audit aborted due to missing files.")
        return

    missing_report = []
    
    # Audit logic
    for key, def_text in definitions.items():
        # Check for the specific failure strings
        if "not found" in def_text.lower() or "definition adrift" in def_text.lower():
            word = words.get(key, "Unknown Index")
            missing_report.append(f"Index {key}: {word}")

    # Output to file
    output_filename = "audit_results.txt"
    with open(output_filename, "w", encoding="utf-8") as f:
        f.write("=== Word-olio Ledger Audit ===\n")
        if missing_report:
            f.write(f"Found {len(missing_report)} words without definitions:\n\n")
            for item in missing_report:
                f.write(f"{item}\n")
        else:
            f.write("Status: All words have definitions. Smooth sailing!")

    print(f"🔎 Audit complete. Results saved to: {output_filename}")

if __name__ == "__main__":
    run_audit()