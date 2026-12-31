// The site menu lives here, in one place. Change it below, then run: node tools/build-menu.js
// It rewrites the menu (computer and phone) and the "Home / Services / ..." links on every page.
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..');

// ---- The menu ----
// Each topic: name, the link at the top of its panel, and columns of groups.
// Each group: [heading, heading link or '', one line about it or '', [[link words, address], ...]]
const MENU = [
  { id: 'services', name: 'Services', all: ['All services', 'services.html'], cols: [
    [['Start a nonprofit', 'start-a-nonprofit.html', 'We file the paperwork and give your board the documents to run it.', [
      ["What's included", 'start-a-nonprofit.html#included'], ['Do it yourself in 8 steps', 'choose-a-nonprofit-name.html'], ['Common questions', 'start-a-nonprofit.html#faq']]]],
    [['Grants', 'get-funded.html', 'We find grants that fit your work and write the applications.', [
      ["What's included", 'get-funded.html#included'], ['Are you ready for grants?', 'grant-ready.html'], ['What a grant writer costs', 'grant-writer-cost.html'], ['Common questions', 'get-funded.html#faq']]],
     ['Team grant writing classes', 'training.html', 'We teach your team to find grants and write applications.', [
      ['Which class is right for you?', 'grant-writing-for-beginners.html']]]],
    [['Government contracts', 'government-contracts.html', 'We get you registered so agencies can find you and pay you.', [
      ['The 14 steps', 'government-contracts.html#steps'], ['What we need from you', 'government-contracts.html#need']]],
    ['Communications and PR', 'communications-pr.html', 'We help you tell people what you do and get it in the news.', [
      ["What's included", 'communications-pr.html#included'], ['A sample press release', 'communications-pr.html#sample']]]],
  ], phone: [
    ['', [['All services', 'services.html']]],
    ['For nonprofits', [['Start a nonprofit', 'start-a-nonprofit.html'], ['Do it yourself in 8 steps', 'choose-a-nonprofit-name.html'], ['Grants', 'get-funded.html'], ['Team grant writing classes', 'training.html']]],
    ['Free help with grants', [['Are you ready for grants?', 'grant-ready.html'], ['What a grant writer costs', 'grant-writer-cost.html'], ['Which class is right for you?', 'grant-writing-for-beginners.html']]],
    ['For small businesses and nonprofits', [['Government contracts', 'government-contracts.html'], ['Communications and PR', 'communications-pr.html']]],
  ] },
  { id: 'free', name: 'Research', all: ['All research', 'research.html'], cols: [
    [['The Civic Toolkit', 'civic-toolkit.html', '661 public records and research sources, sorted by what you want to find out.', [
      ['Search the toolkit', 'civic-toolkit.html#find'], ['Follow federal money', 'civic-toolkit.html#follow-federal-money'],
      ['Check a nonprofit', 'civic-toolkit.html#check-a-nonprofit'], ['Request records', 'civic-toolkit.html#request-records-and-comment-on-rules']]]],
    [['What the records show', 'research.html#library', 'Free to read, built from public filings and government records.', [
      ['Florida fish limits', 'florida-fish-guide.html'], ['Pay below minimum wage', 'subminimum-wage.html'], ['Water quality at Dubois Park', 'water-quality-dubois-park.html'], ['Hire Ashley to research a topic', 'research.html#hire']]]],
    [['Take part in government', 'research.html#take-part', 'Free to read, step by step.', [
      ['Join a government board', 'join-a-government-board.html'], ['Why Reporting Matters', 'reporting-guide.html']]],
     ['Understand nonprofits', 'research.html#nonprofits', 'Free to read, for board members, new staff and donors.', [
      ['New to a nonprofit board?', 'nonprofit-board-members.html'], ['How to read a 990', 'how-nonprofits-work.html']]]],
  ], phone: [
    ['Look it up', [['The Civic Toolkit', 'civic-toolkit.html'], ['Florida fish limits', 'florida-fish-guide.html'], ['Pay below minimum wage', 'subminimum-wage.html'], ['Water quality at Dubois Park', 'water-quality-dubois-park.html'], ['All research', 'research.html#library']]],
    ['Take part in government', [['Join a government board', 'join-a-government-board.html'], ['Why Reporting Matters', 'reporting-guide.html']]],
    ['Understand nonprofits', [['New to a nonprofit board?', 'nonprofit-board-members.html'], ['How to read a 990', 'how-nonprofits-work.html']]],
    ['Hire us', [['Hire Ashley to research a topic', 'research.html#hire']]],
  ] },
  { id: 'shop', name: 'Shop', all: ['Everything in the shop', 'shop.html'], cols: [
    [['Courses', '', 'Self-paced, written lessons.', [
      ['Self-paced grant writing course', 'grant-writing-course.html'], ['Fundraising and PR course', 'fundraising-course.html']]]],
    [['Find and apply for grants', 'shop.html#grants', 'Do it yourself with an ebook and a tracker.', [
      ["The Grant Writer's Launchpad", 'shop.html#grants'], ['Grant and Donor Tracker Kit', 'shop.html#grants']]],
     ['Plan a fundraising event', 'shop.html#events', 'Tasks, sponsors, promotion and money in one sheet.', [['Fundraising Event and Marketing Kit', 'shop.html#events']]]],
    [['Start and run a nonprofit', 'shop.html#nonprofit', 'Checklists and a handbook for your board.', [
      ['Start a Nonprofit Tracker', 'shop.html#nonprofit-tracker'], ['Form 1023-EZ Checklist', 'shop.html#checklist'], ["The Nonprofit Operator's Toolkit", 'shop.html#nonprofit'], ['Get both ebooks', 'shop.html#bundle']]]],
  ], phone: [
    ['Courses', [['Self-paced grant writing course', 'grant-writing-course.html'], ['Fundraising and PR course', 'fundraising-course.html']]],
    ['Ebooks and templates', [['For grants', 'shop.html#grants'], ['For events', 'shop.html#events'], ['For running a nonprofit', 'shop.html#nonprofit'], ['Everything in the shop', 'shop.html']]],
  ] },
  { id: 'about', name: 'About', all: ['About Ashley Capps', 'about.html'], cols: [
    [['Our work', 'case-studies.html', 'Five client stories, from before to after.', [
      ['A benefit that grew four times over', 'case-studies.html#gala'], ["A food pantry's foundation grant", 'case-studies.html#pantry'],
      ['A new nonprofit, set up', 'case-studies.html#newnp'], ['All five stories', 'case-studies.html']]]],
    [['Ashley Capps', 'about.html', 'Over 25 years in nonprofits.', [
      ['Credentials', 'about.html#credentials'], ['Boards and public service', 'about.html#boards'], ['Press', 'press.html']]]],
    [['Keep in touch', '', 'Free tips by email, or a note to us.', [
      ['Newsletter', 'https://ashcapps.substack.com'], ['Contact', 'index.html#contact']]]],
  ], phone: [
    ['', [['Our work', 'case-studies.html'], ['Ashley Capps', 'about.html'], ['Press', 'press.html'], ['Newsletter', 'https://ashcapps.substack.com'], ['Contact', 'index.html#contact']]],
  ] },
];

