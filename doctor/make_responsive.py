import os
import glob

templates_dir = os.path.join(os.path.dirname(__file__), 'user', 'templates')

responsive_css = """
    /* Mobile Responsiveness Enhancements */
    @media (max-width: 768px) {
      body { padding: 100px 10px 30px !important; }
      .card { 
        padding: 30px 20px !important; 
        border-radius: 16px !important; 
        width: 100% !important; 
        max-width: 100% !important;
        margin: 0 !important; 
        box-sizing: border-box !important; 
      }
      .card-wide { 
        padding: 20px 15px !important; 
      }
      h2 { font-size: 20px !important; margin-bottom: 20px !important; }
      .input-box input, .input-box select, .input-box textarea { 
        font-size: 13px !important; 
        padding: 12px 14px !important; 
      }
      button { padding: 12px !important; font-size: 15px !important; }
      table { display: block !important; overflow-x: auto !important; white-space: nowrap !important; }
      table th, table td { padding: 12px 10px !important; font-size: 13px !important; }
    }
"""

count = 0
for filepath in glob.glob(os.path.join(templates_dir, '*.html')):
    filename = os.path.basename(filepath)
    if filename in ['guest_menu.html', 'admin_menu.html', 'user_menu.html', 'caretaker_menu.html', 'index.html', 'caretaker_home.html', 'user_home.html']:
        continue
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Skip if we already added it
    if "/* Mobile Responsiveness Enhancements */" in content:
        continue

    # Find the closing </style> tag and insert the responsive block right before it
    if '</style>' in content:
        content = content.replace('</style>', responsive_css + '\n  </style>')
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
            count += 1
            print(f"Added responsive styles to: {filename}")
    else:
        print(f"No </style> tag found in: {filename}")

print(f"\nTotal files updated with responsiveness: {count}")
