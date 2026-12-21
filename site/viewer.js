const status = document.querySelector("#status");
const fileList = document.querySelector("#file-list");
const refreshButton = document.querySelector("#refresh-list");

function urlFor(path) {
  return `./${path.split("/").map(encodeURIComponent).join("/")}`;
}

function formatSize(bytes) {
  if (bytes < 1024) return `${bytes} B`;
  const units = ["KB", "MB", "GB"];
  let size = bytes / 1024;
  let unit = 0;
  while (size >= 1024 && unit < units.length - 1) {
    size /= 1024;
    unit += 1;
  }
  return `${size.toFixed(1)} ${units[unit]}`;
}

function formatModified(value) {
  const date = new Date(value);
  return Number.isNaN(date.getTime())
    ? "Unknown"
    : new Intl.DateTimeFormat(undefined, { dateStyle: "medium", timeStyle: "short" }).format(date);
}

async function loadFiles(refresh = false) {
  refreshButton.disabled = true;
  status.textContent = "Loading files...";

  try {
    const url = refresh ? `./files.json?refresh=${Date.now()}` : "./files.json";
    const response = await fetch(url, { cache: "no-store" });
    if (!response.ok) {
      throw new Error(`Could not load the file list (${response.status}).`);
    }

    const files = await response.json();
    fileList.replaceChildren();
    if (files.length === 0) {
      status.textContent = "No HTML files were found in the Drive folder.";
      return;
    }

    for (const file of files) {
      const item = document.createElement("li");
      const link = document.createElement("a");
      link.href = urlFor(file.path);
      link.target = "preview";
      link.textContent = file.path.slice("drive/".length);

      const details = document.createElement("p");
      details.className = "file-details";
      details.textContent = `${formatSize(file.size)} · Last modified ${formatModified(file.last_modified)}`;

      item.append(link, details);
      fileList.append(item);
    }

    status.textContent = `${files.length} HTML file${files.length === 1 ? "" : "s"} found.`;
  } catch (error) {
    status.textContent = error.message;
  } finally {
    refreshButton.disabled = false;
  }
}

refreshButton.addEventListener("click", () => loadFiles(true));
loadFiles();
