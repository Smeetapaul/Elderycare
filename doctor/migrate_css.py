import os
import glob
import re

templates_dir = os.path.join(os.path.dirname(__file__), 'user', 'templates')

excluded_files = [
    'index.html',
    'guest_menu.html',
    'admin_menu.html',
    'user_menu.html',
    'caretaker_menu.html',
    'caretaker_home.html',
    'user_home.html'
]

link_tag = '<link rel="stylesheet" href="/static/style.css">\n'

count = 0
for filepath in glob.glob(os.path.join(templates_dir, '*.html')):
    filename = os.path.basename(filepath)
    if filename in excluded_files:
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Step 1: Remove <style>...</style> including the tags
    content = re.sub(r'<style>.*?</style>', '', content, flags=re.DOTALL)
    
    # Step 2: Inject <link rel="stylesheet" href="/static/style.css"> in the <head>
    # Check if we already injected it
    if '/static/style.css' not in content:
        # Find </head> and inject right before it
        if '</head>' in content:
            content = content.replace('</head>', link_tag + '</head>')
        else:
            # If no </head>, just put it after <title> or at the top
            if '<title>' in content:
                content = re.sub(r'(</title>)', r'\1\n' + link_tag, content)
            else:
                content = link_tag + content

    # Strip out the google fonts link since it's now in style.css (@import)
    content = re.sub(r'<link href="https://fonts\.googleapis\.com/css2[^"]*" rel="stylesheet">', '', content)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
        count += 1
        print(f"Migrated styles for: {filename}")

print(f"\nTotal files successfully migrated: {count}")
