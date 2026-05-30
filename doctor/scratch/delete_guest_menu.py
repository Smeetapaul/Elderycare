
import os, re

template_dir = 'user/templates'
files = [f for f in os.listdir(template_dir) if f.endswith('.html')]

for name in files:
    path = os.path.join(template_dir, name)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if "{% include 'guest_menu.html' %}" in content:
        new_content = content.replace("{% include 'guest_menu.html' %}", "")
        # Clean up empty nav divs
        new_content = re.sub(r'<div class="nav">\s*</div>', '', new_content, flags=re.DOTALL)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f'Removed guest_menu from {name}')

menu_path = os.path.join(template_dir, 'guest_menu.html')
if os.path.exists(menu_path):
    os.remove(menu_path)
    print('Deleted guest_menu.html')
