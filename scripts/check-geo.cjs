#!/usr/bin/env node
/*
 * Cheap pull-request check for condo pages. No network, no install, no Netlify build.
 *
 * Fails if a project page or a per-condo analysis page is missing parseable JSON-LD
 * (RealEstateListing + FAQPage + RealEstateAgent, author and reviewedBy, CEA numbers),
 * a Key Facts at a Glance table (at most 6 rows, no images), or a pre-launch listing
 * carries an offers block. Also rejects Jack's unconfirmed PropNex email and phone
 * inside JSON-LD.
 *
 *   node scripts/check-geo.cjs
 */
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const SITE = 'https://www.sellingsgproperty.com';
const BYLINE = 'Written and reviewed by Jack Leow (CEA R074023I), PropNex Realty Pte Ltd (CEA Licence L3008022J).';

const unesc = s => String(s || '')
  .replace(/<[^>]+>/g, '')
  .replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
  .replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&nbsp;/g, ' ')
  .replace(/\s+/g, ' ').trim();

function walk(dir, acc = []) {
  if (!fs.existsSync(dir)) return acc;
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, ent.name);
    if (ent.isDirectory()) walk(p, acc);
    else if (ent.name === 'index.html') acc.push(p);
  }
  return acc;
}

function condoPages() {
  const pages = walk(path.join(ROOT, 'project'));
  for (const p of walk(path.join(ROOT, 'condo-analysis'))) {
    const rel = path.relative(ROOT, p);
    if (rel === 'condo-analysis/index.html') continue;
    if (rel.includes('mall-condo-study')) continue;
    pages.push(p);
  }
  return pages;
}

function blocks(html) {
  const out = [];
  const re = /<script type="application\/ld\+json">([\s\S]*?)<\/script>/g;
  let m;
  while ((m = re.exec(html))) {
    try { out.push(JSON.parse(m[1])); }
    catch (err) { return { error: err.message }; }
  }
  return { blocks: out };
}

function nodesOf(data, acc = []) {
  if (!data || typeof data !== 'object') return acc;
  if (Array.isArray(data)) { data.forEach(d => nodesOf(d, acc)); return acc; }
  acc.push(data);
  for (const value of Object.values(data)) {
    if (value && typeof value === 'object') nodesOf(value, acc);
  }
  return acc;
}

function typesOf(node) {
  const t = node['@type'];
  return Array.isArray(t) ? t : t ? [t] : [];
}

function hasType(node, name) {
  return typesOf(node).includes(name);
}

function keyTable(html) {
  const re = /<table\b[^>]*>[\s\S]*?<\/table>/gi;
  let m;
  while ((m = re.exec(html))) {
    if (/<caption[^>]*>[\s\S]*Key Facts at a Glance/i.test(m[0])) return m[0];
  }
  return null;
}

function rowsOf(table) {
  const rows = [];
  const re = /<tr\b[^>]*>([\s\S]*?)<\/tr>/gi;
  let m;
  while ((m = re.exec(table))) {
    const th = m[1].match(/<th\b[^>]*>([\s\S]*?)<\/th>/i);
    const td = m[1].match(/<td\b[^>]*>([\s\S]*?)<\/td>/i);
    if (th && td) rows.push([unesc(th[1]), unesc(td[1])]);
  }
  return rows;
}

