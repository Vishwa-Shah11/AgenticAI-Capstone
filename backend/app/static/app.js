const form = document.getElementById("trip-form");
const loading = document.getElementById("loading");
const error = document.getElementById("error");
const output = document.getElementById("output");
const itineraryContent = document.getElementById("itinerary-content");
const generateBtn = document.getElementById("generate-btn");

const MAX_REQUESTS = 3;
let requestCount = 0;

function showError(message) {
  error.textContent = message;
  error.classList.remove("hidden");
  output.classList.add("hidden");
}

function hideError() {
  error.classList.add("hidden");
}

function showLoading() {
  loading.classList.remove("hidden");
  hideError();
  output.classList.add("hidden");
}

function hideLoading() {
  loading.classList.add("hidden");
}

function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text;
  return div.innerHTML;
}

function renderItinerary(itinerary) {
  itineraryContent.innerHTML = "";

  itinerary.days.forEach((day) => {
    const dayDiv = document.createElement("div");
    dayDiv.className = "day";

    const dateHeading = document.createElement("h2");
    dateHeading.textContent = day.date;
    dayDiv.appendChild(dateHeading);

    const theme = document.createElement("p");
    theme.className = "theme";
    theme.textContent = day.theme;
    dayDiv.appendChild(theme);

    day.activities.forEach((activity) => {
      const activityDiv = document.createElement("div");
      activityDiv.className = "activity";

      const name = document.createElement("strong");
      name.textContent = activity.name;
      activityDiv.appendChild(name);

      const reason = document.createElement("p");
      reason.textContent = activity.reason;
      activityDiv.appendChild(reason);

      if (activity.practical_note) {
        const note = document.createElement("p");
        note.className = "practical-note";
        note.textContent = activity.practical_note;
        activityDiv.appendChild(note);
      }

      dayDiv.appendChild(activityDiv);
    });

    const backupDiv = document.createElement("div");
    backupDiv.className = "backup";

    const backupLabel = document.createElement("strong");
    backupLabel.textContent = "Backup: ";
    backupDiv.appendChild(backupLabel);

    const backupName = document.createElement("span");
    backupName.textContent = day.backup.name;
    backupDiv.appendChild(backupName);

    const backupReason = document.createElement("p");
    backupReason.textContent = day.backup.reason;
    backupDiv.appendChild(backupReason);

    dayDiv.appendChild(backupDiv);

    const estimate = document.createElement("div");
    estimate.className = "travel-estimate";
    estimate.textContent = day.travel_estimate;
    dayDiv.appendChild(estimate);

    itineraryContent.appendChild(dayDiv);
  });

  const packingDiv = document.createElement("div");
  packingDiv.className = "packing-list";

  const packingHeading = document.createElement("h2");
  packingHeading.textContent = "Packing List";
  packingDiv.appendChild(packingHeading);

  const packingUl = document.createElement("ul");
  itinerary.packing_list.forEach((item) => {
    const li = document.createElement("li");
    li.textContent = item;
    packingUl.appendChild(li);
  });
  packingDiv.appendChild(packingUl);

  itineraryContent.appendChild(packingDiv);

  output.classList.remove("hidden");
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  hideError();

  if (requestCount >= MAX_REQUESTS) {
    showError(`You have reached the maximum of ${MAX_REQUESTS} itinerary requests for this session.`);
    return;
  }

  const formData = new FormData(form);
  const interests = formData.get("interests")
    .split(",")
    .map((s) => s.trim())
    .filter((s) => s.length > 0);

  const payload = {
    destination: formData.get("destination"),
    start_date: formData.get("start_date"),
    end_date: formData.get("end_date"),
    interests: interests,
  };

  showLoading();
  generateBtn.disabled = true;

  try {
    const response = await fetch("/api/itinerary", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(payload),
    });

    const data = await response.json();

    if (!response.ok) {
      const errorMessage = data.error?.message || "An error occurred while generating the itinerary.";
      showError(errorMessage);
      return;
    }

    requestCount++;
    renderItinerary(data);
  } catch (err) {
    showError("Network error. Please check your connection and try again.");
  } finally {
    hideLoading();
    generateBtn.disabled = false;
  }
});


