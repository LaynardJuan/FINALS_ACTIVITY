const modal = document.getElementById('uploadModal');
const openButton = document.getElementById('openUpload');
const closeButton = document.getElementById('closeModal');
const input = document.getElementById('imageInput');
const preview = document.getElementById('preview');
const saveButton = document.getElementById('saveButton');

const postModal = document.getElementById('postModal');
const openPostButton = document.getElementById('openPostModal');
const closePostButton = document.getElementById('closePostModal');
const postContent = document.getElementById('postContent');
const publishButton = document.getElementById('publishButton');

const editProfileModal = document.getElementById('editProfileModal');
const openEditProfileButton = document.getElementById('openEditProfileButton');
const openCoverButton = document.getElementById('openEditProfile');
const closeEditProfileButton = document.getElementById('closeEditProfile');
const coverPhotoInput = document.getElementById('coverPhotoInput');
const coverPreview = document.getElementById('coverPreview');

function openModal() {
    modal.classList.add('open');
    modal.setAttribute('aria-hidden', 'false');
}

function closeModal() {
    modal.classList.remove('open');
    modal.setAttribute('aria-hidden', 'true');
}

openButton.addEventListener('click', openModal);
closeButton.addEventListener('click', closeModal);
document.querySelectorAll('[data-close]').forEach(element => element.addEventListener('click', closeModal));

document.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
        closeModal();
        closePostModal();
        closeEditProfileModal();
    }
});

input.addEventListener('change', () => {
    const file = input.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = event => {
        preview.innerHTML = `<img src="${event.target.result}" alt="Profile picture preview">`;
        saveButton.disabled = false;
    };
    reader.readAsDataURL(file);
});

setTimeout(() => {
    document.querySelectorAll('.toast').forEach(toast => toast.remove());
}, 3500);

function openPostModal() {
    postModal.classList.add('open');
    postModal.setAttribute('aria-hidden', 'false');
    postContent.focus();
}

function closePostModal() {
    postModal.classList.remove('open');
    postModal.setAttribute('aria-hidden', 'true');
}

openPostButton.addEventListener('click', openPostModal);
closePostButton.addEventListener('click', closePostModal);
document.querySelectorAll('[data-close-post]').forEach(element => element.addEventListener('click', closePostModal));

postContent.addEventListener('input', () => {
    publishButton.disabled = postContent.value.trim().length === 0;
});

function openEditProfileModal() {
    editProfileModal.classList.add('open');
    editProfileModal.setAttribute('aria-hidden', 'false');
}

function closeEditProfileModal() {
    editProfileModal.classList.remove('open');
    editProfileModal.setAttribute('aria-hidden', 'true');
}

openEditProfileButton.addEventListener('click', openEditProfileModal);
openCoverButton.addEventListener('click', openEditProfileModal);
closeEditProfileButton.addEventListener('click', closeEditProfileModal);
document.querySelectorAll('[data-close-edit]').forEach(element => element.addEventListener('click', closeEditProfileModal));

coverPhotoInput.addEventListener('change', () => {
    const file = coverPhotoInput.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = event => {
        coverPreview.innerHTML = `<img src="${event.target.result}" alt="Cover preview">`;
    };
    reader.readAsDataURL(file);
});