function localImage(url) {
  if (!url || typeof url !== 'string') return null;
  if (!url.startsWith(SITE) && !url.startsWith('/')) return null;
  const rel = url.startsWith(SITE) ? url.slice(SITE.length) : url;
  const file = rel.split('?')[0].replace(/^\//, '');
  return file;
}

function checkPage(file) {
  const rel = path.relative(ROOT, file);
  const html = fs.readFileSync(file, 'utf8');
  const errs = [];
  const parsed = blocks(html);
  if (parsed.error) return [`${rel}: JSON-LD did not parse (${parsed.error})`];
  if (!parsed.blocks.length) return [`${rel}: no JSON-LD`];
  const nodes = parsed.blocks.flatMap(b => nodesOf(b));
  const raw = parsed.blocks.map(b => JSON.stringify(b)).join('\n');
  const listing = nodes.find(n => hasType(n, 'RealEstateListing'));
  if (!nodes.some(n => hasType(n, 'RealEstateListing'))) errs.push(`${rel}: missing RealEstateListing`);
  if (!nodes.some(n => hasType(n, 'FAQPage'))) errs.push(`${rel}: missing FAQPage`);
  if (!nodes.some(n => hasType(n, 'RealEstateAgent'))) errs.push(`${rel}: missing RealEstateAgent`);
  const credited = nodes.filter(n => n.author && n.reviewedBy);
  if (!credited.length) errs.push(`${rel}: no node with both author and reviewedBy`);
  if (listing && (!listing.author || !listing.reviewedBy)) errs.push(`${rel}: RealEstateListing is missing author or reviewedBy`);
  if (!raw.includes('R074023I')) errs.push(`${rel}: JSON-LD missing R074023I`);
  if (!raw.includes('L3008022J')) errs.push(`${rel}: JSON-LD missing L3008022J`);
  if (/jackleowtc@propnex\.com/i.test(raw)) errs.push(`${rel}: JSON-LD includes unconfirmed email jackleowtc@propnex.com`);
  if (/8062[\s-]?1538/.test(raw)) errs.push(`${rel}: JSON-LD includes Jack's phone number`);
  if (/registration (start|end)|validFrom.*R074023I|validThrough/i.test(raw)) errs.push(`${rel}: JSON-LD includes a registration date`);

  const table = keyTable(html);
  if (!table) errs.push(`${rel}: missing Key Facts at a Glance table`);
  else {
    if (/<img\b/i.test(table)) errs.push(`${rel}: Key Facts table contains an image`);
    const rows = rowsOf(table);
    if (!rows.length) errs.push(`${rel}: Key Facts table has no rows`);
    if (rows.length > 6) errs.push(`${rel}: Key Facts table has ${rows.length} rows (max 6)`);
    const answers = nodes.filter(n => hasType(n, 'Question')).map(q => unesc(q.acceptedAnswer && q.acceptedAnswer.text));
    for (const [k, v] of rows) {
      if (!v) errs.push(`${rel}: empty Key Facts value for ${k}`);
      if (!answers.includes(v)) errs.push(`${rel}: FAQ answer does not match Key Facts "${k}"`);
    }
    const props = [];
    for (const n of nodes) {
      if (Array.isArray(n.additionalProperty)) props.push(...n.additionalProperty);
    }
    for (const [k, v] of rows) {
      const hit = props.some(p => p && p.name === k && unesc(p.value) === v);
      if (!hit) errs.push(`${rel}: schema additionalProperty does not match Key Facts "${k}"`);
    }
    const priced = rows.some(([k]) => k === 'Pricing');
    const prelaunch = /<span class="badge up">Upcoming/.test(html);
    if (listing && listing.offers && (!priced || prelaunch)) errs.push(`${rel}: pre-launch or unpriced RealEstateListing has an offers block`);
  }
  if (!html.includes(BYLINE)) errs.push(`${rel}: missing the visible author line`);
  if (!/<time datetime="\d{4}-\d{2}-\d{2}"/.test(html)) errs.push(`${rel}: missing visible Last updated date`);

  for (const n of nodes) {
    const imgs = n.image == null ? [] : Array.isArray(n.image) ? n.image : [n.image];
    for (const img of imgs) {
      const url = typeof img === 'string' ? img : img && img.url;
      const local = localImage(url);
      if (!local) continue;
      const abs = path.join(ROOT, local);
      if (!fs.existsSync(abs)) { errs.push(`${rel}: schema image does not exist (${local})`); continue; }
      if (/\.(png|jpe?g)$/i.test(local)) {
        const webp = local.replace(/\.(png|jpe?g)$/i, '.webp');
        if (fs.existsSync(path.join(ROOT, webp))) errs.push(`${rel}: schema image uses ${local} but ${webp} exists`);
        else if (/\.png$/i.test(local) && fs.statSync(abs).size > 200 * 1024) errs.push(`${rel}: schema image is a large PNG (${local})`);
      }
    }
  }
  return errs;
}

function main() {
  const errs = [];
  const pages = condoPages();
  if (!pages.length) errs.push('no condo pages found');
  for (const file of pages) errs.push(...checkPage(file));
  if (errs.length) {
    console.error(`Condo citation check failed (${errs.length}):`);
    errs.slice(0, 80).forEach(e => console.error(' - ' + e));
    if (errs.length > 80) console.error(` ... and ${errs.length - 80} more`);
    process.exit(1);
  }
  console.log(`Condo citation check passed (${pages.length} pages).`);
}

if (require.main === module) main();
module.exports = { main };
