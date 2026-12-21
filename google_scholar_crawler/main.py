from scholarly import scholarly
import jsonpickle
import json
from datetime import datetime
import os

author: dict = scholarly.search_author_id("5lNlpagAAAAJ")
scholarly.fill(author, sections=['basics', 'indices', 'counts', 'publications'])
name = author['name']
author['updated'] = str(datetime.now())
author['publications'] = {v['author_pub_id']:v for v in author['publications']}
print(json.dumps(author, indent=2))
os.makedirs('../assets/results', exist_ok=True)
with open(f'../assets/results/gs_data.json', 'w') as outfile:
    json.dump(author, outfile, ensure_ascii=False)

shieldio_data = {
  "schemaVersion": 1,
  "label": "citations",
  "message": f"{author['citedby']}",
}
with open(f'../assets/results/gs_data_shieldsio.json', 'w') as outfile:
    json.dump(shieldio_data, outfile, ensure_ascii=False)

# Serve the badge locally so its display does not depend on Shields.io.
citations = int(author['citedby'])
with open('../assets/results/citations.svg', 'w', encoding='utf-8') as outfile:
    outfile.write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="112" height="20" role="img" aria-label="citations: {citations}">
  <title>Google Scholar citations: {citations}</title>
  <clipPath id="rounded"><rect width="112" height="20" rx="3"/></clipPath>
  <g clip-path="url(#rounded)">
    <path fill="#f6f6f6" d="M0 0h74v20H0z"/>
    <path fill="#9cf" d="M74 0h38v20H74z"/>
  </g>
  <g fill="#333" text-anchor="middle" font-family="Verdana,DejaVu Sans,sans-serif" font-size="11">
    <text x="37" y="14">citations</text>
    <text x="93" y="14">{citations}</text>
  </g>
</svg>
''')
