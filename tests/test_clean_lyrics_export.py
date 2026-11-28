"""Synthetic cues: bilingual nonoverlapping export and unchanged word timeline."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil, re
root=Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text();assert html==(root/'Transcript.html').read_text()
html=html.replace('        refreshRouteNote();\n        updateStats();\n      })();','        window.lyricsTest={state,renderEntries,entriesFromWords,currentTimeline,buildSrtFile,romanize,parseGeminiLinkWords};\n        refreshRouteNote();\n        updateStats();\n      })();',1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox']);p=b.new_page();p.route('**/*',lambda r:r.abort());p.set_content(html,wait_until='domcontentloaded')
 result=p.evaluate('''()=>{let a=lyricsTest;a.state.entries=[{start:1,dur:3,text:'अपना सपना',timingBlocked:true,cueStart:1,cueEnd:4},...a.entriesFromWords([{word:'रहना',start:3,end:3.8},{word:'again',start:6,end:6.3},{word:'again',start:6.4,end:6.8}])];a.renderEntries();let before=JSON.stringify(a.currentTimeline()),hi=a.buildSrtFile(false),en=a.buildSrtFile(true);return {hi,en,same:before===JSON.stringify(a.currentTimeline()),roman:a.romanize('अपना सपना रहना तय मोहब्बत'),gem:a.parseGeminiLinkWords('[{"word":"नमस्ते","start":1.1,"end":1.5}]',3)}}''')
 assert result['same'] and result['roman']=='apna sapna rehna tay mohabbat',result
 assert result['gem'][0]['precision']=='estimated'
 assert 'again again' in result['en'] and 'अपना सपना रहना' in result['hi']
 pattern=r'(\d\d:\d\d:\d\d,\d{3}) --> (\d\d:\d\d:\d\d,\d{3})'
 a=re.findall(pattern,result['hi']);assert a==re.findall(pattern,result['en']);assert all(x[1]<=y[0] for x,y in zip(a,a[1:]));assert len(a)==2,a
 b.close()
print('Bilingual aligned phrase export, overlap removal, repetitions, pronunciation and estimated Gemini timings passed.')
