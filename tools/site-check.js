// Safety check for this website. Runs by itself before Claude saves (git commit) or publishes (git push).
// Run it by hand any time: node tools/site-check.js
// It stops the save if it finds:
//   1. a working course code, a readable copy of a paid course, a secret key, or a document that could be a paid product
//   2. a link or picture on this site that does not exist
//   3. an em dash or wording this site does not use
// It never prints a code or key, only the name of the file it is in.
const fs = require('fs'), path = require('path'), crypto = require('crypto'), { execFileSync, spawnSync } = require('child_process');
const ROOT = path.join(__dirname, '..');

// ---- Settings you can change ----
const LOCKED = ['course', 'fundraising-course'];   // folders that hold a locked paid course
const FREE_FILES = [];                             // documents that are meant to be free, for example 'files/free-checklist.pdf'
const WORDS = [
  [/—|&mdash;|&#8212;|&#x2014;|\\u2014/i, 'an em dash'],
  [/\bpassionate\b/i, '"passionate"'],
  [/\bleverag(?:e|es|ed|ing)\b/i, '"leverage"'],
  [/\bsynerg(?:y|ies|istic)\b/i, '"synergy"'],
  [/\belevat(?:e|es|ing)\b/i, '"elevate"'],         // "elevated" is allowed: it is used for lab readings
  [/\bfrom the ground up\b/i, '"from the ground up"'],
  [/\bI handle (?:everything|the entire setup)\b/i, '"I handle everything"'],
  [/\bI don['’]t advise\. I do the work\b/i, '"I don\'t advise. I do the work."'],
  [/\bFind it\. Fund it\. Build it\b/i, '"Find it. Fund it. Build it."'],
  [/[\w.+-]+@ashcappsmedia\.com/i, 'an email address spam bots can read (use the s-support button in sales.js)'],
  [/\bashcapps\.com?\b/i, 'the old web address (use ashcappsmedia.com)'],
];
// ---------------------------------

const git = (args, opt = {}) => execFileSync('git', ['-C', ROOT, ...args], { maxBuffer: 1 << 30, stdio: ['pipe', 'pipe', 'ignore'], ...opt });
const lines = b => b.toString('utf8').split('\0').filter(Boolean);
const problems = new Set();
const PRIVATE = 'PRIVATE';

// The start of each locked course. Only the right code turns it back into a web page.
const locks = LOCKED.flatMap(d => {
  const f = path.join(ROOT, d, 'lessons.bin');
  if (!fs.existsSync(f)) return [];
  const b = fs.readFileSync(f);
  return [{ iv: Buffer.concat([b.subarray(0, 12), Buffer.from([0, 0, 0, 2])]), head: b.subarray(12, 44) }];
});
const tried = new Map();
function opens(raw) {
  const code = raw.toUpperCase().replace(/[^A-Z0-9]/g, '');
  if (code.length < 24 || code.length > 128) return false;
  if (!tried.has(code)) {
    const key = crypto.createHash('sha256').update(code).digest();
    tried.set(code, locks.some(l => {
      const d = crypto.createDecipheriv('aes-256-ctr', key, l.iv);
      const b = d.update(l.head);
      return b.subarray(b[0] === 0xEF ? 3 : 0).every(c => c === 9 || c === 10 || c === 13 || (c > 31 && c < 127));
    }));
  }
  return tried.get(code);
}
function hasCode(text) {
  // Codes may be written whole, or in groups split by dashes or spaces.
  for (const [run] of text.matchAll(/[A-Za-z0-9]+(?:[-_ ][A-Za-z0-9]+)*/g)) {
    if (run.length < 24) continue;
    const parts = run.split(/[-_ ]/);
    for (let i = 0; i < parts.length; i++) for (let j = i, s = ''; j < parts.length; j++) {
      s += parts[j];
      if (s.length > 128) break;
      if (s.length >= 24 && opens(s)) return true;
    }
  }
  return false;
}

const DOCS = /\.(pdf|docx?|pptx?|xlsx?|csv|epub|pages|key|numbers|odt|rtf|zip|rar|7z|tar|t?gz|env|pem|p12)$|(^|\/)\.env/i;
const KEYS = /\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{10,}|\bwhsec_[A-Za-z0-9]{16,}|\bgh[pousr]_[A-Za-z0-9]{30,}|\bgithub_pat_\w{30,}|\bsk-ant-[\w-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----/;

function checkPrivate(name, buf) {
  const flag = m => problems.add(`${PRIVATE} ${name}: ${m}`);
  if (DOCS.test(name) && !FREE_FILES.includes(name)) flag('this kind of file could be a paid product or private document. If it is meant to be free, add it to FREE_FILES in tools/site-check.js after Ashley says so');
  const m = name.match(/^([^/]+)\/(.+)$/);
  if (m && LOCKED.includes(m[1])) {
    if (!['index.html', 'lessons.bin'].includes(m[2])) flag('only the locked page and lessons.bin belong in a course folder');
    if (m[2] === 'index.html' && (!buf.includes('lessons.bin') || buf.length > 60000)) flag('this looks like the readable course, not the locked page');
    if (m[2] === 'lessons.bin' && (buf.length < 1000 || new Set(buf.subarray(0, 4096)).size < 200)) flag('this file does not look locked');
  }
  if (path.basename(name) !== 'lessons.bin' && buf.subarray(0, 8000).includes(0)) return;   // picture or video
  if (/lessons\.bin$/.test(name)) return;
  const text = buf.toString('utf8');
  if (KEYS.test(text)) flag('contains a secret key');
  if (hasCode(text)) flag('contains a working course code');
  if (new Set(text.match(/\bid=["']lesson-?\d+["']/gi) || []).size >= 3) flag('this looks like a readable copy of a paid course');
}

function checkPages(files) {
  const have = new Set(files), pages = files.filter(f => f.endsWith('.html'));
  const raw = Object.fromEntries(pages.map(p => [p, fs.readFileSync(path.join(ROOT, p), 'utf8')]));
  const ids = Object.fromEntries(pages.map(p => [p, new Set([...raw[p].matchAll(/\b(?:id|name)=["']([^"']+)/g)].map(m => m[1]))]));
  const plain = s => s.replace(/&amp;/g, '&');
  for (const p of pages) {
    const noCss = raw[p].replace(/<style\b[\s\S]*?<\/style>|<!--[\s\S]*?-->/gi, ' ');
    const markup = noCss.replace(/<script\b[\s\S]*?<\/script>/gi, ' ');
    const links = [...markup.matchAll(/\s(?:href|src|poster)=["']([^"']+)/g)].map(m => m[1]);
    for (const m of markup.matchAll(/\ssrcset=["']([^"']+)/g)) if (!m[1].startsWith('data:')) links.push(...m[1].split(',').map(s => s.trim().split(/\s+/)[0]));
    for (const m of markup.matchAll(/https:\/\/(?:www\.)?ashcappsmedia\.com(\/[^"'\s<>]*)/g)) links.push(m[1]);
    for (let a of new Set(links)) {
      a = plain(a).replace(/^https:\/\/(?:www\.)?ashcappsmedia\.com(?=\/|$)/, '') || '/';
      if (/^([a-z][a-z0-9+.-]*:|\/\/)/i.test(a)) continue;
      let [file, hash] = a.split('#'); file = file.split('?')[0];
      try { file = decodeURIComponent(file); hash = hash && decodeURIComponent(hash); } catch {}
      let t = !file ? p : path.posix.normalize(file.startsWith('/') ? '.' + file : path.posix.join(path.posix.dirname(p), file));
      if (t === '.' || t === './') t = 'index.html';
      else if (t.endsWith('/')) t += 'index.html';
      if (!have.has(t)) t = [t + '.html', t + '/index.html'].find(x => have.has(x)) || t;
      if (!have.has(t)) problems.add(`LINK ${p}: "${a}" goes to a page or picture that does not exist`);
      else if (hash && ids[t] && !LOCKED.includes(t.split('/')[0]) && !ids[t].has(hash)) problems.add(`LINK ${p}: "${a}" goes to a spot on the page that does not exist`);
    }
    for (const [rx, label] of WORDS) {
      const m = rx.exec(noCss);
      if (m) problems.add(`WORDING ${p}: ${label} near "${noCss.slice(Math.max(0, m.index - 40), m.index + 40).replace(/<[^>]*>?/g, ' ').replace(/\s+/g, ' ').trim()}"`);
    }
  }
}

function run() {
  const files = lines(git(['ls-files', '-coz', '--exclude-standard'])).filter(f => { try { return fs.statSync(path.join(ROOT, f)).isFile(); } catch { return false; } });
  for (const f of files) checkPrivate(f, fs.readFileSync(path.join(ROOT, f)));
  // What is staged can differ from what is on disk.
  for (const f of lines(git(['diff', '--cached', '--name-only', '--diff-filter=d', '-z']))) checkPrivate(f, git(['show', ':' + f]));
  // Anything saved but not yet published, even if a later save removed it.
  const objs = git(['rev-list', '--objects', '--branches', '--tags', '--not', '--remotes']).toString().split('\n').filter(l => l.includes(' '));
  for (const l of objs) {
    const i = l.indexOf(' '), id = l.slice(0, i), name = l.slice(i + 1);
    if (name && git(['cat-file', '-t', id]).toString().trim() === 'blob') checkPrivate(name, git(['cat-file', 'blob', id]));
  }
  const notes = git(['log', '--format=%B', '--branches', '--tags', '--not', '--remotes']).toString();
  if (hasCode(notes) || KEYS.test(notes)) problems.add(`${PRIVATE} a save note contains a course code or secret key`);
  checkPages(files);
}

function finish() {
  if (!problems.size) return 0;
  const all = [...problems].sort((a, b) => b.startsWith(PRIVATE) - a.startsWith(PRIVATE));
  console.error(`Safety check stopped this. ${all.length} problem${all.length > 1 ? 's' : ''}:\n- ${all.slice(0, 40).join('\n- ')}` +
    (all.length > 40 ? `\n...and ${all.length - 40} more` : '') +
    '\nFix these and try again. Do not skip or switch off the check. If a PRIVATE item was already saved, take it out of the history before publishing.');
  return 2;
}

try {
  if (process.argv[2] === '--claude') {
    // Claude Code sends the action it is about to take.
    const call = JSON.parse(fs.readFileSync(0, 'utf8')), input = call.tool_input || {};
    if (call.tool_name === 'Bash') {
      const cmd = String(input.command || '');
      if (!/\bgit\b[\s\S]*\b(commit|push|merge|rebase|cherry-pick|am)\b/.test(cmd)) process.exit(0);
      if (/--no-verify|core\.hooksPath|\bcommit\b[^\n;&|]*\s-[a-zA-Z]*n[a-zA-Z]*\b(?=[^"']*(?:$|["']))/.test(cmd.replace(/(["'])(?:(?!\1)[\s\S])*\1/g, '""'))) problems.add('The safety check cannot be skipped');
      // Also check at the moment of saving, in case files change within the same command.
      spawnSync('git', ['-C', ROOT, 'config', 'core.hooksPath', '.githooks']);
      const said = cmd.replace(/COURSE_CODE=(?:"[^"]*"|'[^']*'|\S+)/g, '');
      if (hasCode(said) || KEYS.test(said)) problems.add(`${PRIVATE} the command contains a course code or secret key`);
      run();
    } else {
      // Saving straight to GitHub without a local copy.
      const list = Array.isArray(input.files) ? input.files : [input];
      for (const f of list) if (f && typeof f.content === 'string') checkPrivate(String(f.path || 'file'), Buffer.from(f.content));
    }
  } else run();
  process.exitCode = finish();
} catch (e) {
  console.error('Safety check could not finish, so nothing was saved: ' + e.message.split('\n')[0]);
  process.exitCode = 2;
}
