/**
 * PlantGuard — frontend controller
 * ---------------------------------
 * Handles: file selection (click / drag-drop), client-side validation,
 * the /predict request, rendering the result, resetting the scanner,
 * and the mobile sidebar drawer.
 *
 * No frameworks. No build step. Talks to the existing Flask API
 * (POST /predict, multipart field name "image") without any changes
 * to the request/response contract.
 */

/* -----------------------------------------------------------
   DOM references
   ----------------------------------------------------------- */
const dom = {
  fileInput: document.getElementById('file-input'),
  browseBtn: document.getElementById('browse-btn'),
  uploadCard: document.getElementById('upload-card'),
  uploadForm: document.getElementById('upload-form'),
  scanBtn: document.getElementById('scan-btn'),
  scanBtnLabel: document.getElementById('scan-btn-label'),
  resetBtn: document.getElementById('reset-btn'),
  reuploadBtn: document.getElementById('reupload-btn'),

  analysisWrap: document.getElementById('analysis-wrap'),
  previewImg: document.getElementById('preview-img'),
  previewFilename: document.getElementById('preview-filename'),
  scanSweep: document.getElementById('scan-sweep'),

  analyzingBlock: document.getElementById('analyzing-block'),
  resultBlock: document.getElementById('result-block'),
  progressFill: document.getElementById('progress-fill'),

  errorSection: document.getElementById('error-section'),
  errorMessage: document.getElementById('error-message'),

  resDisease: document.getElementById('res-disease'),
  resOverview: document.getElementById('res-overview'),
  resTreatment: document.getElementById('res-treatment'),
  resConfidence: document.getElementById('res-confidence'),
  confRing: document.getElementById('conf-ring'),
  confInner: document.getElementById('conf-inner'),
  top3List: document.getElementById('top3-list'),
  resultReset: document.getElementById('result-reset'),

  sidebar: document.getElementById('sidebar'),
  overlay: document.getElementById('overlay'),
  hamburger: document.getElementById('hamburger'),
  sidebarClose: document.getElementById('sidebar-close'),
};

/* -----------------------------------------------------------
   State
   ----------------------------------------------------------- */
const state = {
  selectedFile: null,
  progressTimer: null,
};

const ACCEPTED_TYPES = /^image\/(jpeg|png)$/;
const PROGRESS_STEP = 8;
const PROGRESS_CAP = 88;
const PROGRESS_INTERVAL_MS = 250;
const TOTAL_STEPS = 4;

if (dom.scanBtn) dom.scanBtn.disabled = true;

/* -----------------------------------------------------------
   Error banner
   ----------------------------------------------------------- */
function setError(message) {
  dom.errorMessage.textContent = message;
  dom.errorSection.hidden = false;
}

function clearError() {
  dom.errorSection.hidden = true;
  dom.errorMessage.textContent = '';
}

/* -----------------------------------------------------------
   File selection (click-to-browse + drag & drop)
   ----------------------------------------------------------- */
function openFilePicker() {
  if (!dom.fileInput.disabled) dom.fileInput.click();
}

function setSelectedFile(file) {
  if (!file) return;

  if (!ACCEPTED_TYPES.test(file.type)) {
    setError('Please choose a JPG or PNG image.');
    return;
  }

  state.selectedFile = file;
  dom.previewFilename.textContent = file.name;
  clearError();

  const reader = new FileReader();
  reader.onload = (event) => {
    dom.previewImg.src = event.target.result;
    dom.analysisWrap.classList.add('show');
    dom.analyzingBlock.hidden = false;
    dom.resultBlock.hidden = true;
    dom.resetBtn.hidden = false;
    dom.scanBtn.disabled = false;
  };
  reader.readAsDataURL(file);
}

function initUploadInteractions() {
  dom.browseBtn?.addEventListener('click', (event) => {
    event.preventDefault();
    event.stopPropagation();
    openFilePicker();
  });

  dom.fileInput?.addEventListener('change', () => {
    setSelectedFile(dom.fileInput.files?.[0]);
  });

  ['dragenter', 'dragover'].forEach((eventName) => {
    dom.uploadCard?.addEventListener(eventName, (event) => {
      event.preventDefault();
      if (!dom.fileInput.disabled) dom.uploadCard.classList.add('dragover');
    });
  });

  ['dragleave', 'drop'].forEach((eventName) => {
    dom.uploadCard?.addEventListener(eventName, (event) => {
      event.preventDefault();
      dom.uploadCard.classList.remove('dragover');
    });
  });

  dom.uploadCard?.addEventListener('drop', (event) => {
    const file = event.dataTransfer.files?.[0];
    if (file) setSelectedFile(file);
  });
}

/* -----------------------------------------------------------
   Fake progress indicator (visual feedback while /predict runs)
   ----------------------------------------------------------- */
