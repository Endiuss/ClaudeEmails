// Operations Time Review: a read-only view of out/report.json.
// Every figure shown is a string the pipeline computed; this file only formats and links.
// All page text goes through textContent (never innerHTML), so archive text cannot inject markup.
const ARTIFACT_LABELS = { sop: "SOP", checklist: "Checklist", email_template: "Email template", template: "Template" };
const artifactLabel = (a) => ARTIFACT_LABELS[a && a.artifact_type] || "Artifact";


const app = document.getElementById("app");
const tooltip = document.getElementById("tooltip");
const cache = new Map();

// --- tiny DOM helper ----------------------------------------------------------
function h(tag, attrs = {}, ...kids) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v === null || v === undefined || v === false) continue;
    if (k === "class") el.className = v;
    else if (k === "text") el.textContent = v;
    else if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
    else if (k === "style") Object.assign(el.style, v);
    else el.setAttribute(k, v === true ? "" : v);
  }
  for (const kid of kids.flat()) {
    if (kid === null || kid === undefined || kid === false) continue;
    el.append(kid instanceof Node ? kid : document.createTextNode(String(kid)));
  }
  return el;
}

async function api(path) {
  if (cache.has(path)) return cache.get(path);
  const res = await fetch(path);
  if (!res.ok) throw new Error(`${res.status} for ${path}`);
  const data = await res.json();
  cache.set(path, data);
  return data;
}

// --- formatting (display only; values arrive pre-computed as strings) ----------
const fmtMoney = (s) => "$" + Number(s).toLocaleString("en-US", { maximumFractionDigits: 0 });
const fmtInt = (n) => Number(n).toLocaleString("en-US");
const fmtHours = (s) => Number(s).toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
const fmtRate = (s) => Number(s).toLocaleString("en-US", { maximumFractionDigits: 2 });
const fmtPct = (x) => `${Math.round(Number(x) * 100)}%`;
const fmtDate = (iso) => (iso ? iso.slice(0, 10) : "no usable date");
const enc = encodeURIComponent;
const msgHref = (id, quote) => `#/message/${enc(id)}` + (quote ? `?q=${enc(quote)}` : "");
const procHref = (id, focus) => `#/process/${enc(id)}` + (focus ? `?focus=${focus}` : "");
const estimateOf = (p) => p.estimate || { runs: 1, minutes_values: [p.minutes_per_occurrence], share_values: [p.automation_share],
  minutes_range: [p.minutes_per_occurrence, p.minutes_per_occurrence], share_range: [p.automation_share, p.automation_share], steps: [] };
const withRange = (value, [lo, hi], fmt) => (lo === hi ? fmt(value) : `${fmt(value)} (${fmt(lo)}–${fmt(hi)})`);
const isUnstable = (p, minSupport) => Boolean(p) && p.support !== undefined && minSupport !== undefined
  && p.support < minSupport;
const stabilityText = (p, coverage) => {
  const others = (coverage.consolidation_runs || 1) - 1;
  if (!others || p.support === undefined) return "";
  return `Grouping stability ${fmtPct(p.support)}: the other ${others} consolidation runs grouped ${fmtPct(p.support)} of this process (by observations) the same way.`;
};
const SIGNAL_NAMES = { instance: "Work done", stall: "Stall", rework: "Rework", manual_step: "Manual step", handoff: "Hand-off" };

function tag(kind) {
  return kind === "code"
    ? h("span", { class: "badge tag-code", text: "Counted by code" })
    : h("span", { class: "badge tag-model", text: "Estimated by model" });
}

// --- tooltip ----------------------------------------------------------------------
function withTip(el, text) {
  el.setAttribute("aria-label", text);
  el.addEventListener("mouseenter", () => { tooltip.textContent = text; tooltip.hidden = false; });
  el.addEventListener("mousemove", (e) => {
    const x = Math.min(e.clientX + 14, window.innerWidth - tooltip.offsetWidth - 8);
    tooltip.style.left = `${x}px`;
    tooltip.style.top = `${e.clientY + 16}px`;
  });
  el.addEventListener("mouseleave", () => { tooltip.hidden = true; });
  return el;
}

