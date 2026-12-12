/* Progressive enhancement: all records and their metadata are readable in the initial HTML. */
"use strict";
(() => {
  const form = document.getElementById("search-form");
  if (!form) return;
  const query = form.elements.q;
  const category = form.elements.category;
  const rows = Array.from(document.querySelectorAll("[data-record]"));
  const panel = form.querySelector(".content-panel");
  const contentControls = Array.from(form.querySelectorAll("select[data-content-filter]"));
  let reader = null;
  let stateNames = new Map();
  try {
    const profile = document.getElementById("content-profile");
    if (panel && profile && window.MechContentFacets) {
      const names = new Map(Object.entries(JSON.parse(profile.dataset.stateLabels)));
      const candidate = window.MechContentFacets.create(JSON.parse(profile.textContent));
      if (typeof candidate?.matching === "function" && typeof candidate.matching({}) === "function") {
        reader = candidate;
        stateNames = names;
      }
    }
  } catch {
    // The static signed rows and the native catalogue controls remain available.
  }
  const nativeControls = [category];
  function disableContent() {
    reader = null;
    if (panel) panel.hidden = true;
    document.getElementById("content-unavailable").hidden = false;
  }
  if (!reader) disableContent();

  function apply() {
    const term = query.value.trim().toLocaleLowerCase();
    for (const option of form.querySelectorAll("option[data-empty-bookmark]:not(:checked)")) option.remove();
    let contentRows = null;
    if (reader) {
      try {
        const selection = Object.fromEntries(contentControls.map(control => [control.dataset.contentFilter, control.value]));
        const matches = reader.matching(selection);
        if (typeof matches !== "function") throw new TypeError("Content matcher unavailable");
        contentRows = new Set(rows.filter(row => matches(row.dataset.contentVector)));
      } catch {
        disableContent();
      }
    }
    let count = 0;
    for (const row of rows) {
      const matches = row.dataset.search.toLocaleLowerCase().includes(term)
        && (!category.value || row.dataset.categories.split("|").includes(category.value))
        && (!contentRows || contentRows.has(row));
      row.hidden = !matches;
      count += Number(matches);
    }
    document.getElementById("result-count").textContent = `Showing ${count} of ${rows.length} records.`;
    document.getElementById("no-results").hidden = count !== 0;
  }
  function updateUrl(clearContent = false) {
    const url = new URL(location.href);
    for (const control of [query, ...nativeControls, ...(reader || clearContent ? contentControls : [])]) {
      if (control.value) url.searchParams.set(control.name, control.value);
      else url.searchParams.delete(control.name);
    }
    if (url.href === location.href) return;
    try {
      history.replaceState(history.state, "", url);
    } catch {
      // Some contexts disable history writes; local filtering still works.
    }
  }
  function update() {
    apply();
    updateUrl();
  }
  function restore() {
    const params = new URLSearchParams(location.search);
    query.value = params.get("q") || "";
    for (const control of [...nativeControls, ...contentControls]) {
      const value = params.get(control.name) || "";
      if (control.dataset.contentFilter && stateNames.has(value) &&
          !Array.from(control.options).some(option => option.value === value)) {
        // A previously bookmarked state can legitimately have an empty cohort.
        const option = new Option(stateNames.get(value) + " (0)", value);
        option.dataset.emptyBookmark = "";
        control.add(option);
      }
      control.value = value;
      if (control.selectedIndex < 0) control.selectedIndex = 0;
      if (panel && control.dataset.contentFilter && control.value) panel.open = true;
    }
    apply();
  }
  form.addEventListener("submit", event => { event.preventDefault(); update(); });
  form.addEventListener("change", update);
  query.addEventListener("input", update);
  form.addEventListener("reset", event => {
    event.preventDefault();
    query.value = "";
    for (const control of [...nativeControls, ...contentControls]) control.value = "";
    apply();
    updateUrl(true);
    query.focus();
  });
  window.addEventListener("popstate", restore);
  restore();
  document.getElementById("controls").hidden = false;
})();
