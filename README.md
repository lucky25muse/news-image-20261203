# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/lucky25muse/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/lucky25muse/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

"The World Today" — a one-page newspaper front page summing up the world
news of Thursday, 3 December 2026, rebuilt with verified real news:
Jensen Huang's Senate testimony that Nvidia chips are being smuggled to
China, a Russian strike on a Kyiv shopping mall, India's delimitation
package clearing Parliament, a tanker explosion in the Strait of Hormuz
(as reported by Iran), Nepal declaring 3,915 flood missing dead, US
employers announcing 75,321 November job cuts, Bitcoin's fall to near
$52,000, the France–Denmark nuclear-deterrence framework, China's AI
industry figures and services PMI, and Lamine Yamal's injury.

Every story happened or was first reported on 3 December 2026. Sources
checked 2026-12-04: Reuters (Huang testimony; Kyiv mall strike; Hormuz
tanker; Nepal declaration), The Hindu BusinessLine (India, Dec 3),
Challenger, Gray & Christmas (job cuts, published Dec 3), CoinDesk
(Bitcoin, Dec 3), Élysée joint statement (France–Denmark, 2026-12-03),
Xinhua via SCIO (China AI, Dec 3), Reuters via TradingView (China
services PMI, Dec 3), USA Today (Yamal, Dec 3). Disputed figures are
worded safely: India's 850 is a ceiling and the package is not yet law;
Bitcoin uses "about 11% to near $52,000"; Nepal's overall toll is not
printed.

The image is drawn programmatically with Pillow at build time
(`art/make_image.py`, rendered at 2x and downscaled to 1024x1024) and
committed as `art/entry.png`. The grader entrypoint `main.py` (Python
standard library only) copies those exact bytes to `/output/entry.png`,
so both runs are byte-identical.

## Run it

```sh
python3 main.py   # writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
python3 art/make_image.py   # re-render art/entry.png (needs Pillow, build-time only)
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
