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
