# kite-market-data

Placeholder repository for accessing **market data** via the
[Zerodha Kite Connect API](https://kite.trade/docs/connect/v3/).

## Purpose

This repo is set up to:

- Hold Python utilities/notebooks that pull market data (quotes, historical
  candles, OHLC, instruments master) from Kite Connect.
- Serve as the registered redirect target for a Kite Connect **app**, so OAuth
  login flows resolve to a stable, hosted URL.

## Kite app registration

| Field        | Value                                          |
| ------------ | ---------------------------------------------- |
| App name     | Market Data Access                             |
| App type     | Connect                                        |
| Redirect URL | https://nitishagar.github.io/kite-market-data/ |

## Hosted landing page

GitHub Pages is enabled on the `main` branch (`/` root). The landing page is
published at:

```
https://nitishagar.github.io/kite-market-data/
```

> Data-access code will be added incrementally. For now this repo exists to
> reserve the name and provide a stable public redirect URL for the Kite app.
