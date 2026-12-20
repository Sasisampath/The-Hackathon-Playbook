"""Rebuild the static homepage after editing the resource data or template."""
from pathlib import Path
import html
import json
ROOT=Path(__file__).resolve().parent
resources=json.loads((ROOT/'resources.json').read_text())
categories={'starter':'Starter Kits','ui':'UI & Design','ai':'AI Tools','backend':'Backend','learning':'Learning & Strategy'}
e=html.escape
def resource_card(r):
    url='https://github.com/'+r['repo']
    n=e(r['name'])
    return f'''<article class="card resource" data-category="{r['category']}">
      <div class="resource-top"><span class="category">{e(categories[r['category']])}</span><span class="stars" title="{r['stars']:,} GitHub stars at verification">★ {r['stars']:,}</span></div>
      <div><h3>{n}</h3><div class="repo-id">{e(r['repo'])}</div></div>
      <p>{e(r['description'])}</p>
      <div class="resource-meta"><span>{e(r['technology'])}</span><span>{e(r['license'])}</span></div>
      <p class="resource-note">{e(r['requirements'])}</p>
      <a class="button secondary" href="{url}" target="_blank" rel="noopener noreferrer" aria-label="View {n} repository">View Repository <span aria-hidden="true">↗</span></a>
    </article>'''
phases=[
 ('Understand',['Read the hackathon theme.','Understand the judging criteria.','Identify sponsor objectives.','Review submission requirements.']),
 ('Research',['Shortlist meaningful problems.','Research existing solutions.','Identify target users.','Validate the strongest idea.']),
 ('Plan',['Define the core value proposition.','Finalise the MVP.','Discover relevant open-source resources.','Choose the technology stack.']),
 ('Build',['Build the core user journey.','Integrate required technologies.','Test end-to-end functionality.','Resolve critical bugs.']),
 ('Present',['Prepare a strong opening hook.','Explain the problem clearly.','Demonstrate the working product.','Prepare for judge questions.','Complete the final submission.'])
]
def checklist():
    parts=[]
    for i,(name,tasks) in enumerate(phases,1):
        tasks_html=''.join(f'<label><input id="task-{i}-{j}" type="checkbox"><span>{e(t)}</span></label>' for j,t in enumerate(tasks,1))
        parts.append(f'<section class="phase" aria-labelledby="phase-{i}"><div class="phase-title"><h3 id="phase-{i}">Phase {i:02} · {name}</h3><span class="phase-count">0/{len(tasks)}</span></div><div class="phase-items">{tasks_html}</div></section>')
    return '\n'.join(parts)
template=(ROOT/'src/index.template.html').read_text()
prompt=(ROOT/'master-prompt.txt').read_text()
rendered=template.replace('@@PROMPT@@',e(prompt)).replace('@@RESOURCES@@','\n'.join(map(resource_card,resources))).replace('@@CHECKLIST@@',checklist()).replace('@@COUNT@@',str(len(resources)))
(ROOT/'index.html').write_text(rendered)
print(f'Built index.html with {len(resources)} verified resources and {sum(len(t) for _,t in phases)} tasks.')
