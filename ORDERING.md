# Online ordering

Customers order at `/order`, pay on SumUp's page, and follow their order at `/order-status`. The kitchen uses `/kitchen`.
Until the steps below are done, the order page says online ordering isn't open.

## Set it up

1. **Cloudflare.** Make a free account, then Workers & Pages > Create application > GitHub, and pick this repository.
   Keep the name `beneaththeburn-site` and deploy. The orders database is made on the first deploy.
2. **Keys.** In the Worker's Settings > Variables and Secrets, add these as secrets. Never put them in this repository.
   - `SUMUP_API_KEY`: from SumUp's developer settings. Use a sandbox merchant's key for testing, then the real one.
   - `SUMUP_MERCHANT_CODE`: the merchant code for the same account.
   - `KITCHEN_PASSCODE`: at least 8 characters, for the kitchen page.
3. **Test.** On the `workers.dev` address, open `/kitchen`, press "Start online orders", and place an order at `/order`.
4. **Domain.** Add beneaththeburn.com to Cloudflare and check it copied every DNS record. At 123 Reg, change the nameservers to the two Cloudflare gives.
   Then delete the GitHub records for the main domain and `www`, and add both as custom domains on the Worker. Turn GitHub Pages off last.

Before taking real orders, finish the allergen guide.

## Changing things

- Times, orders per time, nights, sold out items and on/off: the kitchen page.
- Menu and prices: `js/menu.js` and the menu page in `build.py`, then run `python3 build.py`. `npm test` fails if they differ.
- Opening hours, days and the first night: top of `worker/index.js`.

Refunds are made in SumUp. Cancelling on the kitchen page doesn't refund.
