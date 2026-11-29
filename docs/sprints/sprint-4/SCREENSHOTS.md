# Sprint 4 Runtime Screenshots

Twelve original browser captures from the final regression and fresh-delivery verification. Captured November 23, 2026. Test accounts and products are disposable local fixtures.

## Figure 1 — Final regression

The saved draft restores its title, CNY 25.50 price and uploaded cover.

![The saved draft restores its title, CNY 25.50 price and uploaded cover.](screenshots/01-restored-draft.png)

## Figure 2 — Final regression

A fresh seller login retrieves the saved product and cover.

![A fresh seller login retrieves the saved product and cover.](screenshots/02-product-after-new-login.png)

## Figure 3 — Final regression

An intentionally interrupted cover upload displays an error and retains the old cover.

![An intentionally interrupted cover upload displays an error and retains the old cover.](screenshots/03-upload-failure-retains-cover.png)

## Figure 4 — Final regression

The owner's replacement cover and CNY 29.80 price persist after refresh.

![The owner's replacement cover and CNY 29.80 price persist after refresh.](screenshots/04-edited-cover-after-refresh.png)

## Figure 5 — Final regression

The seller sees the completed transaction; buyer agreement and SOLD product state were also asserted.

![The seller sees the completed transaction; buyer agreement and SOLD product state were also asserted.](screenshots/05-completed-transaction.png)

## Figure 6 — Final regression

Forum detail remains readable on the mobile layout; test content is rendered as plain text.

![Forum detail remains readable on the mobile layout; test content is rendered as plain text.](screenshots/06-forum-detail-mobile.png)

## Figure 7 — Final regression

The notification page remains usable in the mobile layout.

![The notification page remains usable in the mobile layout.](screenshots/07-notifications-mobile.png)

## Figure 8 — Final regression

An interrupted product-detail request shows a network error and Retry action.

![An interrupted product-detail request shows a network error and Retry action.](screenshots/08-detail-request-failure.png)

## Figure 9 — Final regression

Retry recovers the saved product and image through the real API.

![Retry recovers the saved product and image through the real API.](screenshots/09-detail-request-recovered.png)

## Figure 10 — Fresh delivery and restart verification

Freshly installed development entry publishes a product using the uploaded cover.

![Freshly installed development entry publishes a product using the uploaded cover.](screenshots/10-fresh-development-publication.png)

## Figure 11 — Fresh delivery and restart verification

Compiled local delivery retrieves the product and uploaded cover created before restarting the service.

![Compiled local delivery retrieves the product and uploaded cover created before restarting the service.](screenshots/11-compiled-product-after-restart.png)

## Figure 12 — Fresh delivery and restart verification

A second local delivery startup preserves the same product, price and image bytes.

![A second local delivery startup preserves the same product, price and image bytes.](screenshots/12-product-after-second-restart.png)
