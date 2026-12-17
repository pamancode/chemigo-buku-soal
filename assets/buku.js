{
const KEY = 'chemigo-buku-tanpa-jawab';
const tgl = document.getElementById('tgl');
const set = on => {
  document.body.classList.toggle('tanpa-jawab', on);
  if (tgl) { tgl.setAttribute('aria-pressed', String(on)); tgl.textContent = on ? 'Tampilkan jawaban' : 'Sembunyikan jawaban'; }
};
let on = false;
try { on = localStorage.getItem(KEY) === '1'; } catch (e) {}
set(on);
if (tgl) tgl.addEventListener('click', () => {
  on = !on; set(on);
  try { localStorage.setItem(KEY, on ? '1' : '0'); } catch (e) {}
});
const cetak = document.getElementById('cetak');
if (cetak) cetak.addEventListener('click', () => window.print());
}
{
if ('serviceWorker' in navigator) {
  addEventListener('load', () => navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).then(r => r.update()).catch(() => {}));
}
const btn = document.getElementById('pasang-btn');
const ok = document.getElementById('pasang-ok');
const standalone = matchMedia('(display-mode: standalone)').matches || navigator.standalone;
if (ok && standalone) ok.hidden = false;
let tunda = null;
addEventListener('beforeinstallprompt', e => {
  e.preventDefault(); tunda = e;
  if (btn) btn.hidden = false;
});
if (btn) btn.addEventListener('click', async () => {
  if (!tunda) return;
  tunda.prompt();
  const r = await tunda.userChoice.catch(() => null);
  tunda = null; btn.hidden = true;
  if (r && r.outcome === 'accepted' && ok) ok.hidden = false;
});
addEventListener('appinstalled', () => { if (btn) btn.hidden = true; if (ok) ok.hidden = false; });
}
{
for (const t of document.querySelectorAll('table.stack')) {
  const h = [...t.rows[0].cells].map(c => c.textContent);
  for (const r of [...t.rows].slice(1)) [...r.cells].forEach((c, i) => { c.dataset.l = h[i] || ''; });
}
}
