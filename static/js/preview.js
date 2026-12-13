const fileInput = document.getElementById("leaf_image");
const previewContainer = document.getElementById("preview-container");
const imagePreview = document.getElementById("image-preview");
const uploadForm = document.querySelector('form[action="/predict"]');

if (fileInput && previewContainer && imagePreview) {
    fileInput.addEventListener("change", function () {
        const file = this.files[0];

        if (!file) {
            previewContainer.style.display = "none";
            imagePreview.src = "";
            return;
        }

        if (!file.type.startsWith("image/")) {
            alert("Please select a valid image file.");
            this.value = "";
            previewContainer.style.display = "none";
            imagePreview.src = "";
            return;
        }

        imagePreview.src = URL.createObjectURL(file);
        previewContainer.style.display = "block";
    });
}



if (uploadForm) {
    uploadForm.addEventListener("submit", function (event) {
        const fileInput = document.getElementById("leaf_image");

        if (!fileInput || !fileInput.files.length) {
            event.preventDefault();
            const uploadMessage = document.getElementById("upload-message");
            if (uploadMessage) {
                uploadMessage.textContent ="Please select a crop leaf image before analyzing.";
            }
            return;
        }
        const analyzeButton = uploadForm.querySelector(
            'button[type="submit"]'
        );

        if (analyzeButton) {
            analyzeButton.disabled = true;
            analyzeButton.textContent = "Analyzing leaf...";
        }
    });
}

const uploadBox = document.querySelector(".upload-box");
const leafInput = document.querySelector("#leaf_image");

if (uploadBox && leafInput) {
    uploadBox.addEventListener("dragover", function (event) {
        event.preventDefault();
        uploadBox.classList.add("drag-over");
    });

    uploadBox.addEventListener("dragleave", function () {
        uploadBox.classList.remove("drag-over");
    });

    uploadBox.addEventListener("drop", function (event) {
        event.preventDefault();
        uploadBox.classList.remove("drag-over");

        const files = event.dataTransfer.files;

        if (files.length > 0) {
            const file = files[0];

            if (file.type.startsWith("image/")) {
                const dataTransfer = new DataTransfer();
                dataTransfer.items.add(file);
                leafInput.files = dataTransfer.files;

                leafInput.dispatchEvent(new Event("change", {
                    bubbles: true
                }));
            } else {
                alert("Please drop an image file.");
            }
        }
    });
}