function animateProgress() {
  clearInterval(state.progressTimer);

  let progress = PROGRESS_STEP;
  dom.progressFill.style.width = `${progress}%`;
  document.querySelectorAll('.analyzing-step').forEach((step) => step.classList.remove('done'));

  state.progressTimer = setInterval(() => {
    progress = Math.min(progress + PROGRESS_STEP, PROGRESS_CAP);
    dom.progressFill.style.width = `${progress}%`;

    const steps = [...document.querySelectorAll('.analyzing-step')];
    const doneCount = Math.min(TOTAL_STEPS, Math.floor(progress / 22));
    steps.forEach((step, index) => step.classList.toggle('done', index < doneCount));
  }, PROGRESS_INTERVAL_MS);
}

function stopProgress() {
  clearInterval(state.progressTimer);
  dom.progressFill.style.width = '100%';
  document.querySelectorAll('.analyzing-step').forEach((step) => step.classList.add('done'));
}

/* -----------------------------------------------------------
   Rendering the prediction result
   ----------------------------------------------------------- */
function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

function renderTop3(matches) {
  dom.top3List.innerHTML = '';
  (matches || []).forEach((item) => {
    const row = document.createElement('div');
    row.className = 'match-row';
    row.innerHTML = `<span>${escapeHtml(item.display_name)}</span><strong>${Math.round(item.confidence * 100)}%</strong>`;
    dom.top3List.appendChild(row);
  });
}

function renderPrediction(prediction) {
  const pct = Math.round(prediction.confidence * 100);

  dom.resDisease.textContent = prediction.display_name;
  dom.resOverview.textContent = prediction.description;
  dom.resTreatment.textContent = prediction.treatment;
  dom.resConfidence.textContent = `${pct}%`;

  dom.confRing.style.setProperty('--pct', pct);
  dom.confRing.dataset.pct = pct;
  dom.confInner.textContent = `${pct}%`;

  renderTop3(prediction.top3);

  dom.analyzingBlock.hidden = true;
  dom.resultBlock.hidden = false;
}

/* -----------------------------------------------------------
   Submit flow — calls POST /predict, unchanged API contract
   ----------------------------------------------------------- */
async function handleSubmit(event) {
  event.preventDefault();
  if (!state.selectedFile || dom.fileInput.disabled) return;

  clearError();
  dom.scanBtn.disabled = true;
  dom.scanBtnLabel.textContent = 'Scanning…';
  dom.scanSweep.classList.add('active');
  dom.analyzingBlock.hidden = false;
  dom.resultBlock.hidden = true;
  animateProgress();
  dom.analysisWrap.classList.add('show');

  const formData = new FormData();
  formData.append('image', state.selectedFile);

  try {
    const response = await fetch('/predict', { method: 'POST', body: formData });
    const data = await response.json();

    if (!response.ok || !data.success) {
      throw new Error(data.error || 'Something went wrong while analyzing the image.');
    }

    stopProgress();
    renderPrediction(data.prediction);
    dom.analysisWrap.scrollIntoView({ behavior: 'smooth', block: 'start' });
  } catch (error) {
    stopProgress();
    setError(error.message || 'Could not reach the Flask server.');
    dom.analyzingBlock.hidden = true;
    dom.resultBlock.hidden = true;
  } finally {
    clearInterval(state.progressTimer);
    dom.scanSweep.classList.remove('active');
    dom.scanBtn.disabled = false;
    dom.scanBtnLabel.textContent = 'Run diagnosis';
  }
}

/* -----------------------------------------------------------
   Reset / re-upload
   ----------------------------------------------------------- */
function resetScan() {
  state.selectedFile = null;
  dom.fileInput.value = '';
  dom.previewImg.removeAttribute('src');
  dom.previewFilename.textContent = 'leaf-photo.jpg';
  dom.analysisWrap.classList.remove('show');
  dom.analyzingBlock.hidden = false;
  dom.resultBlock.hidden = true;
  dom.resetBtn.hidden = true;
  dom.scanBtn.disabled = !!dom.fileInput.disabled;
  clearError();
  dom.progressFill.style.width = '0%';
}

function initResetHandlers() {
  dom.resetBtn?.addEventListener('click', resetScan);
  dom.reuploadBtn?.addEventListener('click', openFilePicker);
  dom.resultReset?.addEventListener('click', resetScan);
}

/* -----------------------------------------------------------
   Mobile sidebar drawer
   ----------------------------------------------------------- */
function openSidebar() {
  dom.sidebar.classList.add('open');
  dom.overlay.classList.add('show');
}

function closeSidebar() {
  dom.sidebar.classList.remove('open');
  dom.overlay.classList.remove('show');
}

function initSidebar() {
  dom.hamburger?.addEventListener('click', openSidebar);
  dom.sidebarClose?.addEventListener('click', closeSidebar);
  dom.overlay?.addEventListener('click', closeSidebar);
  document.querySelectorAll('.nav-item').forEach((item) => item.addEventListener('click', closeSidebar));
}

/* -----------------------------------------------------------
   Init
   ----------------------------------------------------------- */
function init() {
  initUploadInteractions();
  initResetHandlers();
  initSidebar();
  dom.uploadForm?.addEventListener('submit', handleSubmit);
}

init();
