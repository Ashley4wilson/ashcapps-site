// Locks the paid course so it can sit in this public repo.
// Usage: COURSE_CODE=... node tools/lock-course.js <folder with the readable course: index.html and img/> [output folder, default course]
// Never commit a readable course or its code. Buyers get the code by email; add each new code, with its lessons.bin version, to the delivery script's private code file before publishing.
const fs = require('fs'), path = require('path'), { webcrypto: c } = require('crypto');
(async () => {
  const src = process.argv[2], code = (process.env.COURSE_CODE || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
  if (!src || code.length < 24) throw new Error('Need a source folder and a COURSE_CODE of at least 24 characters');
  const html = fs.readFileSync(path.join(src, 'index.html'), 'utf8').replace(/src="(img\/[\w-]+\.webp)"/g, (_, f) => `src="data:image/webp;base64,${fs.readFileSync(path.join(src, f)).toString('base64')}"`);
  if (html.includes('src="img/')) throw new Error('An image was not packed in');
  const key = await c.subtle.importKey('raw', await c.subtle.digest('SHA-256', new TextEncoder().encode(code)), 'AES-GCM', false, ['encrypt']);
  const iv = c.getRandomValues(new Uint8Array(12));
  const data = new Uint8Array(await c.subtle.encrypt({ name: 'AES-GCM', iv }, key, new TextEncoder().encode(html)));
  const out = path.join(__dirname, '..', process.argv[3] || 'course');
  fs.writeFileSync(path.join(out, 'lessons.bin'), Buffer.concat([iv, data]));
  const page = path.join(out, 'index.html');
  fs.writeFileSync(page, fs.readFileSync(page, 'utf8').replace(/lessons\.bin\?v=\w+/, 'lessons.bin?v=' + Buffer.from(iv).toString('hex').slice(0, 10)));
  console.log('Locked', html.length, 'characters');
})();
