const form = document.querySelector("#task-form");
const taskInput = document.querySelector("#task");
const statusText = document.querySelector("#status");
const output = document.querySelector("#output");
const button = form.querySelector("button");

// Keep loading state updates in one place so the UI stays consistent.
function setLoading(isLoading) {
  button.disabled = isLoading;
  statusText.textContent = isLoading ? "Planning" : "";
  statusText.classList.toggle("loading", isLoading);
}

// Submit the task to Flask without reloading the page.
form.addEventListener("submit", async (event) => {
  event.preventDefault();

  setLoading(true);
  output.textContent = "";

  try {
    const response = await fetch("/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ task: taskInput.value }),
    });

    const data = await response.json();

    if (!response.ok) {
      output.textContent = data.error || "Something went wrong.";
      return;
    }

    output.textContent = data.plan || "No plan returned.";
  } catch (error) {
    output.textContent = "Request failed. Make sure the Flask app is running.";
  } finally {
    setLoading(false);
  }
});
