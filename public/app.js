const state = {
  jobs: [],
  city: "",
  query: "",
  experience: "fresher",
};

const els = {
  search: document.querySelector("#search"),
  city: document.querySelector("#city"),
  experience: [...document.querySelectorAll('input[name="experience"]')],
  count: document.querySelector("#result-count"),
  list: document.querySelector("#jobs"),
  empty: document.querySelector("#empty"),
  clear: document.querySelector("#clear"),
};

function element(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}

function formatDate(iso) {
  if (!iso) return "";
  const date = new Date(`${iso}T00:00:00`);
  if (Number.isNaN(date.getTime())) return iso;
  return date.toLocaleDateString(undefined, {
    day: "numeric",
    month: "short",
    year: "numeric",
  });
}

function createCard(job) {
  const card = element("article", "job-card");

  const top = element("div", "job-top");
  top.append(
    element("h2", "job-title", job.title),
    element("span", "city-badge", job.city),
  );

  const meta = element("div", "meta");
  meta.append(element("span", "chip", job.experience));
  if (job.fresher) meta.append(element("span", "chip chip-fresher", "Fresher-friendly"));

  const footer = element("div", "job-footer");
  const link = element("a", "job-link", "View job");
  link.href = job.url;
  link.target = "_blank";
  link.rel = "noopener noreferrer";
  link.setAttribute("aria-label", `View ${job.title} at ${job.company}`);
  footer.append(
    element("span", "posted", job.posted_on ? `Posted ${formatDate(job.posted_on)}` : ""),
    link,
  );

  card.append(top, element("p", "company", job.company), meta, footer);
  return card;
}

function filteredJobs() {
  const query = state.query.trim().toLocaleLowerCase();

  return state.jobs.filter((job) => {
    if (state.experience === "fresher" && !job.fresher) return false;
    if (state.experience === "experienced" && job.fresher) return false;
    if (state.city && job.city !== state.city) return false;
    if (query) {
      const haystack = `${job.title} ${job.company}`.toLocaleLowerCase();
      if (!haystack.includes(query)) return false;
    }
    return true;
  });
}

function render() {
  const jobs = filteredJobs();
  const suffix = state.experience === "fresher" ? " · fresher-friendly" : " · experienced";
  els.count.textContent = `${jobs.length} ${jobs.length === 1 ? "job" : "jobs"}${suffix}`;
  els.list.replaceChildren(...jobs.map(createCard));
  els.empty.hidden = jobs.length !== 0;
}

function clearFilters() {
  state.query = "";
  state.city = "";
  state.experience = "fresher";
  els.search.value = "";
  els.city.value = "";
  for (const input of els.experience) {
    input.checked = input.value === "fresher";
  }
  render();
  els.search.focus();
}

async function init() {
  try {
    const response = await fetch("./jobs.json");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);

    state.jobs = await response.json();
    const cities = [...new Set(state.jobs.map((job) => job.city).filter(Boolean))].sort(
      (a, b) => a.localeCompare(b),
    );

    for (const city of cities) {
      const option = element("option", "", city);
      option.value = city;
      els.city.append(option);
    }

    render();
  } catch (error) {
    els.count.textContent = "Could not load the job feed.";
    console.error(error);
  }
}

els.search.addEventListener("input", () => {
  state.query = els.search.value;
  render();
});

els.city.addEventListener("change", () => {
  state.city = els.city.value;
  render();
});

for (const input of els.experience) {
  input.addEventListener("change", () => {
    if (!input.checked) return;
    state.experience = input.value;
    render();
  });
}

els.clear.addEventListener("click", clearFilters);

init();
