# ETH Tomorrow — Sharpest Price Call Wins $3

[![Competition](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/muherilobak-web/eth-tomorrow-call/rank.svg)](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/muherilobak-web/eth-tomorrow-call/reward.svg)](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

Entry for the make.fun bounty **ETH Tomorrow: Sharpest Price Call Wins $3**
(sponsor: hamsyh). `main.py` writes a single short ETH forecast to
`entry.txt` in the output directory.

## The call

ETH closes Sunday, December 6 near **$1,195**, sweeping overnight's
**$1,243** low. This is a bearish-continuation call, not a bounce: the
crowd's short-covering rebound to $1,380–$1,450 is the saturated
archetype, and this entry takes the other side of it.

## Thesis

- The $1,243 low was a liquidation wick, not defended ground: it printed
  during a single hour that liquidated $2.29B of positions, $2.03B of
  them longs.
- Positioning barely reset. OKX ETH open interest fell only 9%, from
  $1.414B to $1.282B, and most accounts are still long, so the sellers
  who must exit are still holding their positions.
- The driver is a repricing still underway — the NSA-CISA post-quantum
  statement and FOCIL's removal from the Hegota upgrade — and spot ETFs
  have now logged 14 straight sessions of outflows totalling $957M, so
  there is no institutional bid on a thin Sunday order book to catch the
  next leg down.

## Invalidation

The call is wrong if ETH prints a 4-hour close above **$1,383** on
December 6, reclaiming Peter Brandt's key support level.

## Running it

```sh
python3 main.py
```

This writes `entry.txt` to `./output` (or to the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable when set). The program uses
only the Python standard library, makes no network calls, and is
deterministic: running it twice produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
