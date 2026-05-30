import os

filepath = r'd:\PythonProject1\elderlycare\doctor\user\templates\index.html'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace registration.html with Django url tag
content = content.replace('href="registration.html"', 'href="{% url \'insertuserregistration\' %}"')

# Replace login.html with Django url tag
content = content.replace('href="login.html"', 'href="{% url \'logcheck\' %}"')

# Update "Register as Admin" to "Register as User"
content = content.replace('Register as Admin →', 'Register as User →')

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated links in index.html successfully.")
