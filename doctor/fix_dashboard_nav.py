import os
import re

files = {
    'caretaker_home.html': "{% include 'caretaker_menu.html' %}",
    'user_home.html': "{% include 'user_menu.html' %}"
}

templates_dir = os.path.join(os.path.dirname(__file__), 'user', 'templates')

for filename, include_tag in files.items():
    filepath = os.path.join(templates_dir, filename)
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace the guest nav with the correct menu include
    new_content = re.sub(
        r'<nav id="main-nav">.*?</nav>',
        include_tag,
        content,
        flags=re.DOTALL
    )

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print(f"Updated {filename} with {include_tag}")
