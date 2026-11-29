# Sprint 4 Browser and Delivery Acceptance

## Core-Flow Regression

The real Vue interface and FastAPI endpoints were exercised through automated Microsoft Edge sessions with isolated SQLite data. Checks cover independent accounts, protected routes, product publication/search/editing, ownership enforcement, cover validation/retry, drafts, favorites/contact, trade completion, forum posts/comments, likes and notifications.

The local full-suite runner retained the existing assertions and added a fresh seller browser session: after publication, the same title, price and loaded cover were retrieved after logging in again. A separate run interrupted a product-detail GET, verified the error/Retry state and recovered the real product. The complete suite, title checks, cover checks and detail-recovery run recorded no uncaught page errors.

## Fresh Delivery Reproduction

An independent directory received source only. npm ci installed frontend dependencies and backend setup created a fresh virtual environment from locked requirements. Installed dependencies, private settings and databases were not borrowed from the developer copy.

The documented npm start entry served the frontend on 5173 and API health on 8000. A new account published an uploaded-cover product. The current compiled entry then served frontend/API at 8080. Seven page routes and all 61 compiled files were checked; nonexistent API and asset paths returned 404.

Stopping development and starting the compiled service preserved the product. A second compiled restart retained its title, CNY 19.80 price, image URL, identical uploaded-image bytes and unchanged private settings. The existing 16-group full browser suite also passed against this compiled service.

## Runtime Images

The [gallery](SCREENSHOTS.md) contains nine regression captures and three fresh-delivery/restart captures. They are copied directly from actual browser runs without redrawing or replacing image contents. Original suite captures remain beside structured results in evidence.

See [core-browser results](evidence/regression/full-browser/full-browser-results.json), [detail recovery](evidence/regression/detail-recovery/detail-recovery-results.json), [delivery runtime results](evidence/delivery/delivery-runtime-results.json) and [compiled browser execution](evidence/delivery/compiled-full-browser.txt).
