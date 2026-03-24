import os

# Read the unified sidebar from studentdash.html
with open('templates/studentdash.html', 'r', encoding='utf-8') as f:
    dashboard_html = f.read()

start_marker = '<aside class="w-64 bg-white dark:bg-slate-900 border-r border-slate-200 dark:border-slate-800 hidden lg:flex flex-col">'
end_marker = '</aside>'

start_idx = dashboard_html.find(start_marker)
end_idx = dashboard_html.find(end_marker, start_idx) + len(end_marker)

unified_sidebar = dashboard_html[start_idx:end_idx]

def replace_sidebar(filename, old_start_marker, old_end_marker, active_href):
    with open(f'templates/{filename}', 'r', encoding='utf-8') as f:
        content = f.read()
    
    s_idx = content.find(old_start_marker)
    e_idx = content.find(old_end_marker, s_idx) + len(old_end_marker)
    
    if s_idx == -1 or e_idx == -1:
        print(f"Markers not found in {filename}")
        return
        
    # Set the active class on the target URL
    # Replace the Dashboard active link with inactive link
    custom_sidebar = unified_sidebar.replace(
        '<a class="flex items-center gap-3 px-3 py-2.5 rounded-xl bg-primary/10 text-primary font-bold shadow-sm transition-all" href="/student/dashboard">',
        '<a class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-slate-500 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 transition-all font-medium" href="/student/dashboard">'
    )
    
    # Set the target link to active class
    target_str = f'<a class="flex items-center gap-3 px-3 py-2.5 rounded-xl text-slate-500 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 transition-all font-medium" href="{active_href}">'
    replace_str = f'<a class="flex items-center gap-3 px-3 py-2.5 rounded-xl bg-primary/10 text-primary font-bold shadow-sm transition-all" href="{active_href}">'
    custom_sidebar = custom_sidebar.replace(target_str, replace_str)
    
    new_content = content[:s_idx] + custom_sidebar + content[e_idx:]
    with open(f'templates/{filename}', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f"Updated {filename}")

replace_sidebar('studentcompany.html', '<aside class="w-72 bg-white border-r border-slate-200 flex flex-col flex-shrink-0">', '</aside>', '/student/company')
replace_sidebar('studenttechnical.html', '<aside class="w-72 bg-white border-r border-slate-200 flex flex-col flex-shrink-0">', '</aside>', '/student/technical')
