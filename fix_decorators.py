import re

path = r'c:\web_rankup\Rankup_backend\app.py'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Pattern for the student decorators
pattern = r"@role_required\(\['Placement Student', 'Student', 'Higher Education'\]\)"
replacement = "@role_required(['Placement Student', 'Student', 'Higher Education', 'Higher Education Student'])"

new_content = re.sub(pattern, replacement, content)

# Also handle the standalone Higher Education one
pattern2 = r"@role_required\(\['Higher Education'\]\)"
replacement2 = "@role_required(['Higher Education', 'Higher Education Student'])"
new_content = re.sub(pattern2, replacement2, new_content)

with open(path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Updated decorators successfully.")
