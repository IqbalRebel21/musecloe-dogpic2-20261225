# BLAME THE CAT. — Caught Red-Pawed

[![make.fun · u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/IqbalRebel21/musecloe-dogpic2-20261225/rank.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/IqbalRebel21/musecloe-dogpic2-20261225/reward.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)

One funny picture for the make.fun contest
[Caught Red-Pawed: The Guilty Dog Christmas Picture Contest](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d):
a huge dog with gravy on its chin and cranberry on its paw points at a
spotless, halo-wearing, deeply unimpressed cat, while the ruined
Christmas dinner sits between them — a picked-clean turkey carcass, a
tipped gravy boat, spilled cranberry sauce, and a trail of paw prints
across the white tablecloth leading straight back to the dog.

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` (1024×1024 PNG, under 1 MiB), or
`./output/entry.png` when `/output` does not exist. Requires Pillow.
The caption font (Liberation Sans Bold) is bundled in `assets/` so a
fresh checkout renders identically anywhere; it is distributed under
the SIL Open Font License 1.1.

## Test

```sh
python3 test_entry.py
```

Renders the picture and checks the gate: a whole PNG, exactly
1024×1024, at most 1,048,576 bytes, and deterministic across runs.

## License

MIT — see [LICENSE](LICENSE).
