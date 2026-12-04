from pathlib import Path

logs = Path("logs")
logs.mkdir(exist_ok=True)
(logs / "mon.log").write_text("ERROR a\nINFO b\n")
(logs / "tue.log").write_text("INFO c\n")
(logs / "notes.txt").write_text("not a log\n")

for p in sorted(logs.glob("*.log")):
    print(p.name, "| suffix:", p.suffix, "| lines:", len(p.read_text().splitlines()))
