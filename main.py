"""Write the single-pack noodle recipe for the make.fun text bounty."""

from pathlib import Path


RECIPE = """Mi Soto Kacang Limau
1 porsi: 1 bungkus Indomie Soto Mie 70 g; 300 ml air; 10 g selai kacang tanpa gula; 4 g ebi cincang; 3 g bawang putih cincang; 1 g cabai bubuk; 5 ml minyak; 5 ml perasan jeruk nipis; 50 g ayam matang suwir; 30 g jamur tiram iris; 40 g pakcoy potong; 1 telur 50 g; 5 g kerupuk udang remuk; 2 g daun bawang iris.
1. Siapkan panci, sendok, mangkuk. Panaskan minyak api sedang; tumis jamur 2 menit, lalu ebi, bawang, cabai 30 detik.
2. Tuang air, 1/2 saset bumbu bubuk dan seluruh minyak mi. Api besar hingga mendidih (2 menit); kecilkan. Masukkan telur tanpa cangkang di sisi panci, rebus 1 menit.
3. Masukkan mi dan ayam, api sedang 2 menit; pakcoy 1 menit. Matikan api (telur 4 menit). Aduk selai kacang dengan 30 ml kuah, tuang balik bersama jeruk. Sajikan dengan kerupuk dan daun bawang.
Variasi: ganti ayam dengan 50 g tahu kukus; atau jeruk dengan 5 ml cuka beras.
Tips: larutkan selai agar mulus; jeruk setelah api mati; makan segera agar mi kenyal."""


def validate(text: str) -> None:
    """Reject an invalid gate artifact or an accidental final line break."""
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise SystemExit("Invalid entry: expected 1-1000 nonblank UTF-8 characters.")
    if text.endswith(("\n", "\r")):
        raise SystemExit("Invalid entry: trailing newline.")


def main() -> None:
    validate(RECIPE)
    payload = RECIPE.encode("utf-8", errors="strict")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes so line endings cannot vary across operating systems.
    output.write_bytes(payload)
    written = output.read_bytes()
    result = written.decode("utf-8", errors="strict")
    validate(result)
    if written != payload:
        raise SystemExit("Invalid entry: file differs from the exact recipe.")
    print(f"Wrote {output}: {len(result)} characters")


if __name__ == "__main__":
    main()
