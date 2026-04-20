#!/usr/bin/env python3
"""
GitHub Stars → Notion sync helper.
Usage: python sync.py fetch | python sync.py diff <notion_names_file>
"""
import sys
import json
import subprocess

KNOWN_LANGS = {'Python','TypeScript','JavaScript','Go','Rust','Java','C','C++','Shell'}

def map_lang(lang):
    if lang in KNOWN_LANGS:
        return lang
    return 'Other' if lang else None

def fetch_stars():
    """Fetch all starred repos via gh CLI, print as JSONL."""
    result = subprocess.run(
        ['gh', 'api', 'user/starred', '--paginate',
         '--jq', '.[] | {name: .full_name, description: .description, url: .html_url, language: .language, stars: .stargazers_count}'],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"ERROR: {result.stderr}", file=sys.stderr)
        sys.exit(1)
    repos = [json.loads(l) for l in result.stdout.strip().splitlines() if l.strip()]
    print(json.dumps(repos, ensure_ascii=False))

def diff(notion_names_file):
    """Read starred repos from stdin, output only repos not in Notion."""
    with open(notion_names_file) as f:
        existing = set(json.load(f))

    repos = json.load(sys.stdin)
    new_repos = [r for r in repos if r['name'] not in existing]

    # Build Notion page objects in batches of 100
    batches = []
    for i in range(0, len(new_repos), 100):
        batch = []
        for r in new_repos[i:i+100]:
            page = {
                'properties': {
                    'Name': r['name'],
                    'Description': (r.get('description') or '')[:2000],
                    'userDefined:URL': r['url'],
                    'Stars': r['stars'],
                }
            }
            lang = map_lang(r.get('language'))
            if lang:
                page['properties']['Language'] = lang
            batch.append(page)
        batches.append(batch)

    print(json.dumps({'new_count': len(new_repos), 'batches': batches}, ensure_ascii=False))

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'fetch'
    if cmd == 'fetch':
        fetch_stars()
    elif cmd == 'diff':
        diff(sys.argv[2])
    else:
        print(f"Unknown command: {cmd}", file=sys.stderr)
        sys.exit(1)
