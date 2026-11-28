from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil,re
root=Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text();assert html==(root/'Transcript.html').read_text()
html=html.replace('        refreshRouteNote();\n        updateStats();\n      })();','        window.exportTest={state,renderEntries,buildSrtFile,currentTimeline};\n        refreshRouteNote();\n        updateStats();\n      })();',1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page();p.route('**/*',lambda r:r.abort());p.set_content(html,wait_until='domcontentloaded')
 result=p.evaluate('''()=>{let a=exportTest;let words='one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen';a.state.entries=[{start:30.8,dur:8,text:words,timingBlocked:true,cueStart:30.8,cueEnd:38.8},{start:45,dur:2,text:'अपना सपना',timingBlocked:true,cueStart:45,cueEnd:47}];a.renderEntries();let before=JSON.stringify(a.currentTimeline()),hi=a.buildSrtFile(false),en=a.buildSrtFile(true);return {hi,en,same:before===JSON.stringify(a.currentTimeline()),words}}''');b.close()
assert result['same']
def parse(s):
 return [x.splitlines() for x in s.strip().split('\r\n\r\n')]
a=parse(result['hi']);e=parse(result['en']);assert len(a)==4;assert [x[1] for x in a]==[x[1] for x in e];assert ' '.join(x[2] for x in a[:3])==result['words'];assert all(len(x[2].split())==5 for x in a[:3]);assert a[0][1].startswith('00:00:30,800');assert a[2][1].endswith('00:00:38,800');assert a[3][1].startswith('00:00:45,000');assert e[3][2]=='apna sapna';print('Readable balanced phrases, CRLF SRT, aligned scripts, preserved gap and unchanged timeline passed.')
