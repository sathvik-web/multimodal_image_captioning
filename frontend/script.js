const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const previewContainer = document.getElementById('preview-container');
const imagePreview = document.getElementById('image-preview');
const removeBtn = document.getElementById('remove-btn');
const generateBtn = document.getElementById('generate-btn');
const resultContainer = document.getElementById('result-container');
const captionText = document.getElementById('caption-text');
const loader = document.querySelector('.loader');
const btnText = document.querySelector('.btn-text');

let selectedFile = null;

// Drag & Drop
dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('drag-over');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('drag-over');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
    if (e.dataTransfer.files.length) {
        handleFile(e.dataTransfer.files[0]);
    }
});

dropZone.addEventListener('click', () => {
    fileInput.click();
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length) {
        handleFile(e.target.files[0]);
    }
});

function handleFile(file) {
    if (!file.type.startsWith('image/')) {
        alert('Please upload an image file.');
        return;
    }
    selectedFile = file;
    const reader = new FileReader();
    reader.onload = (e) => {
        imagePreview.src = e.target.result;
        previewContainer.hidden = false;
        generateBtn.disabled = false;
        resultContainer.hidden = true;
    };
    reader.readAsDataURL(file);
}

removeBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    selectedFile = null;
    fileInput.value = '';
    previewContainer.hidden = true;
    generateBtn.disabled = true;
    resultContainer.hidden = true;
});

generateBtn.addEventListener('click', async () => {
    if (!selectedFile) return;

    setLoading(true);
    resultContainer.hidden = true;

    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
        const response = await fetch('http://localhost:8000/caption', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) throw new Error('Failed to generate caption');

        const data = await response.json();
        displayCaption(data.caption);
    } catch (error) {
        console.error(error);
        alert('Error generating caption. Please try again.');
    } finally {
        setLoading(false);
    }
});

function setLoading(isLoading) {
    generateBtn.disabled = isLoading;
    if (isLoading) {
        loader.hidden = false;
        btnText.hidden = true;
    } else {
        loader.hidden = true;
        btnText.hidden = false;
    }
}

function displayCaption(text) {
    resultContainer.hidden = false;
    captionText.textContent = '';

    // Typing effect
    let i = 0;
    const speed = 30;
    function typeWriter() {
        if (i < text.length) {
            captionText.textContent += text.charAt(i);
            i++;
            setTimeout(typeWriter, speed);
        }
    }
    typeWriter();
}
