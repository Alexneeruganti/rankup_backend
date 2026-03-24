import os

# Read the unified sidebar from admindashboard.html
with open('templates/admindashboard.html', 'r', encoding='utf-8') as f:
    dashboard_html = f.read()

start_marker = '<aside class="w-64 flex-shrink-0 border-r border-slate-200 dark:border-slate-800 bg-white dark:bg-background-dark flex flex-col justify-between py-6">'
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
        
    # Set the active class
    custom_sidebar = unified_sidebar.replace(
        '<a class="flex items-center gap-3 px-3 py-2.5 rounded-lg bg-primary/10 text-primary font-semibold" href="/admin/dashboard">',
        '<a class="flex items-center gap-3 px-3 py-2.5 rounded-lg text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors" href="/admin/dashboard">'
    )
    
    # Set active href to active class
    target_str = f'<a class="flex items-center gap-3 px-3 py-2.5 rounded-lg text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors" href="{active_href}">'
    replace_str = f'<a class="flex items-center gap-3 px-3 py-2.5 rounded-lg bg-primary/10 text-primary font-semibold" href="{active_href}">'
    custom_sidebar = custom_sidebar.replace(target_str, replace_str)
    
    new_content = content[:s_idx] + custom_sidebar + content[e_idx:]
    with open(f'templates/{filename}', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f"Updated {filename}")

replace_sidebar('usermanagement.html', '<aside class="w-64 border-r border-slate-200 dark:border-slate-800 bg-white dark:bg-background-dark flex flex-col">', '</aside>', '/admin/user-management')
replace_sidebar('adminnotificationpanel.html', '<aside class="w-64 flex-shrink-0 bg-white border-r border-slate-200 py-6">', '</aside>', '/admin/notifications')
replace_sidebar('adminprofile.html', '<aside class="w-64 bg-white border-r border-gray-200 flex flex-col fixed h-full z-10" data-purpose="admin-sidebar">', '</aside>', '/admin/profile')
