# The World Today — Saturday, 5 December 2026

One image summing up the world's news of Saturday 5 December 2026, built for
the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205).

## The image

A newspaper-style front page, 1024×1024:

1. **China samples an asteroid** — Tianwen-2 grabs samples from Kamo'oalewa.
2. **$40-a-year HIV drug reaches Zambia** — generic lenacapavir arrives.
3. **U.S. jobs: 6,000 lost, rate 4.0%** — payrolls flat in November.
4. **Nvidia misses SEC filing deadline** — cites "material weaknesses".
5. **Gunmen storm Reko Diq mine** — five killed in Pakistan, hostages held.
6. **Tunnel fire kills 26 in Fujian** — a truck fire in an expressway tunnel.

Plus an "Also today" strip: blast at Russia's Sarov nuclear centre, Gambia's
marble-ballot election, Mike Waltz named White House press secretary.

Headlines were compiled from the day's world reporting (BBC, Reuters, The New
York Times, Al Jazeera).

## How it is built

`build_image.py` draws `entry.png` with Pillow from the headlines above.
`main.py` (Python 3.13, standard library only) hands the finished picture in:
it copies `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`) and
checks the gate limits — at most 1 MiB and 1024×1024 pixels. It runs with no
network and writes the same bytes on every run.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see LICENSE.