// --- overview -----------------------------------------------------------------------
function viewOverview(S) {
  const t = S.totals;
  const opps = S.opportunities;
  const maxDollars = Math.max(...opps.map((o) => Number(o.dollars_month)), 1);
  const artifacts = opps.filter((o) => o.artifact);

  const hero = h("section", { class: "card hero" },
    h("div", {},
      h("div", { class: "hero-label", text: "Observed automation opportunity" }),
      h("a", { class: "hero-value", href: "#/", title: `The sum of the ${opps.length} ranked rows below; click to see them`,
        onclick: (e) => { e.preventDefault(); document.getElementById("ranked")?.scrollIntoView({ block: "start" }); } },
        fmtMoney(t.dollars_month), h("span", { class: "unit", text: "/ month" })),
      h("div", { class: "hero-sub", text: `${fmtHours(t.hours_month)} staff-hours a month across ${opps.length} recurring processes, at a blended $${t.hourly_rate_usd}/hour.` })),
    h("div", { class: "scope-note" }, h("strong", { text: "Measured, not projected. " }), S.scope.statement));

  const tiles = h("section", { class: "tiles" },
    tile("#/method", "Messages read", fmtInt(S.corpus.files), `${fmtInt(S.corpus.unique)} unique after removing ${S.corpus.duplicates} duplicates`),
    tile("#/method", "Verified citations", fmtInt(S.coverage.citations_in_report), `verbatim quotes from ${fmtInt(S.coverage.messages_cited)} messages; ${S.coverage.observations_rejected} rejected`),
    tile("#/method", "Recurring processes", String(opps.length), "each traced to the threads behind it"),
    tile("#/artifacts", "Ready-to-use artifacts", String(artifacts.length), "drafts grounded in cited messages"));

  const rows = opps.map((o) => {
    const proc = S.processes.find((p) => p.process_id === o.process_id);
    const bar = withTip(h("div", { class: "bar-track" },
      h("div", { class: "bar", style: { width: `${(Number(o.dollars_month) / maxDollars) * 100}%` } })), o.formula);
    return h("tr", { onclick: () => { location.hash = procHref(o.process_id); } },
      h("td", { class: "rank num", text: String(o.rank) }),
      h("td", {}, h("a", { class: "pname", href: procHref(o.process_id), text: o.name }),
        isUnstable(proc, t.min_support_to_draft) ? withTip(h("span", { class: "badge tag-model", text: "Unstable grouping", style: { marginLeft: "6px" } }),
          `The other consolidation runs reproduce only ${fmtPct(proc.support)} of this process, so it is not drafted.`) : null,
        h("div", { class: "pdesc", text: proc ? proc.description : "" })),
      h("td", { class: "r num" }, h("a", { href: procHref(o.process_id, "evidence"), text: fmtInt(o.occurrences), onclick: (e) => e.stopPropagation() })),
      h("td", { class: "r num", text: fmtHours(o.hours_month) }),
      h("td", { class: "barcell" }, h("div", { class: "bar-wrap" }, bar, h("span", { class: "bar-value num", text: fmtMoney(o.dollars_month) }))),
      h("td", { class: "r num running", text: `${fmtMoney(o.running_dollars_month)} · ${o.running_share_pct}%` }),
      h("td", {}, o.artifact
        ? h("a", { class: "badge doc", href: `#/artifact/${enc(o.process_id)}`, text: artifactLabel(o.artifact), onclick: (e) => e.stopPropagation() })
        : null));
  });

  const table = h("section", { class: "card", id: "ranked" },
    h("div", { class: "section-head" },
      h("div", {}, h("h2", { text: "Where the time goes" }),
        h("div", { class: "muted small", text: "Ranked by observed dollars per month. Click a row for the calculation and every message behind it." }))),
    h("table", {},
      h("thead", {}, h("tr", {},
        h("th", { text: "#" }), h("th", { text: "Process" }), h("th", { class: "r", text: "Occurrences" }),
        h("th", { class: "r", text: "Hours / mo" }), h("th", { text: "$ / month" }),
        h("th", { class: "r", text: "Running total" }), h("th", { text: "Artifact" }))),
      h("tbody", {}, rows),
      h("tfoot", {}, h("tr", {},
        h("td", {}), h("td", { text: "Total observed" }), h("td", {}),
        h("td", { class: "r num", text: fmtHours(t.hours_month) }),
        h("td", { class: "num", text: fmtMoney(t.dollars_month) }),
        h("td", { class: "r num running", text: "100%" }), h("td", {})))),
    h("p", { class: "footnote", text: `Occurrences are distinct email threads in which the process was observed. Artifacts were drafted for the ${t.draft_rule.charAt(0).toLowerCase()}${t.draft_rule.slice(1)}. Hover a bar for its exact formula.` }));

  const waits = [...S.processes].filter((p) => p.stalls.p90_gap_hours !== null)
    .sort((a, b) => b.stalls.long_gaps - a.stalls.long_gaps).slice(0, 5);
  const stallCard = h("section", { class: "card" },
    h("div", { class: "section-head" },
      h("div", {}, h("h2", { text: "Where work waits" }),
        h("div", { class: "muted small", text: "Reply gaps inside the threads of each process, measured from message timestamps." }))),
    h("table", {},
      h("thead", {}, h("tr", {}, h("th", { text: "Process" }), h("th", { class: "r", text: "Median reply gap" }),
        h("th", { class: "r", text: "Slowest 10% wait over" }), h("th", { class: "r", text: "Waits over 48 h" }))),
      h("tbody", {}, waits.map((p) => h("tr", { onclick: () => { location.hash = procHref(p.process_id); } },
        h("td", {}, h("a", { href: procHref(p.process_id), text: p.name })),
        h("td", { class: "r num" }, h("a", { href: procHref(p.process_id, "waits"), text: `${fmtHours(p.stalls.median_gap_hours)} h`, onclick: (e) => e.stopPropagation() })),
        h("td", { class: "r num" }, h("a", { href: procHref(p.process_id, "waits"), text: `${fmtHours(p.stalls.p90_gap_hours)} h`, onclick: (e) => e.stopPropagation() })),
        h("td", { class: "r num" }, h("a", { href: procHref(p.process_id, "waits"), text: fmtInt(p.stalls.long_gaps), onclick: (e) => e.stopPropagation() })))))));

  return h("div", { class: "stack" }, hero, tiles, table, stallCard);
}

