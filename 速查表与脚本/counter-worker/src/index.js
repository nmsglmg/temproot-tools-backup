// 速查表访问计数器：KV 存 PV，/hit 自增并返回，/count 只读。
// CORS 全开（数据本身公开），支持本地 file:// 预览与 Pages 域名两种来源。
const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET,OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type',
  'Cache-Control': 'no-store',
};

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { ...CORS, 'Content-Type': 'application/json; charset=utf-8' },
  });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (request.method === 'OPTIONS') return new Response(null, { headers: CORS });

    const key = 'site_pv';

    if (url.pathname === '/hit') {
      const cur = parseInt((await env.COUNT.get(key)) || '0', 10) || 0;
      const n = cur + 1;
      await env.COUNT.put(key, String(n));
      return json({ count: n });
    }

    if (url.pathname === '/count') {
      const n = parseInt((await env.COUNT.get(key)) || '0', 10) || 0;
      return json({ count: n });
    }

    return json({ ok: true, endpoints: ['/hit', '/count'] });
  },
};
