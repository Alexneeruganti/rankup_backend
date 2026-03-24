import os

# Read the unified sidebar from admindashboard.html
with open('templates/admindashboard.html', 'r', encoding='utf-8') as f:
    dashboard_html = f.read()

start_marker = '<aside class="w-64 flex-shrink-0 border-r border-slate-200 dark:border-slate-800 bg-white dark:bg-background-dark flex flex-col justify-between py-6">'
end_marker = '</aside>'

start_idx = dashboard_html.find(start_marker)
end_idx = dashboard_html.find(end_marker, start_idx) + len(end_marker)

unified_sidebar = dashboard_html[start_idx:end_idx]

def generate_page(filename, active_href, title, description, icon):
    # Set the active class
    custom_sidebar = unified_sidebar.replace(
        '<a class="flex items-center gap-3 px-3 py-2.5 rounded-lg bg-primary/10 text-primary font-semibold" href="/admin/dashboard">',
        '<a class="flex items-center gap-3 px-3 py-2.5 rounded-lg text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors" href="/admin/dashboard">'
    )
    
    target_str = f'<a class="flex items-center gap-3 px-3 py-2.5 rounded-lg text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors" href="{active_href}">'
    replace_str = f'<a class="flex items-center gap-3 px-3 py-2.5 rounded-lg bg-primary/10 text-primary font-semibold" href="{active_href}">'
    custom_sidebar = custom_sidebar.replace(target_str, replace_str)
    
    html_content = f"""<!DOCTYPE html>
<html lang="en" class="light">
<head>
    <meta charset="utf-8"/>
    <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
    <title>RankUp Admin - {title}</title>
    <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet"/>
    <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet"/>
    <script id="tailwind-config">
        tailwind.config = {{
            darkMode: "class",
            theme: {{
                extend: {{
                    colors: {{
                        "primary": "#4f1dd7",
                        "background-light": "#f6f6f8",
                        "background-dark": "#151121",
                    }},
                    fontFamily: {{
                        "display": ["Inter"]
                    }},
                    borderRadius: {{"DEFAULT": "0.25rem", "lg": "0.5rem", "xl": "0.75rem", "full": "9999px"}},
                }},
            }},
        }}
    </script>
</head>
<body class="bg-background-light dark:bg-background-dark font-display text-slate-900 dark:text-slate-100 min-h-screen">
    <div class="flex h-screen overflow-hidden">
        <!-- Sidebar -->
        {custom_sidebar}

        <!-- Main Content -->
        <main class="flex-1 overflow-y-auto bg-background-light dark:bg-background-dark p-8 w-full max-w-7xl mx-auto">
            <header class="mb-8">
                <div class="flex items-center gap-4">
                    <div class="w-12 h-12 rounded-xl bg-primary/10 flex items-center justify-center text-primary">
                        <span class="material-symbols-outlined text-3xl">{icon}</span>
                    </div>
                    <div>
                        <h2 class="text-3xl font-black tracking-tight text-slate-900 dark:text-white uppercase">{title}</h2>
                        <p class="text-slate-500 dark:text-slate-400 mt-1 font-medium">{description}</p>
                    </div>
                </div>
            </header>
            
            <div class="bg-white dark:bg-slate-900 rounded-2xl p-8 border border-slate-200 dark:border-slate-800 shadow-sm flex flex-col items-center justify-center min-h-[400px] text-center">
                <div class="w-20 h-20 bg-slate-100 dark:bg-slate-800 rounded-full flex items-center justify-center text-slate-400 mb-6">
                    <span class="material-symbols-outlined text-4xl">construction</span>
                </div>
                <h3 class="text-xl font-bold text-slate-900 dark:text-white mb-2">Module Under Development</h3>
                <p class="text-slate-500 max-w-md">The {title} module has been successfully connected to the backend. Content and data integrations are pending deployment.</p>
                <button onclick="window.history.back()" class="mt-8 px-6 py-2.5 bg-primary text-white font-bold rounded-xl shadow-md hover:shadow-lg transition-all text-sm">
                    Return to Previous
                </button>
            </div>
        </main>
    </div>
    <script>
        function logout() {{
            window.location.href = '/logout';
        }}
    </script>
</body>
</html>"""
    
    with open(f'templates/{filename}', 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"Generated {filename}")

pages_to_generate = [
    ('admincontent.html', '/admin/content-hub', 'Content Hub', 'Manage all learning resources and study materials.', 'library_books'),
    ('admintest.html', '/admin/test-portal', 'Test Portal', 'Deploy mock exams, coding assessments and evaluate results.', 'school'),
    ('adminrankings.html', '/admin/rankings', 'Rankings', 'Comprehensive platform-wide leaderboard viewer.', 'trophy'),
    ('adminconfig.html', '/admin/config', 'System Configuration', 'Adjust global platform settings and feature flags.', 'settings'),
    ('adminprofile.html', '/admin/profile', 'Admin Profile', 'Manage your administrative account and security preferences.', 'account_circle')
]

for page in pages_to_generate:
    generate_page(*page)
