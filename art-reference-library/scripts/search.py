#!/usr/bin/env python3
"""Search reference cards; ranking is lexical and not an aesthetic judgment."""
import argparse
import json
import pathlib

DATA = pathlib.Path(__file__).resolve().parents[1] / 'references' / 'library.json'
ALIASES = [
    ('孤独', '孤寂', '寂寥', 'lonely', 'solitude'),
    ('梦境', '梦幻', 'dream', 'dreamlike', 'surreal', '超现实'),
    ('雨夜', '雨', '夜晚', 'rain', 'night'),
    ('城市', '都市', 'city', 'urban'),
    ('柔光', '柔和光线', 'soft light', 'diffused light'),
    ('颗粒', 'grain', 'grainy'),
    ('电影感', '电影', 'cinematic', 'cinema'),
    ('留白', '负空间', 'negative space'),
]
FIELDS = {'id': 12, 'styles': 8, 'english': 8, 'work': 7, 'artist': 6,
          'keywords': 4, 'mood': 4, 'use': 3, 'palette': 3, 'composition': 3,
          'light': 3, 'texture': 3, 'shape': 2, 'space': 2, 'note': 1}

def main():
    ap = argparse.ArgumentParser(description='检索视觉参考卡，结果仅供人工筛选')
    ap.add_argument('terms', nargs='*')
    ap.add_argument('--id', help='获取指定参考卡全文，例如 R001')
    ap.add_argument('--limit', type=int, default=8)
    args = ap.parse_args()
    cards = json.loads(DATA.read_text(encoding='utf-8'))['references']
    if args.id:
        matches = [r for r in cards if r.get('id', '').casefold() == args.id.casefold()]
        print(json.dumps(matches, ensure_ascii=False, indent=2))
        return
    if not args.terms:
        ap.error('请提供关键词或 --id')
    groups = []
    for term in args.terms:
        word = term.casefold().strip()
        if not word:
            continue
        group = {word}
        for aliases in ALIASES:
            if word in aliases:
                group.update(aliases)
        groups.append(group)
    results = []
    for row in cards:
        score, matched = 0, []
        for group in groups:
            best, hit = 0, None
            for field, weight in FIELDS.items():
                value = str(row.get(field, '')).casefold()
                for word in group:
                    if word in value and weight > best:
                        best, hit = weight, word
            if hit:
                score += best
                matched.append(hit)
        if score:
            # Reward coverage of distinct query concepts, not repetition in text.
            score += 3 * len(matched)
            results.append((score, row, matched))
    results.sort(key=lambda x: (-x[0], x[1].get('id', '')))
    output = []
    for score, row, matched in results[:max(1, min(args.limit, 50))]:
        item = {k: row.get(k) for k in ('id', 'styles', 'work', 'artist', 'url', 'mood', 'keywords', 'feature_status', 'metadata_status')}
        item.update(score=score, matched=matched)
        output.append(item)
    print(json.dumps(output, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
