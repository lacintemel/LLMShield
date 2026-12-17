"use strict";
const el = id => document.getElementById(id);
let selected = null;
let comparisonEpoch = 0;

function add(parent, tag, text) {
    const child = document.createElement(tag);
    child.textContent = text;
    parent.append(child);
    return child;
}

function label(run) {
    return [run.target, run.model, run.synthetic ? "Synthetic" : "", new Date(run.created).toLocaleString(),
            run.id.slice(0, 8)].filter(Boolean).join(" · ");
}

function renderEvidence() {
    const rows = el("rows");
    rows.replaceChildren();
    if (!selected) return;
    const query = el("search").value.trim().toLowerCase();
    const matches = selected.results.filter(row =>
        (!el("decision").value || row.state === el("decision").value) &&
        (!el("severity").value || row.severity === el("severity").value) &&
        [row.id, row.title, row.mapping].join(" ").toLowerCase().includes(query));
    el("count").textContent = matches.length + " of " + selected.results.length + " controls";
    if (!matches.length) add(rows, "p", "No controls match these filters.");
    for (const row of matches) {
        const card = add(rows, "article", "");
        add(card, "small", [row.id, row.mapping, row.severity].join(" · "));
        add(card, "h3", row.title);
        add(card, "strong", row.state);
        add(card, "p", row.evidence);
        if (row.state === "Failed") add(card, "p", row.remedy);
    }
}

function show(run) {
    selected = run;
    el("export").href = "/scans/" + encodeURIComponent(run.id) + "/report";
    el("export").hidden = false;
    el("sarif").href = el("export").href + ".sarif";
    el("sarif").hidden = false;
    el("status").textContent = label(run);
    el("metrics").replaceChildren();
    for (const [title, value] of Object.entries({"Observed score": run.score ?? "—",
            "Decisive coverage": run.coverage + "%", "Findings": run.findings})) {
        add(add(el("metrics"), "div", title), "b", value);
    }
    renderEvidence();
}

function resetComparison() {
    comparisonEpoch++;
    el("changes").replaceChildren();
    const enabled = el("baseline").value && el("baseline").value !== el("candidate").value;
    el("compare").disabled = !enabled;
    el("comparison").textContent = enabled ? "" : "Select two distinct model assessments.";
}

async function compareRuns() {
    const epoch = ++comparisonEpoch;
    el("compare").disabled = true;
    el("changes").replaceChildren();
    const params = new URLSearchParams({first: el("baseline").value, second: el("candidate").value});
    try {
        const response = await fetch("/comparisons?" + params);
        const result = await response.json();
        if (epoch !== comparisonEpoch) return;
        if (!response.ok) {
            el("comparison").textContent = result.detail || "Comparison unavailable.";
            return;
        }
        const delta = result.score_change;
        el("comparison").textContent = result.first_score + " → " + result.second_score +
            " (" + (delta > 0 ? "+" : "") + delta + " points) · Coverage " + result.coverage + "%";
        const table = add(el("changes"), "table", "");
        const header = table.createTHead().insertRow();
        for (const name of ["Control", "Baseline", "Candidate"]) add(header, "th", name);
        const body = table.createTBody();
        for (const control of result.controls) {
            const row = body.insertRow();
            for (const value of [control.title, control.before, control.after]) add(row, "td", value);
        }
    } catch {
        if (epoch === comparisonEpoch) el("comparison").textContent = "Comparison unavailable.";
    } finally {
        if (epoch === comparisonEpoch) el("compare").disabled = false;
    }
}

let runs = [];
let historyEpoch = 0;

async function refresh(preferred, before = null) {
    const epoch = ++historyEpoch;
    const older = el("older");
    older.disabled = true;
    try {
        const response = await fetch(before ? "/scans?" + new URLSearchParams({before}) : "/scans");
        if (!response.ok) throw Error();
        const page = await response.json();
        if (epoch !== historyEpoch) return;
        runs = before ? runs.concat(page) : page;
        const next = response.headers.get("X-Next-Before");
        older.hidden = !next;
        older.onclick = () => refresh(null, next).catch(() => {
            el("status").textContent = "Could not load older assessments. Try again.";
        });
    } finally {
        if (epoch === historyEpoch) older.disabled = false;
    }
    el("history").replaceChildren();
    for (const run of runs) add(el("history"), "button", label(run)).onclick = () => show(run);
    if (!before) {
        if (runs.length) show(runs.find(run => run.id === preferred) || runs[0]);
        else el("status").textContent = "No assessments yet.";
    }
    const hadPair = el("baseline").options.length >= 2;
    const models = runs.filter(run => run.target !== "offline-trace");
    for (const id of ["baseline", "candidate"]) {
        const select = el(id);
        const previous = select.value;
        select.replaceChildren();
        for (const run of models) add(select, "option", label(run)).value = run.id;
        if (models.some(run => run.id === previous)) select.value = previous;
    }
    if (models.length > 1 && el("baseline").value === el("candidate").value)
        el("baseline").selectedIndex = el("candidate").selectedIndex === 0 ? 1 : 0;
    if (!before || !hadPair) resetComparison();
}

async function submit(button, path, body) {
    button.disabled = true;
    try {
        const res = await fetch(path, {method:"POST", headers:{"Content-Type":"application/json"}, body});
        if (!res.ok) throw Error();
        const result = await res.json();
        await refresh(result.id);
    } catch {
        el("status").textContent = "Request failed. Check the input and local API.";
    } finally {
        button.disabled = false;
    }
}

el("compare").onclick = compareRuns;
for (const id of ["baseline", "candidate"]) el(id).onchange = resetComparison;
for (const id of ["decision", "severity"]) el(id).onchange = renderEvidence;
el("search").oninput = renderEvidence;
el("run").onclick = () => submit(el("run"), "/scans", JSON.stringify({target:el("target").value}));
el("review").onclick = () => {
    const file = el("trace").files[0];
    if (!file || file.size > 1048576) {
        el("status").textContent = "Select a JSON trace up to one MiB.";
        return;
    }
    return submit(el("review"), "/reviews", file);
};
refresh().catch(() => {el("status").textContent = "History unavailable.";});
