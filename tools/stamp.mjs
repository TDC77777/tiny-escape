// Writes sw.js: the list of files to keep offline and a version made from their contents.
// Run `node tools/stamp.mjs` after any change. `node tools/stamp.mjs --check` fails if it was forgotten.
import { readdirSync, readFileSync, writeFileSync, statSync } from 'node:fs';
import { createHash } from 'node:crypto';
const root = new URL('..', import.meta.url).pathname, walk = d => readdirSync(root + d).flatMap(f => statSync(`${root}${d}/${f}`).isDirectory() ? walk(`${d}/${f}`) : `${d}/${f}`);
const files = ['index.html', 'style.css', 'manifest.webmanifest', ...walk('js'), ...walk('icons'), ...walk('art').filter(f => f.endsWith('.webp'))].sort();
const h = createHash('sha256'); for (const f of files) h.update(f).update(readFileSync(root + f)); const v = h.digest('hex').slice(0, 12);
const out = readFileSync(root + 'tools/sw.template.js', 'utf8').replace('__VERSION__', v).replace('__FILES__', JSON.stringify(['./', ...files], null, 0).replace(/","/g, '",\n  "'));
if (process.argv.includes('--check')) { const same = readFileSync(root + 'sw.js', 'utf8') === out; console.log(same ? `sw.js is up to date (${v})` : 'sw.js is stale: run node tools/stamp.mjs'); process.exit(same ? 0 : 1); }
writeFileSync(root + 'sw.js', out); console.log(`${files.length} files, version ${v}`);