// ---- The bottom of every page ----
const FOOTER = [
  ['Services', [['Start a nonprofit', 'start-a-nonprofit.html'], ['Grants', 'get-funded.html'], ['Government contracts', 'government-contracts.html'], ['Communications and PR', 'communications-pr.html'], ['Team grant writing classes', 'training.html'], ['What a grant writer costs', 'grant-writer-cost.html'], ['All services', 'services.html']]],
  ['Shop', [['Self-paced grant writing course', 'grant-writing-course.html'], ['Fundraising and PR course', 'fundraising-course.html'], ['Start a Nonprofit Tracker', 'shop.html#nonprofit-tracker'], ['Fundraising Event and Marketing Kit', 'shop.html#events'], ["The Grant Writer's Launchpad", 'shop.html#grants'], ['Everything in the shop', 'shop.html']]],
  ['Research', [['The Civic Toolkit', 'civic-toolkit.html'], ['Florida fish limits', 'florida-fish-guide.html'], ['Pay below minimum wage', 'subminimum-wage.html'], ['Water quality at Dubois Park', 'water-quality-dubois-park.html'], ['Join a government board', 'join-a-government-board.html'], ['Why Reporting Matters', 'reporting-guide.html'], ['New to a nonprofit board?', 'nonprofit-board-members.html'], ['How to read a 990', 'how-nonprofits-work.html'], ['All research', 'research.html']]],
  ['Company', [['About', 'about.html'], ['Our work', 'case-studies.html'], ['Press', 'press.html'], ['Newsletter', 'https://ashcapps.substack.com'], ['Contact', 'index.html#contact']]],
];

