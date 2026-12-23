from pathlib import Path
src = Path('index.html').read_text()
old = Path('attach.html').read_text()
card_start = old.index('<div class="card wide">')
card_end = old.index('</section>', card_start)
card = old[card_start:card_end]
script_start = old.index('<script>') + len('<script>')
script_end = old.index('</script>', script_start)
script = old[script_start:script_end]
# Keep only attach code behind the page: helpers, localAttach, attach and drop handlers.
keep_start = script.index('const b64=')
keep_end = script.index("$('drop').ondrop")
keep = script[keep_start:keep_end] + script[keep_end:script.index(';', keep_end) + 1]
# Resolve override for encrypted local documents, without touching approved texts.
resolve = """document.getElementById('res').addEventListener('click', async () => { const c = document.getElementById('code').value.trim(); const raw = localStorage.getItem('file:' + c); if (!raw) return; const o = JSON.parse(raw); const out = document.getElementById('out2'); if (o.available_at > Date.now()) { out.textContent = 'File in MMC queue until ' + new Date(o.available_at).toLocaleTimeString() + '. Keep this page open.'; return; } try { const plain = await unpack(await crypto.subtle.decrypt({name:'AES-GCM',iv:unb64(o.iv)}, await codeKey(c), unb64(o.data)), o.compressed); const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([plain], {type:o.type})); a.download = o.name; a.click(); out.textContent = o.name; } catch { out.textContent = 'Wrong code'; } });"""
css = '.badges{display:flex;justify-content:space-between;gap:8px;width:100%;margin-top:16px}.badge{border:1px solid #dbeafe;border-radius:999px;padding:7px 10px;font-weight:700;white-space:nowrap}.drop{border:2px dashed #38bdf8;border-radius:16px;padding:28px;text-align:center;cursor:pointer}'
out = src.replace('</style>', css + '</style>', 1)
marker = '<section class="card"><h2>Code formats</h2>'
if marker not in out:
    marker = '<h2>Code formats</h2>'
out = out.replace(marker, card + marker, 1)
out = out.replace('</body>', '<script>' + keep + resolve + '</script></body>', 1)
Path('attach.html').write_text(out)
print('SECONDARY_FROM_APPROVED_OK', len(src), len(out), out.count('Attach a document'))
