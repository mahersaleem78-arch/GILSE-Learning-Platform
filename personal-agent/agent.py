import json
from pathlib import Path

root = Path(__file__).parent
profile = json.loads((root / 'profile.json').read_text(encoding='utf-8'))
jobs = json.loads((root / 'jobs.json').read_text(encoding='utf-8'))
keywords = [s.lower() for s in profile.get('keywords', []) if s.strip()]
ranked = []
for job in jobs:
    text = ' '.join(str(job.get(k, '')) for k in ('title','description','skills')).lower()
    matched = [s for s in keywords if s in text]
    ranked.append({'title':job.get('title',''), 'url':job.get('url',''), 'score':len(matched), 'matched':matched})
ranked.sort(key=lambda x: x['score'], reverse=True)
print(json.dumps(ranked, ensure_ascii=False, indent=2))
