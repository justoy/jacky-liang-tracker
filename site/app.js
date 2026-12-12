(() => {
  "use strict";
  const DATA = window.TRACKER_DATA;
  const REPO_URL = "https://github.com/justoy/jacky-liang-tracker";
  const SITE_URL = "https://justoy.github.io/jacky-liang-tracker/";

  const STATES = {
    AL: ["阿拉巴马", "Alabama"], AK: ["阿拉斯加", "Alaska"], AS: ["美属萨摩亚", "American Samoa"], AZ: ["亚利桑那", "Arizona"],
    AR: ["阿肯色", "Arkansas"], CA: ["加利福尼亚", "California"], CO: ["科罗拉多", "Colorado"], CT: ["康涅狄格", "Connecticut"],
    DE: ["特拉华", "Delaware"], DC: ["华盛顿特区", "District of Columbia"], FL: ["佛罗里达", "Florida"], GA: ["佐治亚", "Georgia"],
    GU: ["关岛", "Guam"], HI: ["夏威夷", "Hawaii"], ID: ["爱达荷", "Idaho"], IL: ["伊利诺伊", "Illinois"], IN: ["印第安纳", "Indiana"],
    IA: ["艾奥瓦", "Iowa"], KS: ["堪萨斯", "Kansas"], KY: ["肯塔基", "Kentucky"], LA: ["路易斯安那", "Louisiana"], ME: ["缅因", "Maine"],
    MD: ["马里兰", "Maryland"], MA: ["马萨诸塞", "Massachusetts"], MI: ["密歇根", "Michigan"], MN: ["明尼苏达", "Minnesota"],
    MS: ["密西西比", "Mississippi"], MO: ["密苏里", "Missouri"], MT: ["蒙大拿", "Montana"], NE: ["内布拉斯加", "Nebraska"],
    NV: ["内华达", "Nevada"], NH: ["新罕布什尔", "New Hampshire"], NJ: ["新泽西", "New Jersey"], NM: ["新墨西哥", "New Mexico"],
    NY: ["纽约", "New York"], NC: ["北卡罗来纳", "North Carolina"], ND: ["北达科他", "North Dakota"], MP: ["北马里亚纳", "Northern Mariana Islands"],
    OH: ["俄亥俄", "Ohio"], OK: ["俄克拉何马", "Oklahoma"], OR: ["俄勒冈", "Oregon"], PA: ["宾夕法尼亚", "Pennsylvania"],
    PR: ["波多黎各", "Puerto Rico"], RI: ["罗得岛", "Rhode Island"], SC: ["南卡罗来纳", "South Carolina"], SD: ["南达科他", "South Dakota"],
    TN: ["田纳西", "Tennessee"], TX: ["得克萨斯", "Texas"], UT: ["犹他", "Utah"], VT: ["佛蒙特", "Vermont"], VI: ["美属维尔京群岛", "U.S. Virgin Islands"],
    VA: ["弗吉尼亚", "Virginia"], WA: ["华盛顿州", "Washington"], WV: ["西弗吉尼亚", "West Virginia"], WI: ["威斯康星", "Wisconsin"], WY: ["怀俄明", "Wyoming"],
  };

  const T = {
    zh: {
      title: "他们为梁杰财发声了吗？",
      lede: "2026年11月25日，42岁的华人移民厨师梁杰财（Jie Cai “Jacky” Liang）下班乘坐纽约地铁回家途中，遭三名青少年殴打，12月4日不治身亡。本站追踪全美联邦参议员、众议员和州长是否就此事公开发声，并附上原始链接，方便大家查询并督促自己选区的民选官员表态。",
      updated: "数据更新于",
      findTitle: "查找我的议员和州长",
      findHint: "输入你的5位邮编（ZIP），查看代表你的联邦参议员、众议员和州长是否已经发声。",
      findBtn: "查找",
      browseTitle: "全部名单",
      searchPh: "搜索姓名 / 州 / 邮编…",
      methodTitle: "说明与方法",
      methodBody: `<ul>
        <li><b>覆盖范围：</b>第119届国会全部参议员、众议员（含无投票权代表）以及50位州长。</li>
        <li><b>“已公开发声”</b>：我们找到了可核实的公开表态，渠道包括 X/Twitter、Facebook、Instagram、官方新闻稿、国会发言、集会讲话、媒体采访等。每条都附有链接；“媒体转述”表示原始帖子未能直接打开，引用的是可信媒体的报道。</li>
        <li><b>“尚未找到公开声明”</b>：只表示我们暂时没有检索到，不等于对方一定沉默。如果你看到了遗漏的声明，欢迎提供链接。</li>
        <li>数据由 AI 助手每日检索更新（关键词搜索、新闻报道、议员官网新闻稿扫描），议员名单来自 <a href="https://github.com/unitedstates/congress-legislators" target="_blank" rel="noopener">unitedstates/congress-legislators</a>，邮编与选区对应来自美国人口普查局。</li>
        <li>一个邮编可能横跨多个众议院选区，请以 <a href="https://www.house.gov/representatives/find-your-representative" target="_blank" rel="noopener">house.gov</a> 查询结果为准。</li>
        <li>请文明、理性地联系议员办公室。我们的诉求是：公开谴责暴力、为华人和亚裔社区发声、推动公共安全。</li>
      </ul>`,
      footer: "愿梁杰财安息。Rest in peace, Jacky.",
      statAll: "全部", Senator: "参议员", Representative: "众议员", Governor: "州长",
      spokeOf: (a, b) => `${a}<small> / ${b} 已发声</small>`,
      allStates: "所有州", allOffices: "所有职位", allParties: "所有党派",
      Democrat: "民主党", Republican: "共和党", Independent: "无党派",
      stAll: "全部", stSpoke: "已公开发声", stNone: "尚未找到公开声明",
      badgeSpoke: "✅ 已公开发声", badgeNone: "尚未找到公开声明",
      count: (n) => `显示 ${n} 人`,
      district: (d) => (d === 0 ? "全州选区" : `第${d}选区`),
      delegate: "代表",
      viaNews: "媒体转述", source: "原始链接", report: "报道",
      btnPost: "在 X 上 @TA 发声", btnThank: "在 X 上感谢TA", btnContact: "联系办公室", btnCall: "致电", btnLetter: "复制邮件模板", btnReport: "我看到TA发声了", btnError: "数据有误？",
      feedback: `发现数据有误，或看到网站上遗漏的声明？请到 <a href="{issues}" target="_blank" rel="noopener">GitHub Issues</a> 反馈：<a href="{err}" target="_blank" rel="noopener">报告错误</a> · <a href="{miss}" target="_blank" rel="noopener">提供遗漏的声明</a>。每张卡片下方也有反馈按钮。`,
      shareTitle: "分享本站", shareHint: "扫码或复制链接，转发给亲友和社区群，一起督促民选官员发声。", copyLink: "复制链接", linkCopied: "链接已复制",
      copied: "已复制邮件模板，可粘贴到议员官网的联系表格中",
      zipBad: "请输入5位数字邮编", zipNone: "找不到该邮编对应的选区，请到 house.gov 查询。",
      zipMulti: "该邮编横跨多个众议院选区，请在 house.gov 确认你所在的选区。",
      loading: "加载中…",
    },
    en: {
      title: "Did they speak up for Jacky Liang?",
      lede: "On November 25, 2026, Jie Cai “Jacky” Liang (梁杰财), a 42-year-old immigrant chef, was beaten by three teenagers on the New York City subway on his way home from work. He died on December 4. This site tracks whether every U.S. Senator, Representative and Governor has publicly spoken out — with links to what they said — so you can check on your own elected officials and ask them to speak up.",
      updated: "Data updated",
      findTitle: "Find my officials",
      findHint: "Enter your 5-digit ZIP code to see whether your Senators, Representative and Governor have spoken out.",
      findBtn: "Find",
      browseTitle: "All officials",
      searchPh: "Search name / state / ZIP…",
      methodTitle: "About & methodology",
      methodBody: `<ul>
        <li><b>Coverage:</b> every member of the 119th Congress (Senators, Representatives and non-voting Delegates) and all 50 state Governors.</li>
        <li><b>“Spoke publicly”</b> means we found a verifiable public statement — on X/Twitter, Facebook, Instagram, a press release, a floor speech, a rally, a media interview, etc. Every entry links to its source; “via news report” means the original post could not be opened directly and we cite credible media coverage instead.</li>
        <li><b>“No public statement found”</b> only means we have not found one yet — not necessarily that the official stayed silent. If you know of a statement we missed, please send us the link.</li>
        <li>Data is refreshed daily by an AI agent (keyword search, news coverage and a scan of official press-release pages). Rosters come from <a href="https://github.com/unitedstates/congress-legislators" target="_blank" rel="noopener">unitedstates/congress-legislators</a>; ZIP-to-district data from the U.S. Census Bureau.</li>
        <li>A ZIP code can span several congressional districts; confirm yours at <a href="https://www.house.gov/representatives/find-your-representative" target="_blank" rel="noopener">house.gov</a>.</li>
        <li>Please be respectful when contacting offices. Our ask: publicly condemn the violence, stand with Chinese and Asian American communities, and support public safety for everyone.</li>
      </ul>`,
      footer: "Rest in peace, Jacky. 愿梁杰财安息。",
      statAll: "All officials", Senator: "Senators", Representative: "Representatives", Governor: "Governors",
      spokeOf: (a, b) => `${a}<small> / ${b} spoke</small>`,
      allStates: "All states", allOffices: "All offices", allParties: "All parties",
      Democrat: "Democrat", Republican: "Republican", Independent: "Independent",
      stAll: "All", stSpoke: "Spoke publicly", stNone: "No public statement found",
      badgeSpoke: "✅ Spoke publicly", badgeNone: "No public statement found",
      count: (n) => `Showing ${n}`,
      district: (d) => (d === 0 ? "At-large" : `District ${d}`),
      delegate: "Delegate",
      viaNews: "via news report", source: "source", report: "report",
      btnPost: "Ask on X", btnThank: "Thank on X", btnContact: "Contact office", btnCall: "Call", btnLetter: "Copy letter", btnReport: "I saw a statement", btnError: "Report error",
      feedback: `Spotted an error, or a statement we missed? Please tell us on <a href="{issues}" target="_blank" rel="noopener">GitHub Issues</a>: <a href="{err}" target="_blank" rel="noopener">report an error</a> · <a href="{miss}" target="_blank" rel="noopener">submit a missing statement</a>. Every card also has a feedback button.`,
      shareTitle: "Share this site", shareHint: "Scan or copy the link and share it with friends and community groups.", copyLink: "Copy link", linkCopied: "Link copied",
      copied: "Letter copied — paste it into the official's contact form",
      zipBad: "Please enter a 5-digit ZIP code", zipNone: "No district found for this ZIP. Please check house.gov.",
      zipMulti: "This ZIP spans more than one congressional district — confirm yours at house.gov.",
      loading: "Loading…",
    },
  };
  const OFFICE_SINGULAR_ZH = { Senator: "参议员", Representative: "众议员", Governor: "州长" };
  const TERRITORIES = new Set(["AS", "DC", "GU", "MP", "PR", "VI"]);

  let lang = localStorage.getItem("jl-lang") || "zh";
  let statusFilter = "all";
  const t = (k) => T[lang][k];
  const $ = (s) => document.querySelector(s);
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const stmts = (o) => DATA.statements[o.id] || [];
  const spoke = (o) => stmts(o).length > 0;
  const partyCode = (p) => (p || "").charAt(0).toUpperCase();
  const stateName = (s) => (STATES[s] ? STATES[s][lang === "zh" ? 0 : 1] : s);
  const officeOrder = { Senator: 0, Representative: 1, Governor: 2 };

  function title(o) {
    if (lang === "zh") return o.office === "Representative" && TERRITORIES.has(o.state) ? t("delegate") : OFFICE_SINGULAR_ZH[o.office];
    if (o.office === "Representative") return TERRITORIES.has(o.state) ? "Delegate" : "Rep.";
    return o.office === "Senator" ? "Sen." : "Gov.";
  }
  function where(o) {
    const s = stateName(o.state);
    return o.office === "Representative" && !TERRITORIES.has(o.state) ? `${s} · ${t("district")(o.district)}` : s;
  }
  function xIntent(text) { return "https://x.com/intent/tweet?text=" + encodeURIComponent(text); }
  function askText(o) {
    const h = o.x ? "@" + o.x : `${o.office === "Governor" ? "Gov." : o.office === "Senator" ? "Sen." : "Rep."} ${o.name}`;
    return `${h} Jacky Liang (梁杰财), an immigrant chef, was beaten to death on the NYC subway on his way home from work. As your constituent, I ask you to publicly condemn this violence and stand with the Chinese & Asian American community. #JusticeForJacky`;
  }
  function thankText(o) {
    const h = o.x ? "@" + o.x : o.name;
    return `Thank you ${h} for speaking up for Jacky Liang (梁杰财). Chinese & Asian American communities see who stands with us. #JusticeForJacky`;
  }
  function letterText(o) {
    const salut = o.office === "Governor" ? "Governor" : o.office === "Senator" ? "Senator" : TERRITORIES.has(o.state) ? "Delegate" : "Representative";
    return `Dear ${salut} ${o.last},

I am your constituent (ZIP: _____). On November 25, 2026, Jie Cai "Jacky" Liang, a 42-year-old immigrant chef, was brutally beaten by three teenagers on the New York City subway on his way home from work. He died of his injuries on December 4. His death has devastated Chinese American and Asian American communities across the country.

I have not seen a public statement from you about Jacky's death. I respectfully ask you to publicly condemn this violence, stand with the Chinese and Asian American community, and support measures that keep everyone safe on their way home.

Sincerely,
[Your name]
[Your address]`;
  }

  function officialLabel(o) {
    const pre = o.office === "Governor" ? "Gov." : o.office === "Senator" ? "Sen." : TERRITORIES.has(o.state) ? "Del." : "Rep.";
    const loc = o.office === "Representative" && !TERRITORIES.has(o.state) ? `${o.state}-${o.district === 0 ? "AL" : o.district}` : o.state;
    return `${pre} ${o.name} (${loc})`;
  }
  function issueUrl(template, o) {
    const q = new URLSearchParams({ template });
    if (o) {
      q.set("official", officialLabel(o));
      q.set("title", (template === "data-error.yml" ? "[数据有误 Data error] " : "[遗漏声明 Missing statement] ") + officialLabel(o));
    }
    return `${REPO_URL}/issues/new?${q}`;
  }

  function card(o) {
    const s = stmts(o);
    const isSpoke = s.length > 0;
    const pc = partyCode(o.party);
    const avatar = o.photo
      ? `<img class="avatar" loading="lazy" src="${esc(o.photo)}" alt="" onerror="this.replaceWith(Object.assign(document.createElement('div'),{className:'avatar',textContent:'${esc(o.last.charAt(0))}'}))">`
      : `<div class="avatar">${esc(o.last.charAt(0))}</div>`;
    const list = s.map((x) => {
      let host = "";
      try { host = new URL(x.url).hostname.replace(/^www\./, ""); } catch (e) { /* ignore */ }
      return `<li class="stmt">
        <div class="src"><span>${esc(x.date)}</span><span>${esc(x.platform)}</span>${x.confidence === "medium" ? `<span>${t("viaNews")}</span>` : ""}</div>
        ${x.quote ? `<q>${esc(x.quote)}</q>` : ""}
        <div class="src"><a href="${esc(x.url)}" target="_blank" rel="noopener">${t("source")}: ${esc(host)} ↗</a>${x.source_url && x.source_url !== x.url ? `<a href="${esc(x.source_url)}" target="_blank" rel="noopener">${t("report")} ↗</a>` : ""}</div>
      </li>`;
    }).join("");
    const actions = [];
    if (isSpoke) {
      actions.push(`<a class="btn thanks" target="_blank" rel="noopener" href="${esc(xIntent(thankText(o)))}">${t("btnThank")}</a>`);
    } else {
      actions.push(`<a class="btn primary" target="_blank" rel="noopener" href="${esc(xIntent(askText(o)))}">${t("btnPost")}</a>`);
      if (o.contact) actions.push(`<a class="btn" target="_blank" rel="noopener" href="${esc(o.contact)}">${t("btnContact")}</a>`);
      if (o.phone) actions.push(`<a class="btn" href="tel:${esc(o.phone.replace(/[^\d+]/g, ""))}">${t("btnCall")} ${esc(o.phone)}</a>`);
      actions.push(`<button class="btn" type="button" data-letter="${esc(o.id)}">${t("btnLetter")}</button>`);
    }
    actions.push(`<a class="btn subtle" target="_blank" rel="noopener" href="${esc(issueUrl(isSpoke ? "data-error.yml" : "missing-statement.yml", o))}">${isSpoke ? t("btnError") : t("btnReport")}</a>`);
    return `<article class="card ${isSpoke ? "spoke" : "none"}">
      <div class="who">${avatar}<div>
        <h3>${esc(title(o))} ${esc(o.name)}${pc ? `<span class="party ${pc}">${pc}</span>` : ""}</h3>
        <div class="meta">${esc(where(o))}${o.x ? ` · <a href="https://x.com/${esc(o.x)}" target="_blank" rel="noopener">@${esc(o.x)}</a>` : ""}</div>
      </div></div>
      <span class="badge ${isSpoke ? "spoke" : "none"}">${isSpoke ? t("badgeSpoke") : t("badgeNone")}</span>
      ${isSpoke ? `<ul class="stmts">${list}</ul>` : ""}
      <div class="actions">${actions.join("")}</div>
    </article>`;
  }

  function renderStats() {
    const groups = [["statAll", DATA.officials], ...["Senator", "Representative", "Governor"].map((k) => [k, DATA.officials.filter((o) => o.office === k)])];
    $("#stats").innerHTML = groups.map(([k, arr]) => {
      const n = arr.filter(spoke).length;
      return `<div class="stat"><div class="label">${t(k)}</div><div class="num">${T[lang].spokeOf(n, arr.length)}</div><div class="bar"><i style="width:${arr.length ? (100 * n) / arr.length : 0}%"></i></div></div>`;
    }).join("");
  }

  function fillSelect(sel, allLabel, values, labelFn) {
    const cur = sel.value;
    sel.innerHTML = `<option value="">${esc(allLabel)}</option>` + values.map((v) => `<option value="${esc(v)}">${esc(labelFn(v))}</option>`).join("");
    sel.value = cur;
  }

  function renderFilters() {
    const states = [...new Set(DATA.officials.map((o) => o.state))].sort((a, b) => stateName(a).localeCompare(stateName(b), lang === "zh" ? "zh" : "en"));
    fillSelect($("#f-state"), t("allStates"), states, (s) => `${stateName(s)} (${s})`);
    fillSelect($("#f-office"), t("allOffices"), ["Senator", "Representative", "Governor"], (k) => t(k));
    fillSelect($("#f-party"), t("allParties"), ["Democrat", "Republican", "Independent"], (k) => t(k));
    $("#q").placeholder = t("searchPh");
  }

  function filtered() {
    let q = $("#q").value.trim().toLowerCase();
    // A 5-digit query is treated as a ZIP code: show that ZIP's senators, representatives and governor.
    let zipDistricts = null;
    if (/^\d{5}$/.test(q)) {
      if (!window.ZIP_INDEX) { loadZipIndex().then(renderGrid); return []; }
      zipDistricts = window.ZIP_INDEX[q] || [];
      q = "";
    }
    const st = $("#f-state").value, off = $("#f-office").value, party = $("#f-party").value;
    return DATA.officials.filter((o) => {
      if (zipDistricts) {
        const states = zipDistricts.map((d) => d.split("-")[0]);
        if (!states.includes(o.state)) return false;
        if (o.office === "Representative" && !zipDistricts.includes(`${o.state}-${o.district}`)) return false;
      }
      if (st && o.state !== st) return false;
      if (off && o.office !== off) return false;
      if (party && o.party !== party) return false;
      if (q) {
        const hay = `${o.name} ${o.state} ${STATES[o.state] ? STATES[o.state].join(" ") : ""} ${o.x || ""} ${o.office} ${o.district ?? ""} ${OFFICE_SINGULAR_ZH[o.office]}`.toLowerCase();
        if (!q.split(/\s+/).every((w) => hay.includes(w))) return false;
      }
      return true;
    });
  }

  function renderGrid() {
    const base = filtered();
    const nSpoke = base.filter(spoke).length;
    const chips = [["all", t("stAll"), base.length], ["spoke", t("stSpoke"), nSpoke], ["none", t("stNone"), base.length - nSpoke]];
    $("#status-chips").innerHTML = chips.map(([k, label, n]) => `<button type="button" class="chip ${statusFilter === k ? "on" : ""}" data-status="${k}">${esc(label)} (${n})</button>`).join("");
    const rows = base.filter((o) => statusFilter === "all" || (statusFilter === "spoke") === spoke(o));
    rows.sort((a, b) => (spoke(b) - spoke(a)) || stateName(a.state).localeCompare(stateName(b.state)) || officeOrder[a.office] - officeOrder[b.office] || (a.district ?? 0) - (b.district ?? 0) || a.name.localeCompare(b.name));
    $("#count").textContent = t("count")(rows.length);
    $("#grid").innerHTML = rows.map(card).join("");
  }

  let zipIndexPromise = null;
  let zipRequest = 0;
  function loadZipIndex() {
    if (window.ZIP_INDEX) return Promise.resolve(window.ZIP_INDEX);
    return zipIndexPromise || (zipIndexPromise = new Promise((resolve, reject) => {
      const s = document.createElement("script");
      s.src = "zip.js";
      s.onload = () => resolve(window.ZIP_INDEX);
      s.onerror = reject;
      document.head.appendChild(s);
    }));
  }

  async function lookupZip(zip) {
    const out = $("#zip-result");
    if (!/^\d{5}$/.test(zip)) { out.innerHTML = `<p class="note">${t("zipBad")}</p>`; return; }
    out.innerHTML = `<p class="note">${t("loading")}</p>`;
    const req = ++zipRequest;
    const idx = await loadZipIndex();
    if (req !== zipRequest) return;
    const districts = idx[zip];
    if (!districts) { out.innerHTML = `<p class="note">${t("zipNone")}</p>`; return; }
    const states = [...new Set(districts.map((d) => d.split("-")[0]))];
    const people = DATA.officials.filter((o) => {
      if (!states.includes(o.state)) return false;
      if (o.office !== "Representative") return true;
      return districts.includes(`${o.state}-${o.district}`);
    });
    people.sort((a, b) => officeOrder[a.office] - officeOrder[b.office]);
    const multi = districts.length > 1 ? `<p class="note">${t("zipMulti")} (${districts.join(", ")})</p>` : "";
    out.innerHTML = `${multi}<div class="subgrid">${people.map(card).join("")}</div>`;
    history.replaceState(null, "", `#zip=${zip}`);
  }

  function toast(msg) {
    const el = $("#toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toast.timer);
    toast.timer = setTimeout(() => el.classList.remove("show"), 2600);
  }

  function applyLang() {
    document.documentElement.lang = lang === "zh" ? "zh-CN" : "en";
    document.querySelectorAll("[data-i18n]").forEach((el) => { el.textContent = t(el.dataset.i18n); });
    document.querySelectorAll("[data-i18n-html]").forEach((el) => { el.innerHTML = t(el.dataset.i18nHtml); });
    $("#lang-toggle").textContent = lang === "zh" ? "English" : "中文";
    $("#updated").textContent = DATA.updated;
    $("#feedback").innerHTML = t("feedback").replace("{issues}", `${REPO_URL}/issues`).replace("{err}", issueUrl("data-error.yml")).replace("{miss}", issueUrl("missing-statement.yml"));
    $("#site-url").textContent = SITE_URL;
    renderStats();
    renderFilters();
    renderGrid();
    const z = $("#zip").value.trim();
    if (z) lookupZip(z);
  }

  document.addEventListener("click", async (e) => {
    const chip = e.target.closest("[data-status]");
    if (chip) { statusFilter = chip.dataset.status; renderGrid(); return; }
    if (e.target.closest("#copy-link")) {
      try { await navigator.clipboard.writeText(SITE_URL); toast(t("linkCopied")); } catch (err) { window.prompt("Copy:", SITE_URL); }
      return;
    }
    const letter = e.target.closest("[data-letter]");
    if (letter) {
      const o = DATA.officials.find((x) => x.id === letter.dataset.letter);
      try { await navigator.clipboard.writeText(letterText(o)); toast(t("copied")); }
      catch (err) { window.prompt("Copy:", letterText(o)); }
    }
  });
  $("#lang-toggle").addEventListener("click", () => { lang = lang === "zh" ? "en" : "zh"; localStorage.setItem("jl-lang", lang); applyLang(); });
  ["#q", "#f-state", "#f-office", "#f-party"].forEach((s) => $(s).addEventListener("input", renderGrid));
  $("#zip-form").addEventListener("submit", (e) => { e.preventDefault(); lookupZip($("#zip").value.trim()); });

  const m = location.hash.match(/zip=(\d{5})/);
  if (m) $("#zip").value = m[1];
  applyLang();
})();