// Where each page sits: [topic, name shown at the end]. A page that is its topic's own page has no name.
// A page that belongs to another page adds that page in the middle: [topic, name, [link words, address]].
const PLACE = {
  'services.html': ['services'],
  'start-a-nonprofit.html': ['services', 'Start a nonprofit'], 'get-funded.html': ['services', 'Grants'], 'training.html': ['services', 'Team grant writing classes'],
  'government-contracts.html': ['services', 'Government contracts'], 'communications-pr.html': ['services', 'Communications and PR'],
  'research.html': ['free'], 'civic-toolkit.html': ['free', 'The Civic Toolkit'], 'grant-ready.html': ['services', 'Grant readiness quiz'],
  'grant-writing-for-beginners.html': ['services', 'Which class is right for you?'],
  'choose-a-nonprofit-name.html': ['services', 'Choose your name', ['Start a nonprofit', 'start-a-nonprofit.html']],
  'choose-a-nonprofit-board.html': ['services', 'Choose your board', ['Start a nonprofit', 'start-a-nonprofit.html']],
  'nonprofit-mission-statement.html': ['services', 'Write your mission', ['Start a nonprofit', 'start-a-nonprofit.html']],
  'nonprofit-articles-of-incorporation.html': ['services', 'File with your state', ['Start a nonprofit', 'start-a-nonprofit.html']],
  'nonprofit-ein.html': ['services', 'Get your tax ID number', ['Start a nonprofit', 'start-a-nonprofit.html']],
  'nonprofit-bylaws.html': ['services', 'Bylaws and first meeting', ['Start a nonprofit', 'start-a-nonprofit.html']],
  'apply-for-501c3-status.html': ['services', 'Apply to the IRS', ['Start a nonprofit', 'start-a-nonprofit.html']],
  'charity-registration.html': ['services', 'Register for donations', ['Start a nonprofit', 'start-a-nonprofit.html']],
  'grant-writer-cost.html': ['services', 'What a grant writer costs'],
  'join-a-government-board.html': ['free', 'Join a government board'], 'reporting-guide.html': ['free', 'Why Reporting Matters'],
  'nonprofit-board-members.html': ['free', 'New to a nonprofit board?'], 'how-nonprofits-work.html': ['free', 'How to read a 990'],
  'florida-fish-guide.html': ['free', 'Florida fish limits'],
  'subminimum-wage.html': ['free', 'Pay below minimum wage'],
  'water-quality-dubois-park.html': ['free', 'Water quality at Dubois Park'],
  'shop.html': ['shop'], 'grant-writing-course.html': ['shop', 'Self-paced grant writing course'], 'fundraising-course.html': ['shop', 'Fundraising and PR course'],
  'about.html': ['about'], 'case-studies.html': ['about', 'Our work'], 'press.html': ['about', 'Press'],
};
// Company profiles, shown at the bottom of every page and listed for search engines. The links page has its own copy.
const FOLLOW = [
  ['Instagram', 'https://www.instagram.com/ashcappsmedia/'],
  ['TikTok', 'https://www.tiktok.com/@ashcappsmedia'],
  ['Facebook', 'https://www.facebook.com/AshCappsMedia/'],
  ['YouTube', 'https://www.youtube.com/@AshCapps'],
  ['LinkedIn', 'https://www.linkedin.com/company/84807528'],
  ['Substack', 'https://ashcapps.substack.com'],
];
const OTHER = ['index.html', 'privacy.html', 'call.html', '404.html'];   // have the menu, but no place in a topic
// ------------------

