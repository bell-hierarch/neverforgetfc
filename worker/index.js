// Cloudflare Worker that serves site/ as static assets.
// Deployed by Workers Builds from GitHub: main -> production, other branches -> Previews.
// /api/* is the game API (worker/api.js): answers are checked here, never in the browser.

import { handleApi } from './api.js';

const PREVIEW_ROBOTS = 'User-agent: *\nDisallow: /\n';

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const indexable = env.INDEXABLE === 'true' && url.hostname === 'neverforgetfc.com';

    let res;
    if (url.pathname.startsWith('/api/')) {
      res = await handleApi(request, env);
    } else if (url.pathname === '/robots.txt' && !indexable) {
      res = new Response(PREVIEW_ROBOTS, { headers: { 'content-type': 'text/plain; charset=utf-8' } });
    } else {
      res = await env.ASSETS.fetch(request);
    }

    if (indexable) return res;
    res = new Response(res.body, res);
    res.headers.set('X-Robots-Tag', 'noindex, nofollow');
    return res;
  },
};
