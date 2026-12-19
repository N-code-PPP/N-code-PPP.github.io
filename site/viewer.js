const status = document.querySelector("#status");
const fileList = document.querySelector("#file-list");

function urlFor(path) {
  return `./${path.split("/").map(encodeURIComponent).join("/")}`;
}

async function loadFiles() {
  try {
    const response = await fetch("./files.json");
    if (!response.ok) {
      throw new Error(`Could not load the file list (${response.status}).`);
    }

    const files = await response.json();
    if (files.length === 0) {
      status.textContent = "No HTML files were found in the Drive folder.";
      return;
    }

    for (const file of files) {
      const item = document.createElement("li");
      const link = document.createElement("a");
      link.href = urlFor(file);
      link.target = "preview";
      link.textContent = file.slice("drive/".length);
      item.append(link);
      fileList.append(item);
    }

    status.textContent = `${files.length} HTML file${files.length === 1 ? "" : "s"} found.`;
  } catch (error) {
    status.textContent = error.message;
  }
}

loadFiles();