function tile(href, label, value, sub) {
  return h("a", { class: "tile", href },
    h("div", { class: "tile-label", text: label }),
    h("div", { class: "tile-value", text: value }),
    h("div", { class: "tile-sub", text: sub }));
}

// --- process ------------------------------------------------------------------------
async function viewProcess(id, params) {
  const d = await api(`/api/process?id=${enc(id)}`);
  const p = d.process, o = d.opportunity, m = p.metrics, s = p.stalls;

  const header = h("section", { class: "card" },
    h("div", { class: "muted small", text: `Rank ${o.rank} of ${(await api("/api/summary")).opportunities.length}` }),
    h("h1", { text: p.name }),
    h("p", { class: "muted", text: p.description }),
    h("p", { class: "muted small", text: stabilityText(p, (await api("/api/summary")).coverage) }),
    o.artifact ? h("a", { class: "badge doc", href: `#/artifact/${enc(p.process_id)}`, text: `Open the drafted ${artifactLabel(o.artifact).toLowerCase()}` }) : null,
    h("div", { class: "figs" },
      fig(`${fmtMoney(o.dollars_month)} / mo`, "observed opportunity"),
      fig(`${fmtHours(o.hours_month)} h / mo`, "staff time that could be removed"),
      fig(fmtInt(m.occurrences), "occurrences (threads)"),
      fig(fmtInt(m.messages), "messages cited")));

  const formula = h("section", { class: "card" },
    h("h2", { text: "How the figure is calculated" }),
    h("p", { class: "muted small", text: `Frequency is counted from the archive. Time per occurrence and the automatable share are model judgment: ${estimateOf(p).runs} independent estimates on a fixed scale, and code uses the median.` }),
    h("div", { class: "formula" },
      factor(`${fmtRate(m.monthly_rate)} / month`, "Frequency",
        `${m.dated_occurrences} dated threads over ${m.span_months} months (${m.first_month} to ${m.last_month})` +
        (m.undated_occurrences ? `; ${m.undated_occurrences} undated not counted` : ""), "code"),
      h("div", { class: "op", text: "×" }),
      factor(`${p.minutes_per_occurrence} min`, "Hands-on time per occurrence",
        `median of ${estimateOf(p).runs} estimates: ${estimateOf(p).minutes_values.join(", ")} min`, "model"),
      h("div", { class: "op", text: "×" }),
      factor(fmtPct(p.automation_share), "Share a standard process or automation removes",
        `median of ${estimateOf(p).runs} estimates: ${estimateOf(p).share_values.map(fmtPct).join(", ")}`, "model"),
      h("div", { class: "op", text: "=" }),
      h("div", { class: "factor result" },
        h("div", { class: "fv num", text: `${fmtMoney(o.dollars_month)} / mo` }),
        h("div", { class: "fl", text: `${fmtHours(o.hours_month)} h / month at $85/hour` }),
        tag("code"))),
    h("p", { class: "footnote num", text: `Exact: ${o.formula}` }),
    h("div", { class: "rationale" }, h("strong", { text: "Why these estimates: " }), p.estimate_rationale,
      estimateOf(p).steps.length ? h("div", { class: "muted small", style: { marginTop: "6px" },
        text: `Steps counted: ${estimateOf(p).steps.join(" · ")}` }) : null),
    h("h3", { text: "What would remove it", style: { marginTop: "18px" } }),
    h("p", { text: p.automation_idea }));

  const evidence = evidenceCard(d, p);
  const waitsCard = h("section", { class: "card", id: "waits" }, h("h2", { text: "Every wait over 48 hours" }),
    h("p", { class: "muted small", text: "Each row is one reply gap counted above: the message that waited, and the reply that ended the wait. Measured from message timestamps." }),
    (s.long_waits || []).length
      ? h("ul", { class: "list-plain waits", style: { marginTop: "8px" } }, s.long_waits.map((w) => h("li", {},
          h("span", {}, h("span", { class: "num", text: `${fmtHours(w.gap_hours)} h` }), " · ", w.subject),
          h("span", { class: "small" },
            h("a", { href: msgHref(w.waited_after), text: "waited" }), " → ",
            h("a", { href: msgHref(w.answered_by), text: "answered" })))))
      : h("p", { class: "muted small", text: "No reply gap in these threads was longer than 48 hours." }));
  const side = h("div", { class: "stack" },
    h("section", { class: "card" }, h("h2", { text: "Where it waits" }),
      h("dl", { class: "kv", style: { marginTop: "12px" } },
        h("dt", { text: "Median reply gap" }), h("dd", { class: "num", text: s.median_gap_hours === null ? "n/a" : `${fmtHours(s.median_gap_hours)} h` }),
        h("dt", { text: "Slowest 10% over" }), h("dd", { class: "num", text: s.p90_gap_hours === null ? "n/a" : `${fmtHours(s.p90_gap_hours)} h` }),
        h("dt", { text: "Waits over 48 h" }), h("dd", { class: "num" }, h("a", { href: procHref(p.process_id, "waits"), text: fmtInt(s.long_gaps) })),
        h("dt", { text: "Gaps measured" }), h("dd", { class: "num", text: fmtInt(s.gaps_measured) }))),
    h("section", { class: "card" }, h("h2", { text: "Who sends it" }),
      h("ul", { class: "list-plain", style: { marginTop: "8px" } },
        p.actors.senders.map(([who, n]) => h("li", {}, h("span", { text: who }), h("span", { class: "num muted", text: fmtInt(n) }))))),
    h("section", { class: "card" }, h("h2", { text: "Who receives it" }),
      h("ul", { class: "list-plain", style: { marginTop: "8px" } },
        p.actors.recipients.slice(0, 6).map(([who, n]) => h("li", {}, h("span", { text: who }), h("span", { class: "num muted", text: fmtInt(n) }))))));

  const page = h("div", { class: "stack" },
    h("a", { class: "crumb", href: "#/", text: "← All opportunities" }), header, formula,
    h("div", { class: "grid-2" }, evidence, side), waitsCard);
  if (params.get("focus") === "evidence") requestAnimationFrame(() => evidence.scrollIntoView({ block: "start" }));
  if (params.get("focus") === "waits") requestAnimationFrame(() => waitsCard.scrollIntoView({ block: "start" }));
  return page;
}

