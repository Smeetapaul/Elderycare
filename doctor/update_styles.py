import os
import glob
import re

templates_dir = os.path.join(os.path.dirname(__file__), 'user', 'templates')

new_body_style = """body {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 120px 20px 40px;
  background: url('/static/custom_bg.jpg') no-repeat center/cover fixed;
  position: relative;
}
body::before { 
  content: ''; 
  position: absolute; 
  inset: 0; 
  background: linear-gradient(135deg, rgba(15, 23, 42, 0.85) 0%, rgba(30, 58, 138, 0.75) 50%, rgba(13, 148, 136, 0.65) 100%);
  backdrop-filter: blur(5px);
  -webkit-backdrop-filter: blur(5px);
}"""

count = 0
for filepath in glob.glob(os.path.join(templates_dir, '*.html')):
    filename = os.path.basename(filepath)
    if filename in ['guest_menu.html', 'admin_menu.html', 'user_menu.html', 'caretaker_menu.html', 'index.html']:
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Regex to replace body and body::before styles
    # We will look for body { ... } and body::before { ... }
    
    # Replace body { ... }
    content = re.sub(r'body\s*\{[^}]*background:[^}]*position:\s*relative;\s*\}', new_body_style.split('body::before')[0].strip(), content, flags=re.DOTALL)
    
    # Replace body::before { ... }
    content = re.sub(r'body::before\s*\{[^}]*\}', 'body::before {\n  content: \'\';\n  position: absolute;\n  inset: 0;\n  background: linear-gradient(135deg, rgba(15, 23, 42, 0.85) 0%, rgba(30, 58, 138, 0.75) 50%, rgba(13, 148, 136, 0.65) 100%);\n  backdrop-filter: blur(5px);\n  -webkit-backdrop-filter: blur(5px);\n}', content, flags=re.DOTALL)

    # Enhance card styles
    content = re.sub(r'\.card\s*\{([^}]*background:\s*rgba\([^)]+\)[^}]*)\}', 
                     r'.card {\1\n  box-shadow: 0 25px 50px rgba(0,0,0,0.4), inset 0 0 0 1px rgba(255,255,255,0.2);\n  border: 1px solid rgba(255,255,255,0.3);\n}', content)

    # Clean up double injections if any
    content = content.replace("box-shadow: 0 15px 50px rgba(0, 0, 0, 0.5);", "")
    content = content.replace("border: 1px solid rgba(255,255,255,0.2);", "")
    content = content.replace("border: 1px solid rgba(255, 255, 255, 0.2);", "")

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
        count += 1
        print(f"Updated styles in: {filename}")

print(f"\nTotal files styled: {count}")
