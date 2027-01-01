// The same Markdown subset as tools/site_build.py, for the instant preview. tools/test_editor.py compares the two
// on every content file, so change both together.
const esc = v => String(v).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#x27;" }[c]));

function inline(text) {
  const codes = [], maths = [];
  text = text.replace(/`([^`]+)`/g, (_, c) => "\x00" + (codes.push(c) - 1) + "\x00");
  text = text.replace(/\\\((.+?)\\\)/g, m => "\x01" + (maths.push(m) - 1) + "\x01");
  text = esc(text).replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  text = text.replace(/\[([^\]]+)\]\((https:\/\/[^)\s]+|[\p{L}\p{N}_./#-]+)\)/gu, '<a href="$2">$1</a>');
  text = text.replace(/\x01(\d+)\x01/g, (_, i) => esc(maths[+i]));
  return text.replace(/\x00(\d+)\x00/g, (_, i) => "<code>" + esc(codes[+i]) + "</code>");
}

function diagram(lines) {
  const rows = lines.filter(l => l.trim()).map(line => '<div class="chain-row">' + line.split(" > ").map(part => {
    part = part.trim();
    const kind = { "!": " bad", "+": " good", "?": " plan" }[part.slice(0, 1)] || "";
    const rest = part.slice(kind ? 1 : 0), at = rest.indexOf("|");
    const title = at < 0 ? rest : rest.slice(0, at), detail = at < 0 ? "" : rest.slice(at + 1);
    return '<span class="bx' + kind + '"><b>' + esc(title.trim()) + "</b>" + (detail ? "<small>" + esc(detail.trim()) + "</small>" : "") + "</span>";
  }).join('<i aria-hidden="true"></i>') + "</div>");
  return '<div class="dg">' + rows.join("") + "</div>";
}

const TEX_TOKEN = /\\(?:overset|stackrel)\{(?:[^{}]|\{[^{}]*\})*\}\{(?:=|\\l[e]q?|\\ge[q]?)\}|\\(?:begin|end)\{[^}]*\}|\\left(?![a-zA-Z])|\\right(?![a-zA-Z])|\\\\|\\\{|\\\}|\\[a-zA-Z]+|\\.|./gsu;

function alignChain(tex) {
  const tag = tex.match(/\s*\\tag\{[^}]*\}/);
  const body = tag ? tex.split(tag[0]).join("") : tex;
  if ([...body.replace(/\\[a-zA-Z]+|[{}_^\s]/g, "")].length < 80) return tex;
  let depth = 0, chains = [], chain = [];
  for (const match of body.matchAll(TEX_TOKEN)) {
    const token = match[0];
    if (["{", "(", "[", "\\{", "\\left"].includes(token) || token.startsWith("\\begin")) depth++;
    else if (["}", ")", "]", "\\}", "\\right"].includes(token) || token.startsWith("\\end")) depth--;
    if (depth) continue;
    if (["=", "\\le", "\\ge", "\\leq", "\\geq"].includes(token) || token.startsWith("\\overset") || token.startsWith("\\stackrel")) chain.push(match.index);
    else if ([",", ";", "\\quad", "\\qquad", "\\iff", "\\Longrightarrow", "\\Rightarrow", "\\implies"].includes(token)) { chains.push(chain); chain = []; }
    else if (token === "&" || token === "\\\\") return tex;
  }
  chains.push(chain);
  const many = chains.filter(c => c.length > 1);
  const breaks = many.flatMap(c => c.slice(1)).sort((a, b) => a - b), first = many.map(c => c[0]).sort((a, b) => a - b);
  if (first.length !== 1) return tex;
  let out = "", position = 0;
  for (const place of [first[0], ...breaks]) {
    out += body.slice(position, place).trimEnd() + (place === first[0] ? " &" : " \\\\\n&");
    position = place;
  }
  return "\\begin{aligned}\n" + out + body.slice(position) + "\n\\end{aligned}" + (tag ? tag[0] : "");
}

function table(head, rows) {
  return '<div class="scroll"><table><thead><tr>' + head.map(h => "<th>" + inline(h) + "</th>").join("") + "</tr></thead><tbody>"
    + rows.map(row => "<tr>" + row.map(c => "<td>" + inline(c) + "</td>").join("") + "</tr>").join("") + "</tbody></table></div>";
}

function markdown(source) {
  const out = [], lines = source.split("\n");
  const until = (from, test) => { for (let j = from; j < lines.length; j++) if (test(lines[j])) return j; return lines.length; };
  let i = 0, m;
  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim()) i++;
    else if ((m = line.match(/^:::(def|thm|proof|ex|note|fix)\s*(.*)$/))) {
      const end = until(i + 1, l => l.trim() === ":::"), kind = m[1];
      const title = m[2] || { proof: "Proof", note: "참고", fix: "교정" }[kind] || "";
      const inner = markdown(lines.slice(i + 1, end).join("\n"));
      out.push(kind === "proof" ? '<details class="bk proof"><summary class="bk-t">' + inline(title) + "</summary>" + inner + "</details>"
        : '<div class="bk ' + kind + '"><p class="bk-t">' + inline(title) + "</p>" + inner + "</div>");
      i = end + 1;
    } else if (line.startsWith("```")) {
      const end = until(i + 1, l => l.startsWith("```")), lang = line.slice(3).trim();
      out.push(lang === "flow" ? diagram(lines.slice(i + 1, end))
        : '<pre><code data-lang="' + esc(lang) + '">' + esc(lines.slice(i + 1, end).join("\n")) + "</code></pre>");
      i = end + 1;
    } else if (line.trim() === "$$") {
      const end = until(i + 1, l => l.trim() === "$$");
      out.push('<div class="math">\\[' + esc(alignChain(lines.slice(i + 1, end).join("\n"))) + "\\]</div>");
      i = end + 1;
    } else if (line.startsWith("<math") && line.trimEnd().endsWith("</math>") && !/<(script|a\s)|\son[\p{L}\p{N}_]+=|href/u.test(line)) {
      out.push('<div class="math">' + line + "</div>");
      i++;
    } else if ((m = line.match(/^(#{2,3}) (.+)/))) {
      out.push("<h" + m[1].length + ">" + inline(m[2]) + "</h" + m[1].length + ">");
      i++;
    } else if (line.startsWith("|")) {
      const block = [];
      while (i < lines.length && lines[i].startsWith("|")) block.push(lines[i++].trim().replace(/^\|+|\|+$/g, "").split("|").map(c => c.trim()));
      out.push(table(block[0], block.slice(2)));
    } else if (/^(- |\d+\. )/.test(line)) {
      const tag = line.startsWith("- ") ? "ul" : "ol", items = [];
      while (i < lines.length && /^(- |\d+\. )/.test(lines[i])) items.push("<li>" + inline(lines[i++].replace(/^(- |[0-9]+[.] )/, "")) + "</li>");
      out.push("<" + tag + ">" + items.join("") + "</" + tag + ">");
    } else {
      const block = [];
      while (i < lines.length && lines[i].trim() && !/^(```|:::|\$\$|<math|#{2,3} |\||- |\d+\. )/.test(lines[i])) block.push(lines[i++]);
      out.push("<p>" + inline((block.length ? block : [lines[i]]).join(" ")) + "</p>");
      if (!block.length) i++;
    }
  }
  return out.join("\n");
}
