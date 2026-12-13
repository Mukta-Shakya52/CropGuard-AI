const confidenceFill = document.querySelector(".confidence-fill");

if (confidenceFill) {
    const confidence = confidenceFill.dataset.confidence;
    confidenceFill.style.width = confidence + "%";
}