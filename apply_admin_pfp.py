import re

with open(r'c:\web_rankup\Rankup_backend\templates\adminprofile.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the img tag with a clickable container 
old_img_block = '''<div class="relative">
<img alt="Alex Admin" class="w-32 h-32 rounded-2xl border-4 border-white object-cover shadow-lg" id="profilePic" src=""/>
<div class="absolute bottom-2 right-2 w-4 h-4 bg-green-500 border-2 border-white rounded-full"></div>
</div>'''

new_img_block = '''<div class="relative group cursor-pointer" onclick="document.getElementById('profilePicInput').click()">
<img alt="Admin Avatar" class="w-32 h-32 rounded-2xl border-4 border-white object-cover shadow-lg bg-white" id="profilePic" src=""/>
<div class="absolute inset-0 bg-black/40 rounded-2xl opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center">
    <svg class="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 9a2 2 0 012-2h.93a2 2 0 001.664-.89l.812-1.22A2 2 0 0110.07 4h3.86a2 2 0 011.664.89l.812 1.22A2 2 0 0018.07 7H19a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V9z"></path><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 13a3 3 0 11-6 0 3 3 0 016 0z"></path></svg>
</div>
<div class="absolute bottom-2 right-2 w-4 h-4 bg-green-500 border-2 border-white rounded-full"></div>
<input type="file" id="profilePicInput" class="hidden" accept="image/*" onchange="handleProfilePicUpload(event)">
</div>'''

content = content.replace(old_img_block, new_img_block)

uploader_script = '''<script>
    function handleProfilePicUpload(event) {
        const file = event.target.files[0];
        if (!file) return;

        const reader = new FileReader();
        reader.onload = function(e) {
            const base64Image = e.target.result;
            
            // Show loading state using SweetAlert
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
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ profile_pic: base64Image })
            })
            .then(response => response.json())
            .then(data => {
                if (data.message === "Profile picture updated successfully!") {
                    // Update the image source locally
                    document.getElementById('profilePic').src = base64Image;
                    // Also update the sidebar header image
                    if(document.getElementById('headerProfilePic')) {
                         document.getElementById('headerProfilePic').style.backgroundImage = `url('${base64Image}')`;
                    }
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

with open(r'c:\web_rankup\Rankup_backend\templates\adminprofile.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done admin")
