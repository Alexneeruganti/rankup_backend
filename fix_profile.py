import re

with open(r'c:\web_rankup\Rankup_backend\templates\adminprofile.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the massive base64 image src
new_content = re.sub(
    r'src="data:image/[a-zA-Z0-9;+/,=]+"',
    r'id="profilePic" src=""',
    content
)

# Replace the specific tailwind config to merge primary colors and fonts
head_addition = '''<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
    tailwind.config = {
      darkMode: "class",
      theme: {
        extend: {
          colors: {
            primary: "#4f1dd7",
            "background-light": "#f6f6f8",
            "background-dark": "#151121",
            brand: {
              blue: '#1e40af',
              lightBlue: '#eff6ff',
              green: '#10b981',
              dark: '#1e293b'
            }
          },
          fontFamily: {
             "display": ["Inter"],
             sans: ['Inter', 'sans-serif'],
          },
          borderRadius: {"DEFAULT": "0.25rem", "lg": "0.5rem", "xl": "0.75rem", "full": "9999px"}
        }
      }
    }
  </script>'''

new_content = re.sub(
    r'<script>\s*tailwind\.config.*?<\/script>',
    head_addition,
    new_content,
    flags=re.DOTALL | re.IGNORECASE
)

# Update DOMContentLoaded to also populate the profilePic
new_content = new_content.replace(
    '''let picUrl = data.profile_pic;''',
    '''let picUrl = data.profile_pic;
                document.getElementById('adminNameDisplay').textContent = data.name;
                document.getElementById('adminEmailDisplay').textContent = data.email;
                if(document.getElementById('profilePic') && picUrl) {
                    let actualPic = picUrl;
                    if (!actualPic.startsWith('http')) {
                        actualPic = '/static/uploads/' + actualPic;
                    }
                    document.getElementById('profilePic').src = actualPic;
                } else if(document.getElementById('profilePic')) {
                    document.getElementById('profilePic').src = 'https://ui-avatars.com/api/?name=' + encodeURIComponent(data.name) + '&background=random';
                }'''
)

new_content = new_content.replace(
    '''<h2 class="text-3xl font-bold text-gray-900 mb-1">Alex Admin</h2>
<p class="text-brand-blue font-medium mb-4 flex items-center gap-2">
<svg class="w-5 h-5" fill="none" stroke="currentColor" viewbox="0 0 24 24"><path d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path></svg>
              System Administrator
            </p>
<div class="flex items-center gap-6 text-sm text-gray-500">
<div class="flex items-center gap-2">
<svg class="w-4 h-4" fill="none" stroke="currentColor" viewbox="0 0 24 24"><path d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path></svg>
                alex.admin@rankup.edu
              </div>''',
    '''<h2 id="adminNameDisplay" class="text-3xl font-bold text-gray-900 mb-1">Loading...</h2>
<p class="text-brand-blue font-medium mb-4 flex items-center gap-2">
<svg class="w-5 h-5" fill="none" stroke="currentColor" viewbox="0 0 24 24"><path d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path></svg>
              System Administrator
            </p>
<div class="flex items-center gap-6 text-sm text-gray-500">
<div class="flex items-center gap-2">
<svg class="w-4 h-4" fill="none" stroke="currentColor" viewbox="0 0 24 24"><path d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path></svg>
                <span id="adminEmailDisplay">loading@rankup.edu</span>
              </div>'''
)

with open(r'c:\web_rankup\Rankup_backend\templates\adminprofile.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Done")
