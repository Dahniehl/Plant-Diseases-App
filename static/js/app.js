/* app.js — TomatoScan Frontend Logic */

const dropzone      = document.getElementById("dropzone");
const dropContent   = document.getElementById("dropzoneContent");
const fileInput     = document.getElementById("fileInput");
const previewImg    = document.getElementById("previewImg");
const clearBtn      = document.getElementById("clearBtn");
const analyseBtn    = document.getElementById("analyseBtn");
const btnText       = document.getElementById("btnText");
const btnSpinner    = document.getElementById("btnSpinner");
const resultCard    = document.getElementById("resultCard");
const errorBanner   = document.getElementById("errorBanner");
const errorMsg      = document.getElementById("errorMsg");
const newAnalysisBtn= document.getElementById("newAnalysisBtn");

let selectedFile = null;

// ── File selection ─────────────────────────────────────────────────────────

dropzone.addEventListener("click", () => fileInput.click());

fileInput.addEventListener("change", () => {
  if (fileInput.files.length) handleFile(fileInput.files[0]);
});

dropzone.addEventListener("dragover", (e) => {
  e.preventDefault();
  dropzone.classList.add("dragover");
});

dropzone.addEventListener("dragleave", () => dropzone.classList.remove("dragover"));

dropzone.addEventListener("drop", (e) => {
  e.preventDefault();
  dropzone.classList.remove("dragover");
  if (e.dataTransfer.files.length) handleFile(e.dataTransfer.files[0]);
});

function handleFile(file) {
  const allowed = ["image/jpeg", "image/png", "image/bmp", "image/webp"];
  if (!allowed.includes(file.type)) {
    showError("Unsupported file type. Please upload a JPG, PNG, BMP, or WEBP image.");
    return;
  }
  if (file.size > 10 * 1024 * 1024) {
    showError("File is too large. Maximum allowed size is 10 MB.");
    return;
  }
  hideError();
  selectedFile = file;

  const reader = new FileReader();
  reader.onload = (e) => {
    previewImg.src = e.target.result;
    previewImg.classList.remove("hidden");
    dropContent.classList.add("hidden");
  };
  reader.readAsDataURL(file);

  analyseBtn.disabled = false;
  clearBtn.disabled   = false;
  resultCard.classList.add("hidden");
}

// ── Clear ──────────────────────────────────────────────────────────────────

clearBtn.addEventListener("click", resetUpload);
newAnalysisBtn.addEventListener("click", () => {
  resetUpload();
  resultCard.classList.add("hidden");
  window.scrollTo({ top: 0, behavior: "smooth" });
});

function resetUpload() {
  selectedFile = null;
  fileInput.value = "";
  previewImg.src = "";
  previewImg.classList.add("hidden");
  dropContent.classList.remove("hidden");
  analyseBtn.disabled = true;
  clearBtn.disabled   = true;
  hideError();
}

// ── Analyse ────────────────────────────────────────────────────────────────

analyseBtn.addEventListener("click", async () => {
  if (!selectedFile) return;

  setLoading(true);
  hideError();
  resultCard.classList.add("hidden");

  const formData = new FormData();
  formData.append("image", selectedFile);

  try {
    const response = await fetch("/predict", { method: "POST", body: formData });
    const data     = await response.json();

    if (!response.ok || data.error) {
      showError(data.error || "An unexpected server error occurred.");
    } else {
      renderResult(data);
    }
  } catch (err) {
    showError("Could not connect to the server. Please ensure the Flask app is running.");
  } finally {
    setLoading(false);
  }
});

// ── Render result ──────────────────────────────────────────────────────────

function renderResult(data) {
  // Header
  document.getElementById("resultTitle").textContent  = "Detection Result";
  document.getElementById("displayName").textContent  = data.display_name;
  document.getElementById("confidence").textContent   = `${data.confidence.toFixed(1)}%`;
  document.getElementById("pathogen").textContent     = data.pathogen;
  document.getElementById("description").textContent  = data.description;

  // Icon
  const icon = document.getElementById("resultIcon");
  icon.textContent = data.class_name === "Tomato_Healthy" ? "✅" : "⚠️";

  // Severity badge
  const badge = document.getElementById("severityBadge");
  badge.textContent = `Severity: ${data.severity}`;
  badge.className   = "severity-badge " + severityClass(data.severity);

  // Symptoms
  const symList = document.getElementById("symptomsList");
  symList.innerHTML = "";
  (data.symptoms || []).forEach((s) => {
    const li = document.createElement("li");
    li.textContent = s;
    symList.appendChild(li);
  });

  // Management
  const mgmtList = document.getElementById("managementList");
  mgmtList.innerHTML = "";
  (data.management || []).forEach((m) => {
    const li = document.createElement("li");
    li.textContent = m;
    mgmtList.appendChild(li);
  });

  // Probability bars
  renderProbBars(data.all_probs, data.class_name);

  // Show card
  resultCard.classList.remove("hidden");
  resultCard.scrollIntoView({ behavior: "smooth", block: "start" });
}

function renderProbBars(allProbs, topClass) {
  const container = document.getElementById("probBars");
  container.innerHTML = "";

  // Sort by probability descending
  const sorted = Object.entries(allProbs).sort((a, b) => b[1] - a[1]);

  sorted.forEach(([cls, prob]) => {
    const item = document.createElement("div");
    item.className = "prob-item";

    const label = document.createElement("span");
    label.className = "prob-label";
    label.textContent = cls.replace(/_/g, " ");

    const track = document.createElement("div");
    track.className = "prob-track";

    const fill = document.createElement("div");
    fill.className = "prob-fill" + (cls === topClass ? " top" : "");
    fill.style.width = Math.max(prob, 0.1) + "%";

    const val = document.createElement("span");
    val.className = "prob-val";
    val.textContent = prob.toFixed(1) + "%";

    track.appendChild(fill);
    item.appendChild(label);
    item.appendChild(track);
    item.appendChild(val);
    container.appendChild(item);
  });
}

function severityClass(severity) {
  const s = severity.toLowerCase();
  if (s === "none")                    return "severity-none";
  if (s === "low")                     return "severity-low";
  if (s.includes("very high"))         return "severity-veryhigh";
  if (s.includes("high"))              return "severity-high";
  return "severity-moderate";
}

// ── Helpers ────────────────────────────────────────────────────────────────

function setLoading(loading) {
  analyseBtn.disabled = loading;
  btnText.textContent  = loading ? "Analysing..." : "Analyse Leaf";
  btnSpinner.classList.toggle("hidden", !loading);
}

function showError(msg) {
  errorMsg.textContent = msg;
  errorBanner.classList.remove("hidden");
}

function hideError() {
  errorBanner.classList.add("hidden");
}