const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const swap = (html, rx, to, what, page) => {
  if (!rx.test(html)) throw new Error(`${page}: could not find the ${what}`);
  return html.replace(rx, () => to);
};

for (const page of [...Object.keys(PLACE), ...OTHER]) {
  const file = path.join(ROOT, page), home = page === 'index.html';
  let html = fs.readFileSync(file, 'utf8');
  const [topic, last, parent] = PLACE[page] || [];
  const link = ([words, to], cls) => {
    const out = /^https:/.test(to);
    // The 404 page can show up at any address, so its links start from the top of the site.
    const href = out ? to : page === '404.html' ? '/' + to : home ? to.replace(/^index\.html(?=#)/, '') : to;
    return `<a${cls ? ` class="${cls}"` : ''} href="${href}"${out ? ' target="_blank" rel="noopener"' : ''}${to === page ? ' aria-current="page"' : ''}>${esc(words)}</a>`;
  };
  const list = links => `<ul>${links.map(l => `<li>${link(l)}</li>`).join('')}</ul>`;
  const btn = (t, pre) => `<button type="button" aria-expanded="false" aria-controls="${pre}-${t.id}"${t.id === topic ? ' class="here"' : ''}>${t.name}</button>`;

  const top = `<nav class="mm" aria-label="Main"><ul class="mm-bar">\n` + MENU.map(t =>
    `<li>${btn(t, 'mm')}<div class="mm-panel" id="mm-${t.id}" hidden><div class="mm-in">${link(t.all, 'mm-all')}<div class="mm-cols">` +
    t.cols.map(c => '<div>' + c.map(([h, to, about, links]) =>
      `<div class="mm-group"><p class="mm-h">${to ? link([h, to]) : esc(h)}</p>${about ? `<p>${esc(about)}</p>` : ''}${list(links)}</div>`).join('') + '</div>').join('') +
    '</div></div></div></li>').join('\n') + '\n</ul></nav>';
  const phone = '<ul class="mp">\n' + MENU.map(t =>
    `<li>${btn(t, 'mp')}<div class="mp-sub" id="mp-${t.id}" hidden>${t.phone.map(([h, links]) => (h ? `<p>${esc(h)}</p>` : '') + list(links)).join('')}</div></li>`).join('\n') + '\n</ul>';

  html = swap(html, /<nav class="mm"[\s\S]*?<\/nav>|<div class="sx-nav"[\s\S]*?<\/ul><\/div>|<nav aria-label="Main">[\s\S]*?<\/nav>/, top, 'top menu', page);
  html = swap(html, /(?<=<aside class="(?:sx-)?drawer"[^>]*>\s*<button[^>]*>&times;<\/button>\s*)<ul[\s\S]*?<\/ul>(?=\s*<a class="(?:sx-)?btn)/, phone, 'phone menu', page);

  // Footer. menu.js keeps the copyright year current.
  const foot = FOOTER.map(([h, links]) => `<div><h2>${esc(h)}</h2>${list(links)}</div>`).join('');
  html = swap(html, /<div><h2>Services<\/h2>[\s\S]*?(?=<\/div>\s*<div class="af-fine">)/, foot, 'footer links', page);
  const follow = `<div class="af-follow"><h2 id="follow">Follow AshCapps Media</h2><ul aria-labelledby="follow">${FOLLOW.map(l => `<li>${link(l)}</li>`).join('')}</ul></div>`;
  html = html.replace(/<div class="af-follow">[\s\S]*?<\/div>\n/, '');
  html = swap(html, /(?=<div class="af-fine">)/, follow + '\n', 'last footer line', page);
  // The company's profiles, for search engines. Ashley's own profile has its own list and is left alone.
  html = html.replace(/("sameAs": \[\n)[^\]]*"https:\/\/ashcapps\.substack\.com"[^\]]*(\n   \])/, (m, a, z) => a + FOLLOW.map(([, to]) => `    "${to}"`).join(',\n') + z);
  html = swap(html, /<a class="af-btn" href="([^"]*)"[^>]*>Book a free call<\/a>(?:<a class="af-quiz"[^>]*>[^<]*<\/a>)?/, `<a class="af-btn" href="${page === 'call.html' ? '#book' : '/call'}">Book a free call</a>${link(["See if you're ready for grants", 'grant-ready.html'], 'af-quiz')}`, 'footer buttons', page);
  html = swap(html, /&copy; (?:<span data-year>)?\d{4}(?:<\/span>)? AshCapps/, `&copy; <span data-year>${new Date().getFullYear()}</span> AshCapps`, 'copyright year', page);

  if (topic) {
    const t = MENU.find(x => x.id === topic);
    const trail = [['Home', 'index.html'], ...(parent ? [parent] : last ? [[t.name, t.all[1]]] : [])], end = last || t.name;
    const crumbs = `<nav class="back crumbs" aria-label="You are here"><ol>${trail.map(l => `<li>${link(l)}</li>`).join('')}<li aria-current="page">${esc(end)}</li></ol></nav>`;
    if (/class="back/.test(html)) html = swap(html, /<nav class="back crumbs"[\s\S]*?<\/nav>|<a class="back"[^>]*>[\s\S]*?<\/a>/, crumbs, 'link back', page);
    else html = swap(html, /(?=<div class="eyebrow">)/, crumbs + '\n    ', 'place for the page trail', page);
    // The same trail, for search engines
    const web = to => 'https://ashcappsmedia.com/' + to.replace(/^index\.html/, '');
    const items = [...trail, [end, page]].map(([name, to], i) =>
      `    {\n     "@type": "ListItem",\n     "position": ${i + 1},\n     "name": ${JSON.stringify(name)},\n     "item": "${web(to)}"\n    }`).join(',\n');
    html = swap(html, /(?<="@type": "BreadcrumbList",\s*"@id": "[^"]*",\s*"itemListElement": \[\n)[\s\S]*?(?=\n   \])/, items, 'search engine trail', page);
  }
  const base = page === '404.html' ? '/' : '';
  if (!html.includes('menu.css')) html = html.replace('</head>', () => `<link rel="stylesheet" href="${base}menu.css">\n<script defer src="${base}menu.js"></script>\n</head>`);
  if (!html.includes('phone.css')) html = html.replace('</head>', () => `<link rel="stylesheet" href="${base}phone.css" media="(max-width:699px)">\n<script defer src="${base}phone.js"></script>\n</head>`);
  // "Book a free call" slides out at the side, see book-call.js. The first script catches a press made before that file arrives.
  if (page !== 'call.html') {
    const book = `<script>addEventListener("click",function(e){var a=e.target.closest&&e.target.closest('a[href="/call"]');if(!a||window.bookCall||window.noBook||!window.HTMLDialogElement||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;e.preventDefault();window.bookSoon=a},true)</script><script async src="${base}book-call.js" onerror="noBook=1;if(window.bookSoon)location.href='/call'"></script>\n`;
    html = html.replace(/<script>addEventListener\("click",function\(e\)\{var a=e\.target\.closest&&[^\n]*book-call\.js[^\n]*\n/, '').replace(/(?=<meta name="viewport")/, () => book);
    if (!html.includes('book-call.js')) throw new Error(page + ': could not find the place for the booking script');
  }
  fs.writeFileSync(file, html);
}
console.log('Menu written to ' + (Object.keys(PLACE).length + OTHER.length) + ' pages.');