function fig(value, label) {
  return h("div", {}, h("div", { class: "fig-v num", text: value }), h("div", { class: "fig-l", text: label }));
}

function factor(value, label, sub, kind) {
  return h("div", { class: "factor" },
    h("div", { class: "fv num", text: value }), h("div", { class: "fl", text: label }),
    sub ? h("div", { class: "fs", text: sub }) : null, tag(kind));
}

function evidenceCard(d, p) {
  const list = h("div", {});
  const chips = h("div", { class: "filters", role: "group", "aria-label": "Filter evidence by signal" });
  const options = [["all", `All (${d.threads.reduce((n, g) => n + g.items.length, 0)})`],
    ...Object.entries(p.signals).map(([k, n]) => [k, `${SIGNAL_NAMES[k] || k} (${n})`])];
  let active = "all";
  const draw = () => {
    list.replaceChildren(...d.threads.map((g) => {
      const items = g.items.filter((i) => active === "all" || i.signal === active);
      if (!items.length) return null;
      return h("div", { class: "thread" }, h("div", { class: "thread-title", text: g.thread }),
        items.map((i) => h("a", { class: "quote", href: msgHref(i.message_id, i.quote) },
          h("q", { text: i.quote }),
          h("span", { class: "qmeta" }, h("span", { class: "sig", text: SIGNAL_NAMES[i.signal] || i.signal }),
            ` · ${fmtDate(i.date)} · ${i.sender || "unknown sender"} · ${i.message_id}`))));
    }).filter(Boolean));
    chips.querySelectorAll(".chip").forEach((c) => c.setAttribute("aria-pressed", String(c.dataset.k === active)));
  };
  options.forEach(([k, label]) => chips.append(h("button", { class: "chip", type: "button", "data-k": k, text: label,
    onclick: () => { active = k; draw(); } })));
  draw();
  return h("section", { class: "card", id: "evidence" },
    h("h2", { text: `Evidence: ${d.threads.length} threads` }),
    h("p", { class: "muted small", text: "Every quote below is verbatim from the message it links to. Click a quote to open the message with the passage highlighted." }),
    chips, list);
}

