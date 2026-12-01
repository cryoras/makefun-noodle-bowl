# Mi Soto Kacang Limau

[![make.fun bounty](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![make.fun rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/cryoras/makefun-noodle-bowl/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![make.fun reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/cryoras/makefun-noodle-bowl/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

Satu bungkus mi soto ditingkatkan dengan ebi dan jamur tumis, kuah kacang ringan, ayam, telur, pakcoy, jeruk nipis, serta kerupuk udang. Dibuat untuk bounty teks make.fun **One Pack, One Seriously Upgraded Bowl**.

## Menjalankan

```sh
python3 main.py
```

Memerlukan Python 3 dengan pustaka standar saja dan izin menulis ke `/output`. Program membuat direktori tersebut bila perlu lalu menulis `/output/entry.txt` secara deterministik sebagai UTF-8, tanpa newline penutup. Program membaca kembali file, memvalidasi panjang 1-1000 karakter dan isi bukan hanya whitespace, serta memeriksa kesamaan byte dengan resep. Kesalahan penulisan atau validasi menghasilkan exit nonzero.

Teks resep berisi **974 karakter**, termasuk spasi dan pemisah baris internal. Air 30 ml untuk melarutkan selai diambil dari kuah dalam panci, bukan tambahan air. Telur dimasak total 4 menit dan mi total 3 menit.

## Resep yang ditulis

```text
Mi Soto Kacang Limau
1 porsi: 1 bungkus Indomie Soto Mie 70 g; 300 ml air; 10 g selai kacang tanpa gula; 4 g ebi cincang; 3 g bawang putih cincang; 1 g cabai bubuk; 5 ml minyak; 5 ml perasan jeruk nipis; 50 g ayam matang suwir; 30 g jamur tiram iris; 40 g pakcoy potong; 1 telur 50 g; 5 g kerupuk udang remuk; 2 g daun bawang iris.
1. Siapkan panci, sendok, mangkuk. Panaskan minyak api sedang; tumis jamur 2 menit, lalu ebi, bawang, cabai 30 detik.
2. Tuang air, 1/2 saset bumbu bubuk dan seluruh minyak mi. Api besar hingga mendidih (2 menit); kecilkan. Masukkan telur tanpa cangkang di sisi panci, rebus 1 menit.
3. Masukkan mi dan ayam, api sedang 2 menit; pakcoy 1 menit. Matikan api (telur 4 menit). Aduk selai kacang dengan 30 ml kuah, tuang balik bersama jeruk. Sajikan dengan kerupuk dan daun bawang.
Variasi: ganti ayam dengan 50 g tahu kukus; atau jeruk dengan 5 ml cuka beras.
Tips: larutkan selai agar mulus; jeruk setelah api mati; makan segera agar mi kenyal.
```

## Berkas

- `candidates.md`: sepuluh konsep berbeda, skor lima kriteria dan alasan pemilihan.
- `main.py`: resep final dan penulis artifact tervalidasi.
- `README.md`: petunjuk menjalankan, resep dan tiga badge live.
- `LICENSE`: MIT, copyright 2026 cryoras.
- `.makefun/owner.json`: wallet pemilik yang ditentukan untuk repo ini.

Skor dalam `candidates.md` merupakan penilaian editorial mandiri, bukan hasil juri atau klaim peringkat resmi. Pengunggahan, pengelolaan GitHub dan pengemasan transkrip dilakukan oleh koordinator.
