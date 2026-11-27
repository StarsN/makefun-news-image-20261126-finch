# The World: Thursday 26 November 2026

A one-page newspaper front page summing up the world's news of
Thursday 26 November 2026, built for the make.fun competition
`news-image-20261126`.

## The day's stories

- **Kuwait** — Iranian drones struck an air-defence station, killing
  two Italian technicians; Kuwait and Italy blame Iran, Tehran denies
  any role.
- **Frankfurt** — EU leaders chose Spain's Pablo Hernández de Cos to
  succeed Christine Lagarde as European Central Bank president.
- **Cairo** — A fuel tanker crashed and exploded on the Ring Road,
  killing 31 people and setting 27 vehicles alight.
- **Middle East** — Israeli strikes in Gaza killed Hamas officials for
  a third night; the Houthis said they hit two Saudi ports; oil rose.
- **United States** — New York's Macy's Thanksgiving Day Parade was
  postponed for the first time in its 100-year history as a storm
  swept the north-east.
- **Britain** — UK net migration fell to 77,000, the lowest since
  1997 outside the pandemic.
- Also today: a diesel tanker capsized off Ibiza (one dead); seven
  hurt in a Bangkok oil depot blast; Ebola cases in Congo passed
  12,000; Russia fired ballistic missiles and drones at Ukraine
  overnight, killing at least three.

Sources: Reuters, AP, CNN, Al Jazeera.

## Files

- `entry.png` — the finished front page, 1024×1024 PNG.
- `compose.py` — draws `entry.png` from the illustrations in
  `assets/` (Python 3, Pillow, DejaVu fonts). Deterministic: run it
  twice and the bytes are identical.
- `main.ts` — the competition entrypoint. Validates the PNG and
  copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default
  `/output`), then verifies the copy byte for byte.
- `assets/` — three illustrations generated for this entry.

## Run

```sh
python3 compose.py          # rebuild entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts
```

## License

MIT — see `LICENSE`.