// --- message --------------------------------------------------------------------------
async function viewMessage(id, params) {
  const q = params.get("q");
  const d = await api(`/api/message?id=${enc(id)}` + (q ? `&quote=${enc(q)}` : ""));
  const people = (list) => list.length > 6 ? `${list.slice(0, 6).join(", ")} (+${list.length - 6} more)` : (list.join(", ") || "none");
  const notices = [];
  if (d.encoding === "quoted-printable") notices.push("This file is stored quoted-printable: lines end in \"=\" and some characters are encoded (\"=20\"). The text below is decoded, and quotes are matched against it. \"Raw file\" shows the stored form.");
  if (d.duplicate_of) notices.push(h("span", {}, "This file is a duplicate. Citations point to the canonical copy: ", h("a", { href: msgHref(d.duplicate_of), text: d.duplicate_of })));
  if (d.copies.length) notices.push(h("span", {}, "Identical copies elsewhere in the archive (not counted twice): ", ...d.copies.flatMap((c, i) => [i ? ", " : "", h("a", { href: msgHref(c), text: c })])));
  if (d.tables.length) notices.push(`Contains a table of ${fmtInt(d.tables[0].rows)} rows. The extraction model saw a condensed version; the full text is shown here.`);
  if (d.date_status !== "ok") notices.push(`The date header is unusable (${d.date_status}${d.date_raw ? `: "${d.date_raw}"` : ""}). This message counts as evidence but not toward monthly rates.`);
  const focus = d.highlights.find((x) => x.focus);
  if (q && !focus) notices.push("The requested quote was not found in this message.");

  const decoded = h("pre", { class: "body" }, ...markedBody(d.body, d.highlights));
  const raw = h("pre", { class: "body", hidden: true, text: d.raw });
  const tabDecoded = h("button", { class: "tab", type: "button", role: "tab", "aria-selected": "true", text: "Message (decoded)" });
  const tabRaw = h("button", { class: "tab", type: "button", role: "tab", "aria-selected": "false", text: `Raw file: corpus/${d.id}` });
  const select = (showRaw) => {
    raw.hidden = !showRaw; decoded.hidden = showRaw;
    tabRaw.setAttribute("aria-selected", String(showRaw)); tabDecoded.setAttribute("aria-selected", String(!showRaw));
  };
  tabDecoded.addEventListener("click", () => select(false));
  tabRaw.addEventListener("click", () => select(true));

  const main = h("section", { class: "card" },
    h("h1", { text: d.subject || "(no subject)" }),
    h("dl", { class: "kv", style: { marginTop: "14px" } },
      h("dt", { text: "From" }), h("dd", { text: d.sender || "unknown" }),
      h("dt", { text: "To" }), h("dd", { text: people(d.to) }),
      d.cc.length ? h("dt", { text: "Cc" }) : null, d.cc.length ? h("dd", { text: people(d.cc) }) : null,
      h("dt", { text: "Date" }), h("dd", { text: d.date || d.date_raw || "missing" }),
      h("dt", { text: "File" }), h("dd", { class: "num", text: `corpus/${d.id}` })),
    notices.map((n) => h("div", { class: "notice" }, n)),
    h("div", { class: "tabs", role: "tablist" }, tabDecoded, tabRaw), decoded, raw);

  const side = h("section", { class: "card" },
    h("h2", { text: d.cited_by.length ? "Cited as evidence for" : "Not cited in the report" }),
    h("div", { style: { marginTop: "8px" } }, d.cited_by.map((c) =>
      h("div", { class: "thread" },
        h("a", { class: "thread-title", href: procHref(c.process_id), text: c.process }),
        h("a", { class: "quote", href: msgHref(d.id, c.quote) }, h("q", { text: c.quote }),
          h("span", { class: "qmeta" }, h("span", { class: "sig", text: SIGNAL_NAMES[c.signal] || c.signal }),
            c.section === "quoted" ? " · found in the quoted part of this message" : ""))))));

  const back = h("a", { class: "crumb", href: "#/", text: "← Back", onclick: (e) => { if (history.length > 1) { e.preventDefault(); history.back(); } } });
  requestAnimationFrame(() => decoded.querySelector("mark.focus")?.scrollIntoView({ block: "center" }));
  return h("div", {}, back, h("div", { class: "grid-2" }, main, side));
}

