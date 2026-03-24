import re

with open(r'c:\web_rankup\Rankup_backend\templates\facultydashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the img container
old_img_block = '''<div class="relative">
<div id="headerProfilePic" class="w-20 h-20 rounded-full bg-slate-200 bg-cover bg-center border-4 border-primary/10" data-alt="Professional portrait of a male faculty member"></div>
<div class="absolute bottom-0 right-0 bg-green-500 w-5 h-5 rounded-full border-2 border-white dark:border-slate-900"></div>
</div>'''

new_img_block = '''<div class="relative group cursor-pointer" onclick="document.getElementById('profilePicInput').click()">
<div id="headerProfilePic" class="w-20 h-20 rounded-full bg-slate-200 bg-cover bg-center border-4 border-primary/10 transition-opacity group-hover:opacity-75" data-alt="Professional portrait of a male faculty member"></div>
<div class="absolute inset-0 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity bg-black/40 rounded-full">
    <span class="material-symbols-outlined text-white text-xl drop-shadow-md">photo_camera</span>
</div>
<div class="absolute bottom-0 right-0 bg-green-500 w-5 h-5 rounded-full border-2 border-white dark:border-slate-900 z-10"></div>
<input type="file" id="profilePicInput" accept="image/*" class="hidden" onchange="handleProfilePicUpload(event)" />
</div>'''

content = content.replace(old_img_block, new_img_block)


# add sweetalert
if '<script src="https://cdn.jsdelivr.net/npm/sweetalert2@11"></script>' not in content:
    content = content.replace('</body>', '<script src="https://cdn.jsdelivr.net/npm/sweetalert2@11"></script>\n</body>')

uploader_script = '''<script>
    function handleProfilePicUpload(event) {
        const file = event.target.files[0];
        if (!file) return;

        const reader = new FileReader();
        reader.onload = function(e) {
            const base64Image = e.target.result;
            
            Swal.fire({
                title: 'Uploading...',
                text: 'Please wait while your profile picture is updated.',
                allowOutsideClick: false,
                didOpen: () => {
                    Swal.showLoading();
                }
            });

            fetch('/api/upload-profile-pic', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ profile_pic: base64Image })
            })
            .then(response => response.json())
            .then(data => {
                if (data.message === "Profile picture updated successfully!") {
                    document.getElementById('headerProfilePic').style.backgroundImage = `url('${base64Image}')`;
                    Swal.fire('Success!', 'Profile picture updated successfully.', 'success');
                } else {
                    Swal.fire('Error', data.message || 'Failed to update profile picture.', 'error');
                }
            })
            .catch(error => {
                console.error("Error updating profile picture:", error);
                Swal.fire('Error', 'An error occurred while uploading.', 'error');
            });
        };
        reader.readAsDataURL(file);
    }
</script>
</body>'''

content = content.replace('</body>', uploader_script)

with open(r'c:\web_rankup\Rankup_backend\templates\facultydashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done faculty")
