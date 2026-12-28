// Runs the real Worker and database locally, with a stand-in for SumUp. No real payments.
import { Miniflare, Response as MfResponse, convertV4MiniflareOptions } from 'miniflare';
import { fileURLToPath } from 'node:url';
import { readFileSync } from 'node:fs';
const root = fileURLToPath(new URL('..', import.meta.url));

export async function start({ port, site } = {}) {
  const checkouts = new Map();
  const sumup = { checkouts, down: false };
  const mf = new Miniflare(convertV4MiniflareOptions({
    port,
    modulesRoot: root,
    modules: ['worker/index.js', 'js/menu.js'].map(p => ({ type: 'ESModule', path: root + p, contents: readFileSync(root + p, 'utf8') })),
    compatibilityDate: '2026-12-01',
    d1Databases: { DB: 'test' },
    bindings: { SUMUP_API_KEY: 'test-key', SUMUP_MERCHANT_CODE: 'MTEST', KITCHEN_PASSCODE: 'test-passcode' },
    serviceBindings: { ASSETS: site || (() => new MfResponse('page')) },
    async outboundService(req) {
      const url = new URL(req.url), id = url.pathname.split('/')[3];
      if (sumup.down) return new MfResponse('down', { status: 503 });
      if (req.method === 'POST') {
        const b = await req.json();
        const c = { ...b, id: 'chk-' + (checkouts.size + 1), status: 'PENDING', hosted_checkout_url: (sumup.payBase || 'https://pay.example/') + 'chk-' + (checkouts.size + 1) };
        checkouts.set(c.id, c);
        return MfResponse.json(c, { status: 201 });
      }
      const c = checkouts.get(id);
      if (!c) return MfResponse.json({}, { status: 404 });
      if (req.method === 'DELETE') {
        if (c.status === 'PAID') return MfResponse.json({}, { status: 409 });
        c.status = 'EXPIRED';
      }
      return MfResponse.json(c);
    },
  }));
  await mf.ready;
  const call = async (path, body, headers = {}) => {
    const res = await mf.dispatchFetch('http://localhost/api' + path, { method: body ? 'POST' : 'GET', body: body && JSON.stringify(body), headers: { 'content-type': 'application/json', ...headers } });
    return { status: res.status, ...(await res.json()) };
  };
  const kitchen = (path = '', body) => call('/kitchen' + path, body, { authorization: 'Bearer test-passcode' });
  return { mf, sumup, call, kitchen };
}