function markedBody(body, highlights) {
  const out = [];
  let cursor = 0;
  for (const hl of highlights) {
    if (hl.start < cursor) continue; // overlapping citation: the earlier mark already covers it
    out.push(body.slice(cursor, hl.start));
    const mark = h("mark", { class: hl.focus ? "focus" : "", text: body.slice(hl.start, hl.end) });
    if (hl.process) withTip(mark, `Evidence for: ${hl.process}`);
    out.push(mark);
    cursor = hl.end;
  }
  out.push(body.slice(cursor));
  return out;
}

// --- artifacts --------------------------------------------------------------------------
function viewArtifacts(S) {
  const items = S.opportunities.filter((o) => o.artifact);
  return h("div", { class: "stack" },
    h("div", {}, h("h1", { text: "Ready-to-use artifacts" }),
      h("p", { class: "muted", text: `Drafted for the ${S.totals.draft_rule.charAt(0).toLowerCase()}${S.totals.draft_rule.slice(1)}. Every source in an artifact is a verified quote; every dollar figure comes from the report.` })),
    h("div", { class: "artifact-list" }, items.map((o) =>
      h("a", { class: "card artifact-card", href: `#/artifact/${enc(o.process_id)}` },
        h("div", { class: "muted small", text: `${artifactLabel(o.artifact)} · rank ${o.rank}` }),
        h("h2", { text: o.name, style: { margin: "4px 0 8px" } }),
        h("div", { class: "muted small", text: `${fmtMoney(o.dollars_month)} / month observed · ${fmtInt(o.occurrences)} occurrences` })))));
}

async function viewArtifact(id) {
  const d = await api(`/api/artifact?id=${enc(id)}`);
  return h("div", {},
    h("a", { class: "crumb", href: "#/artifacts", text: "← All artifacts" }),
    h("div", { class: "grid-2" },
      h("article", { class: "card doc" }, ...renderMarkdown(d.markdown)),
      h("aside", { class: "stack" },
        h("section", { class: "card" }, h("h2", { text: "About this draft" }),
          h("p", { class: "muted small", text: "Written by a model from code-verified facts, then checked by code: every [S] source must match a verified quote exactly, and every dollar figure must appear in the report. Steps marked \"Assumption\" need confirming by the team that owns the process." }),
          h("a", { href: procHref(id), text: "See the process and its evidence →" })))));
}

