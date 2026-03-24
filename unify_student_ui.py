import os
import re

# Source file for the master UI
SOURCE_FILE = 'templates/studentdash.html'

# Target files to unify
TARGET_FILES = [
    'studentacademic.html',
    'studentactvity.html',
    'studentcompany.html',
    'studentprofile.html',
    'studentprofile.html',
    'studenttechnical.html',
    'compiler.html',
    'codingdrill.html',
    'rankings.html',
    'findfaculty.html',
    'communication.html',
    'resources.html',
    'resumecreate.html'
]

# Mapping of file to active sidebar link
HREF_MAP = {
    'studentdash.html': '/student/dashboard',
    'studentacademic.html': '/student/academic',
    'studentactvity.html': '/student/activity',
    'studentcompany.html': '/student/company',
    'studentprofile.html': '/student/profile',
    'studenttechnical.html': '/student/technical',
    'compiler.html': '/student/compiler',
    'codingdrill.html': '/student/compiler',
    'rankings.html': '/student/leaderboard',
    'findfaculty.html': '/student/find-faculty',
    'communication.html': '/student/communication',
    'resources.html': '/student/resources',
    'resumecreate.html': '/student/resume'
}

def extract_full_aside(content):
    start_match = re.search(r'<aside[^>]*>', content, re.IGNORECASE)
    if not start_match: return None
    start_idx = start_match.start()
    
    # Simple stack-based tag matching for aside
    depth = 0
    curr = start_idx
    while curr < len(content):
        if content[curr:curr+6].lower() == '<aside':
            depth += 1
            curr += 6
        elif content[curr:curr+8].lower() == '</aside>':
            depth -= 1
            curr += 8
            if depth == 0:
                return content[start_idx:curr]
        else:
            curr += 1
    return None

def main():
    if not os.path.exists(SOURCE_FILE):
        print(f"Source file {SOURCE_FILE} not found.")
        return

    with open(SOURCE_FILE, 'r', encoding='utf-8') as f:
        source_content = f.read()

    # Extract standard head elements
    head_start = source_content.find('<head>') + 6
    head_end = source_content.find('</head>')
    source_head = source_content[head_start:head_end]
    
    font_pattern = re.compile(r'<link [^>]*fonts\.googleapis\.com[^>]*>', re.IGNORECASE)
    source_fonts = '\n'.join(font_pattern.findall(source_head))
    
    tw_start = source_head.find('<script id="tailwind-config">')
    tw_end = source_head.find('</script>', tw_start) + 9
    source_tw = source_head[tw_start:tw_end]

    # Extract standard sidebar
    source_sidebar = extract_full_aside(source_content)

    for filename in TARGET_FILES:
        filepath = os.path.join('templates', filename)
        if not os.path.exists(filepath): continue

        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # 1. Update Head
        content = font_pattern.sub('', content)
        if 'Inter:wght@100..900' not in content:
            content = content.replace('</head>', source_fonts + '\n</head>')
        
        if '<script id="tailwind-config">' in content:
            old_tw_start = content.find('<script id="tailwind-config">')
            old_tw_end = content.find('</script>', old_tw_start) + 9
            content = content[:old_tw_start] + source_tw + content[old_tw_end:]
        else:
            content = content.replace('</head>', source_tw + '\n</head>')

        # 2. Update Sidebar
        old_sidebar = extract_full_aside(content)
        if old_sidebar:
            active_href = HREF_MAP.get(filename, '/student/dashboard')
            
            # Use a more reliable way to set active class
            # First reset all to inactive
            inactive_classes = 'text-slate-500 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 transition-all font-medium'
            active_classes = 'bg-primary/10 text-primary font-bold shadow-sm transition-all'
            
            # Reset all links to inactive in the source sidebar copy
            temp_sidebar = source_sidebar.replace(active_classes, inactive_classes)
            
            # Inject active class into the correct link
            # We look for <a ... href="ACTIVE_HREF"> and swap its classes
            link_search = f'href="{active_href}"'
            if link_search in temp_sidebar:
                # Find the start of this <a> tag
                link_pos = temp_sidebar.find(link_search)
                tag_start = temp_sidebar.rfind('<a ', 0, link_pos)
                if tag_start != -1:
                    tag_end = temp_sidebar.find('>', tag_start)
                    a_tag = temp_sidebar[tag_start:tag_end+1]
                    new_a_tag = a_tag.replace(inactive_classes, active_classes)
                    temp_sidebar = temp_sidebar[:tag_start] + new_a_tag + temp_sidebar[tag_end+1:]

            content = content.replace(old_sidebar, temp_sidebar)

        # 3. Body class
        body_match = re.search(r'<body[^>]*>', content, re.IGNORECASE)
        if body_match:
            body_tag = body_match.group(0)
            if 'font-display' not in body_tag:
                if 'class="' in body_tag:
                    new_body_tag = body_tag.replace('class="', 'class="font-display ')
                else:
                    new_body_tag = body_tag.replace('<body', '<body class="font-display"')
                content = content.replace(body_tag, new_body_tag)

        # Final cleanup and Contrast Fixes
        content = content.replace('logout Logout', 'Logout')
        
        # FIX: Header contrast (change invisible purple-on-purple to white)
        content = content.replace('text-primary/20 bg-white/20', 'text-white/90 bg-white/20')
        
        # FIX: Low contrast icons (chevron_right in dashboard etc)
        content = content.replace('text-slate-300', 'text-slate-400')
        
        # FIX: Buttons that blend into white cards
        # If a button is bg-white on a white card, make it bg-slate-50 or give it a better border
        content = content.replace('bg-white text-primary border border-slate-200', 'bg-slate-50 text-primary border border-slate-200')

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filename}")

if __name__ == "__main__":
    main()

if __name__ == "__main__":
    main()
