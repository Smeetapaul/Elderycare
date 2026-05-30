import os
import urllib.parse

# Construct the SVG Data URI properly
svg = """<svg viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
    <defs>
        <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#e9f5f5" />
            <stop offset="100%" stop-color="#f7f3ee" />
        </linearGradient>
    </defs>
    <rect width="1440" height="900" fill="url(#bgGrad)" />
    <!-- subtle grid lines -->
    <g stroke="rgba(13,115,119,0.06)" stroke-width="1">
        <line x1="0" y1="150" x2="1440" y2="150" />
        <line x1="0" y1="300" x2="1440" y2="300" />
        <line x1="0" y1="450" x2="1440" y2="450" />
        <line x1="0" y1="600" x2="1440" y2="600" />
        <line x1="0" y1="750" x2="1440" y2="750" />
        <line x1="240" y1="0" x2="240" y2="900" />
        <line x1="480" y1="0" x2="480" y2="900" />
        <line x1="720" y1="0" x2="720" y2="900" />
        <line x1="960" y1="0" x2="960" y2="900" />
        <line x1="1200" y1="0" x2="1200" y2="900" />
    </g>
    <!-- ECG / heartbeat line -->
    <polyline
        points="0,580 120,580 160,580 180,500 210,660 240,540 270,580 400,580 440,580 460,520 490,640 520,560 550,580 700,580 1440,580"
        fill="none" stroke="rgba(13,115,119,0.10)" stroke-width="2.5" />
    <!-- Decorative circles -->
    <circle cx="1320" cy="120" r="180" fill="none" stroke="rgba(13,115,119,0.07)" stroke-width="1.5" />
    <circle cx="1320" cy="120" r="120" fill="none" stroke="rgba(13,115,119,0.05)" stroke-width="1" />
    <circle cx="80" cy="780" r="150" fill="none" stroke="rgba(200,150,62,0.08)" stroke-width="1.5" />
    <!-- Plus/cross icons -->
    <g fill="rgba(13,115,119,0.08)">
        <rect x="1060" y="200" width="4" height="20" rx="2" />
        <rect x="1054" y="206" width="16" height="4" rx="2" />
        <rect x="280" y="120" width="4" height="20" rx="2" />
        <rect x="274" y="126" width="16" height="4" rx="2" />
        <rect x="1350" y="400" width="4" height="20" rx="2" />
        <rect x="1344" y="406" width="16" height="4" rx="2" />
        <rect x="100" y="380" width="4" height="20" rx="2" />
        <rect x="94" y="386" width="16" height="4" rx="2" />
    </g>
</svg>"""

# URL-encode the SVG (replaces # with %23 etc.)
svg_encoded = urllib.parse.quote(svg)

css_content = f"""@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500;600&display=swap');

:root {{
    --teal: #0d7377;
    --teal-light: #14a085;
    --teal-pale: #e6f4f4;
    --gold: #c8963e;
    --gold-light: #e6b86a;
    --cream: #faf8f5;
    --ink: #1a2535;
    --ink-soft: #4a5568;
    --border: rgba(13, 115, 119, 0.18);
    --white: #ffffff;
    --error: #c0392b;
    --radius: 14px;
}}

* {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: 'DM Sans', sans-serif;
}}

body {{
    min-height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 120px 24px 60px;
    background-color: var(--cream);
    background-image: url('data:image/svg+xml;utf8,{svg_encoded}');
    background-size: cover;
    background-attachment: fixed;
    background-position: center;
    position: relative;
    overflow-x: hidden;
}}

/* Cards (matches .reg-panel-right styling from reg1.html) */
.card {{
    position: relative;
    width: 100%;
    max-width: 500px;
    padding: 48px 44px;
    border-radius: 24px;
    background: #fff;
    box-shadow: 0 20px 60px rgba(13, 115, 119, 0.12), 0 4px 16px rgba(0, 0, 0, 0.06);
    border: 1px solid var(--border);
    text-align: left;
    z-index: 1;
    color: var(--ink);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}}

.card-wide {{
    max-width: 1100px;
}}

h2 {{
    font-family: 'DM Serif Display', serif;
    font-size: 26px;
    color: var(--ink);
    letter-spacing: -0.4px;
    margin-bottom: 24px;
}}

/* Input elements */
.input-box {{
    margin-bottom: 16px;
    text-align: left;
}}

.input-box label {{
    display: block;
    font-size: 12px;
    font-weight: 600;
    color: var(--ink-soft);
    margin-bottom: 6px;
    letter-spacing: 0.2px;
}}

.input-box input,
.input-box select,
.input-box textarea {{
    width: 100%;
    padding: 11px 14px;
    border: 1.5px solid #dde3ea;
    border-radius: var(--radius);
    font-family: 'DM Sans', sans-serif;
    font-size: 14px;
    color: var(--ink);
    background: #fff;
    outline: none;
    transition: border-color 0.2s, box-shadow 0.2s;
    -webkit-appearance: none;
    appearance: none;
}}

.input-box input::placeholder,
.input-box textarea::placeholder {{
    color: #b0bec5;
}}

.input-box input:focus,
.input-box select:focus,
.input-box textarea:focus {{
    border-color: var(--teal);
    box-shadow: 0 0 0 3px rgba(13, 115, 119, 0.08);
}}

/* Buttons */
button {{
    display: block;
    width: 100%;
    padding: 14px;
    background: linear-gradient(135deg, var(--teal) 0%, var(--teal-light) 100%);
    color: #fff;
    border: none;
    border-radius: var(--radius);
    font-family: 'DM Sans', sans-serif;
    font-size: 15px;
    font-weight: 600;
    cursor: pointer;
    transition: transform 0.2s, box-shadow 0.2s;
    letter-spacing: 0.2px;
    margin-top: 24px;
}}

button:hover {{
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(13, 115, 119, 0.3);
}}

button:active {{
    transform: translateY(0);
}}

/* Tables */
table {{
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    background: #fff;
    border-radius: 16px;
    overflow: hidden;
    margin-top: 20px;
    border: 1px solid var(--border);
}}

th, td {{
    padding: 16px;
    text-align: left;
    border-bottom: 1px solid #dde3ea;
    color: var(--ink-soft);
    font-size: 14px;
}}

th {{
    background: var(--teal-pale);
    color: var(--teal);
    text-transform: uppercase;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 1.2px;
}}

tr:last-child td {{
    border-bottom: none;
}}

tr:hover {{
    background: #fdfdfd;
}}

td a {{
    color: var(--teal);
    text-decoration: none;
    font-weight: 600;
    transition: color 0.2s ease;
}}

td a:hover {{
    color: var(--teal-light);
    text-decoration: underline;
}}

/* Links and Extras */
a {{
    color: var(--teal);
    text-decoration: none;
}}

a:hover {{
    text-decoration: underline;
}}

/* Mobile Responsiveness Enhancements */
@media (max-width: 768px) {{
    body {{
        padding: 100px 16px 30px !important;
    }}
    .card {{
        padding: 32px 24px !important;
        border-radius: 20px !important;
    }}
    .card-wide {{
        padding: 24px 16px !important;
    }}
    h2 {{
        font-size: 22px !important;
        margin-bottom: 16px !important;
    }}
    table {{
        display: block !important;
        overflow-x: auto !important;
        white-space: nowrap !important;
    }}
}}
"""

output_path = r'd:\PythonProject1\elderlycare\doctor\static\style.css'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(css_content)

print("Updated style.css with reg1.html aesthetic!")