// Minimal, safe Markdown: headings, paragraphs, nested lists, checkboxes, tables, blockquotes,
// **bold**, `code`, and [Sn] source references that link to the cited message.
function renderMarkdown(md) {
  const lines = md.replace(/\r\n/g, "\n").split("\n");
  const sources = {};
  const srcRe = /^\s*[-*]\s*\[S(\d+)\]\s+(\S+?):?\s+(?:\([a-z_]+\)\s+)?"(.+)"\s*$/;
  lines.forEach((l) => { const m = l.match(srcRe); if (m) sources[m[1]] = { id: m[2], quote: m[3] }; });

  const inline = (text) => {
    const out = [];
    const re = /(\*\*[^*]+\*\*|`[^`]+`|\[S\d+\])/g;
    let last = 0, m;
    while ((m = re.exec(text))) {
      out.push(text.slice(last, m.index));
      const tok = m[0];
      if (tok.startsWith("**")) out.push(h("strong", { text: tok.slice(2, -2) }));
      else if (tok.startsWith("`")) out.push(h("code", { text: tok.slice(1, -1) }));
      else {
        const n = tok.slice(2, -1);
        const s = sources[n];
        out.push(s ? withTip(h("a", { class: "src", href: msgHref(s.id, s.quote), text: `S${n}` }), `"${s.quote}" (${s.id})`) : tok);
      }
      last = m.index + tok.length;
    }
    out.push(text.slice(last));
    return out;
  };

  const blocks = [];
  let i = 0;
  const isList = (l) => /^\s*([-*]|\d+\.)\s+/.test(l);
  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim()) { i++; continue; }
    const hm = line.match(/^(#{1,3})\s+(.*)$/);
    if (hm) { blocks.push(h(`h${hm[1].length}`, {}, ...inline(hm[2]))); i++; continue; }
    if (line.trim().startsWith("|")) {
      const rows = [];
      while (i < lines.length && lines[i].trim().startsWith("|")) rows.push(lines[i++]);
      const cells = (r) => r.trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim());
      const body = rows.filter((r, k) => !(k === 1 && /^[\s|:-]+$/.test(r)));
      blocks.push(h("table", {}, h("thead", {}, h("tr", {}, cells(body[0]).map((c) => h("th", {}, ...inline(c))))),
        h("tbody", {}, body.slice(1).map((r) => h("tr", {}, cells(r).map((c) => h("td", {}, ...inline(c))))))));
      continue;
    }
    if (line.trim().startsWith(">")) {
      const quote = [];
      while (i < lines.length && lines[i].trim().startsWith(">")) quote.push(lines[i++].trim().replace(/^>\s?/, ""));
      blocks.push(h("blockquote", {}, quote.filter((q) => q).map((q) => h("p", {}, ...inline(q)))));
      continue;
    }
    if (isList(line)) { const [el, next] = parseList(lines, i, inline); blocks.push(el); i = next; continue; }
    const para = [];
    while (i < lines.length && lines[i].trim() && !isList(lines[i]) && !/^(#{1,3})\s/.test(lines[i]) && !lines[i].trim().startsWith("|")) para.push(lines[i++].trim());
    blocks.push(h("p", {}, ...inline(para.join(" "))));
  }
  const sourcesHead = blocks.findIndex((b) => b.tagName === "H2" && b.textContent.trim() === "Sources");
  if (sourcesHead >= 0 && blocks[sourcesHead + 1]?.tagName === "UL") blocks[sourcesHead + 1].classList.add("sources");
  return blocks;
}

function parseList(lines, start, inline) {
  const indentOf = (l) => l.match(/^\s*/)[0].length;
  const baseIndent = indentOf(lines[start]);
  const ordered = /^\s*\d+\./.test(lines[start]);
  const list = h(ordered ? "ol" : "ul", {});
  let i = start, li = null;
  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim()) {
      const next = lines.slice(i + 1).find((l) => l.trim());
      if (next && indentOf(next) > baseIndent) { i++; continue; }
      if (next && indentOf(next) === baseIndent && /^\s*([-*]|\d+\.)\s+/.test(next)) { i++; continue; }
      break;
    }
    const indent = indentOf(line);
    if (indent < baseIndent) break;
    const item = line.match(/^\s*([-*]|\d+\.)\s+(.*)$/);
    if (item && indent === baseIndent) {
      let text = item[2];
      const box = text.match(/^\[( |x)\]\s+(.*)$/i);
      li = h("li", {});
      if (box) { li.append(box[1].trim() ? "☑ " : "☐ "); text = box[2]; }
      li.append(...inline(text));
      list.append(li);
      i++;
    } else if (item && li) {
      const [sub, next] = parseList(lines, i, inline);
      li.append(sub);
      i = next;
    } else if (line.trim().startsWith(">") && li) {
      const quote = [];
      while (i < lines.length && lines[i].trim().startsWith(">")) quote.push(lines[i++].trim().replace(/^>\s?/, ""));
      li.append(h("blockquote", {}, quote.filter((q) => q).map((q) => h("p", {}, ...inline(q)))));
    } else if (li) {
      li.append(" ", ...inline(line.trim()));
      i++;
    } else break;
  }
  return [list, i];
}

