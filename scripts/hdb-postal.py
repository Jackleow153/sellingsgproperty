#!/usr/bin/env python3
"""Build the HDB postal-code lookup used by /cov.html (15 Dec 2026).

OneMap's search API now needs a login token, so the COV page can no longer turn a postal code into a block and street
in the browser. This script builds that lookup from two public data.gov.sg datasets and writes one small file per postal
sector to assets/hdb-postal/<first two digits>.json, each {postal: [block, street]}.

- HDB Existing Building (d_16b157c52ed637edd6ba1232e026258d): postal code, block number and a street CODE per block.
- HDB Property Information (d_17f5382f26140b1fdae0ba2ef6239d2f): block number and street NAME, in the same abbreviated
  form as the HDB resale prices dataset the page queries (e.g. "BEDOK NTH RD").

A street code is matched to the street name whose blocks overlap its blocks the most; ties are broken by the HDB town
that the postal sector belongs to. Unmatched codes are left out, and the page then asks for block and street by hand.

Run: python3 scripts/hdb-postal.py   (then bump POSTAL_V in cov.html)
"""
import collections, csv, io, json, os, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'hdb-postal')


def _get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})).read()


def download(dataset_id):
    poll = f'https://api-open.data.gov.sg/v1/public/api/datasets/{dataset_id}/poll-download'
    return _get(json.loads(_get(poll))['data']['url']).decode('utf-8')


def main():
    buildings = [f['properties'] for f in json.loads(download('d_16b157c52ed637edd6ba1232e026258d'))['features']]
    prop = list(csv.DictReader(io.StringIO(download('d_17f5382f26140b1fdae0ba2ef6239d2f'))))

    street_blocks, street_town, blk_streets = collections.defaultdict(set), {}, collections.defaultdict(set)
    for r in prop:
        street_blocks[r['street']].add(r['blk_no'].upper()); street_town[r['street']] = r['bldg_contract_town']
    for st, bs in street_blocks.items():
        for b in bs: blk_streets[b].add(st)

    cod_blocks, cod_postal = collections.defaultdict(set), collections.defaultdict(list)
    for p in buildings:
        cod_blocks[p['ST_COD']].add(str(p['BLK_NO']).upper()); cod_postal[p['ST_COD']].append(p['POSTAL_COD'])

    cod_street, ambiguous = {}, {}
    for cod, bs in cod_blocks.items():
        score = collections.Counter(st for b in bs for st in blk_streets.get(b, ()))
        if not score: continue
        best = score.most_common(1)[0][1]
        top = [s for s, n in score.items() if n == best]
        if len(top) == 1: cod_street[cod] = top[0]
        else: ambiguous[cod] = top
    sector_town = collections.defaultdict(collections.Counter)
    for cod, st in cod_street.items():
        for pc in cod_postal[cod]: sector_town[pc[:2]][street_town[st]] += 1
    for cod, top in ambiguous.items():
        towns = collections.Counter()
        for pc in cod_postal[cod]: towns.update(sector_town[pc[:2]])
        if not towns: continue
        town = towns.most_common(1)[0][0]
        pick = [s for s in top if street_town[s] == town]
        if len(pick) == 1: cod_street[cod] = pick[0]

    by_sector = collections.defaultdict(dict)
    for p in buildings:
        st, blk = cod_street.get(p['ST_COD']), str(p['BLK_NO']).upper()
        if st and blk in street_blocks[st]:
            by_sector[p['POSTAL_COD'][:2]][p['POSTAL_COD']] = [blk, st]

    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.endswith('.json'): os.remove(os.path.join(OUT, f))
    for sec, m in sorted(by_sector.items()):
        with open(os.path.join(OUT, f'{sec}.json'), 'w', encoding='utf-8') as fh:
            json.dump(dict(sorted(m.items())), fh, separators=(',', ':'))
    total = sum(len(m) for m in by_sector.values())
    print(f'{total} of {len({p["POSTAL_COD"] for p in buildings})} HDB postal codes mapped, {len(by_sector)} sector files in assets/hdb-postal/')


if __name__ == '__main__':
    main()
