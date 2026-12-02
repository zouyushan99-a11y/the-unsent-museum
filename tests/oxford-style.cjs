/* The Unsent Museum — Oxford comma and source-bundle consistency checks.
 * Runs without network or visitor data; does not modify published stories. */
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const read=file=>fs.readFileSync(path.join(root,file),'utf8');

const app=read('app.js');
const dictionary=read('museum-i18n.js');
const originalExamples=[
  'A place for the thoughts, feelings, and stories that were never sent.',
  'wrote, composed, or prepared to speak',
  'Read the scene, make your choice, and discover',
  'law, work, and social hierarchies'
];
for(const phrase of originalExamples)
  assert(app.includes(phrase),'Missing professor-approved Oxford comma example: '+phrase);
for(const obsolete of [
  'wrote, composed or prepared to speak',
  'law, work and social hierarchies'
])
  assert(!app.includes(obsolete),'Outdated homepage punctuation reintroduced: '+obsolete);
for(const phrase of [
  'wrote, composed, or prepared to speak',
  'Real letters, private manuscripts, and deliberate silence',
  'Words, identities, manuscripts, and decisions intentionally kept'
])
  assert(dictionary.includes(phrase),'Translation lookup no longer matches published English: '+phrase);

const w={};
new Function('window',dictionary)(w);
// Production initializes the lightweight catalog before its translation patches.
new Function('window',read('bundles/history-catalog-light.js'))(w);
new Function('window',read('bundles/global-i18n-patches.js'))(w);
const key='Start with documented moments when someone wrote, composed, or prepared to speak — then deliberately held something back.';
assert(w.MUSEUM_I18N?.zh?.[key],'The English homepage correction must retain its Chinese translation');
assert(w.MUSEUM_I18N?.zh?.['Words, identities, manuscripts, and decisions intentionally kept from an audience.'],
 'Historical archive translated title must retain its lookup key');

const bundles=[
 'bundles/history-core-1.js','bundles/history-core-2.js',
 'bundles/history-readings-1.js','bundles/history-readings-2.js',
 'bundles/history-readings-3.js','bundles/history-init-i18n.js',
 'bundles/collective-archive-1.js','bundles/collective-archive-2.js',
 'bundles/collective-evidence.js','bundles/collective-context.js'
];
let mirrored=0;
for(const file of bundles){
 const content=read(file);
 const begin=/\/\* BEGIN ([^\n*]+) \*\//g;
 let m,sections=0;
 while((m=begin.exec(content))){
  const source=m[1];
  const end='/* END '+source+' */';
  const pos=content.indexOf(end,begin.lastIndex);
  assert(pos>=0,'Missing source end marker: '+source);
  const extracted=content.slice(begin.lastIndex,pos).replace(/^\n/,'').replace(/\n;\s*$/,'');
  assert.equal(extracted,read(source),'Source and deployed bundle diverged: '+source);
  sections++;mirrored++;
 }
 assert(sections>0,'Archive bundle has no underlying source mapping: '+file);
}
console.log('Oxford comma and translations checks passed. Source-aligned historical files: '+mirrored+'.');