// --- method -------------------------------------------------------------------------------
function viewMethod(S) {
  const c = S.coverage, r = S.run, diag = S.diagnostics;
  const step = (text, kind) => h("li", {}, text, kind === "code" ? h("span", { class: "badge tag-code", text: "Code" })
    : h("span", { class: "badge tag-model", text: kind }));
  return h("div", { class: "stack" },
    h("div", {}, h("h1", { text: "Method & evidence" }), h("p", { class: "muted", text: S.scope.statement })),
    h("section", { class: "card" }, h("h2", { text: "How the analysis ran" }),
      h("ol", { class: "steps", style: { marginTop: "10px" } },
        step(`Read all ${fmtInt(S.corpus.files)} files: parse, decode, remove ${S.corpus.duplicates} duplicates, group ${fmtInt(S.corpus.threads)} threads.`, "code"),
        step(`Split the ${fmtInt(c.messages_in_batches)} unique messages into ${c.batches} batches, keeping each thread together.`, "code"),
        step("Read every batch and record evidence of recurring work, each with a verbatim quote.", "Model: Haiku"),
        step(`Check every quote word for word against its message: ${fmtInt(c.observations_accepted)} accepted, ${c.observations_rejected} rejected.`, "code"),
        step(`Merge the evidence labels into processes, ${c.consolidation_runs || 1} times independently; code keeps the grouping that agrees most with the others and scores each process's stability.`, "Model: Sonnet"),
        step("Estimate the time per occurrence and the automatable share on fixed scales, several times independently; code takes the median.", "Model: Sonnet"),
        step("Count occurrences and reply gaps; compute hours and dollars; re-verify every citation before writing the report.", "code"),
        step("Draft an SOP, checklist or template for each top opportunity; code checks every source and dollar figure in it.", "Model: Sonnet"))),
    h("div", { class: "grid-2" },
      h("section", { class: "card" }, h("h2", { text: "Judgment calls the figures rely on" }),
        h("p", { class: "muted small", text: "Minutes per occurrence and the automatable share are model estimates: the median of independent runs, with their range in brackets where they differed. They cannot be checked against the archive; every dollar figure scales with them." }),
        h("table", { style: { marginTop: "10px" } },
          h("thead", {}, h("tr", {}, h("th", { text: "Process" }), h("th", { class: "r", text: "Min" }), h("th", { class: "r", text: "Share" }))),
          h("tbody", {}, S.processes.map((p) => withTip(h("tr", { onclick: () => { location.hash = procHref(p.process_id); } },
            h("td", { text: p.name }),
            h("td", { class: "r num", text: withRange(p.minutes_per_occurrence, estimateOf(p).minutes_range, String) }),
            h("td", { class: "r num", text: withRange(p.automation_share, estimateOf(p).share_range, fmtPct) })),
            p.estimate_rationale))))),
      h("div", { class: "stack" },
        h("section", { class: "card" }, h("h2", { text: "Run log (all runs)" }),
          h("p", { class: "muted small", text: "Model calls recorded in work/logs/run.jsonl, including cached re-runs that made none." }),
          h("ul", { class: "list-plain", style: { marginTop: "8px" } },
            Object.entries(r.calls_by_step_and_model).map(([k, n]) => h("li", {}, h("span", { text: k }), h("span", { class: "num", text: fmtInt(n) }))),
            h("li", {}, h("span", { text: "Failed model calls" }), h("span", { class: "num", text: fmtInt(r.failed_calls) })),
            h("li", {}, h("span", { text: "Batches needing a retry" }), h("span", { class: "num", text: fmtInt(c.batches_with_retries) })))),
        h("section", { class: "card" }, h("h2", { text: "Data quality" }),
          h("ul", { class: "list-plain", style: { marginTop: "8px" } },
            h("li", {}, h("span", { text: "Duplicates removed" }), h("span", { class: "num", text: fmtInt(S.corpus.duplicates) })),
            ...S.corpus.undated.map((id) => h("li", {}, h("span", { text: "Unusable date" }), h("a", { href: msgHref(id), text: id }))),
            h("li", {}, h("span", { text: "Evidence not mapped to a process" }), h("span", { class: "num", text: fmtInt(diag.unmapped_observations) })),
            h("li", {}, h("span", { text: "Labels judged not recurring work" }), h("span", { class: "num", text: fmtInt(diag.unmapped_labels.length) })))))));
}

// --- router -----------------------------------------------------------------------------------
async function render() {
  const raw = location.hash.slice(1) || "/";
  const [path, query = ""] = raw.split("?");
  const parts = path.split("/").filter(Boolean).map(decodeURIComponent);
  const params = new URLSearchParams(query);
  const section = parts[0] === "artifacts" || parts[0] === "artifact" ? "artifacts" : parts[0] === "method" ? "method" : "overview";
  document.querySelectorAll("[data-nav]").forEach((a) => a.classList.toggle("active", a.dataset.nav === section));
  tooltip.hidden = true;
  try {
    const S = await api("/api/summary");
    let view;
    if (parts[0] === "process") view = await viewProcess(parts[1], params);
    else if (parts[0] === "message") view = await viewMessage(parts[1], params);
    else if (parts[0] === "artifact") view = await viewArtifact(parts[1]);
    else if (parts[0] === "artifacts") view = viewArtifacts(S);
    else if (parts[0] === "method") view = viewMethod(S);
    else view = viewOverview(S);
    app.replaceChildren(view);
    if (!query.includes("q=") && !query.includes("focus=")) window.scrollTo(0, 0);
  } catch (err) {
    app.replaceChildren(h("div", { class: "card" }, h("h2", { text: "Not found" }),
      h("p", { class: "muted", text: String(err.message || err) }), h("a", { href: "#/", text: "Back to the overview" })));
  }
}

function initTheme() {
  const saved = localStorage.getItem("theme");
  if (saved) document.documentElement.dataset.theme = saved;
  document.getElementById("theme-toggle").addEventListener("click", () => {
    const dark = document.documentElement.dataset.theme
      ? document.documentElement.dataset.theme === "dark"
      : matchMedia("(prefers-color-scheme: dark)").matches;
    const next = dark ? "light" : "dark";
    document.documentElement.dataset.theme = next;
    localStorage.setItem("theme", next);
  });
}

initTheme();
window.addEventListener("hashchange", render);
render();
