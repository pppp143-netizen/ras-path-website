import os

replacements = {
    "RajExam Guru": "RAS Path",
    "RajExam": "RAS Path",
    "RASDwar": "RAS Path",
    "support@rajexamguru.com": "support@raspath.in",
    "admin@rajexamguru.com": "admin@raspath.in",
    "googleuser@rajexamguru.com": "googleuser@raspath.in",
    "support@rasdwar.in": "support@raspath.in",
    "https://t.me/RASDwar": "https://t.me/RASPath"
}

def process_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    new_content = content
    for old, new in replacements.items():
        if old != new:
            new_content = new_content.replace(old, new)
            
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filepath}")

for root, dirs, files in os.walk('src'):
    for file in files:
        if file.endswith(('.tsx', '.ts', '.json')):
            process_file(os.path.join(root, file))
