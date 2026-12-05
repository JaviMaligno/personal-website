import type { APIRoute } from 'astro';

// On-demand, like assessment.ts: it needs the Brevo key at request time.
export const prerender = false;

const BREVO_API = 'https://api.brevo.com/v3';

// The newsletter form posts JSON from its script. Without JavaScript it falls
// back to a plain form post, which gets a redirect back to the page instead.
export const POST: APIRoute = async ({ request }) => {
  const env = import.meta.env;
  const isJson = (request.headers.get('content-type') ?? '').includes('application/json');

  let email = '';
  let lang: 'en' | 'es' = 'en';
  let honeypot = '';
  try {
    if (isJson) {
      const body = (await request.json()) as Record<string, unknown>;
      email = String(body.email ?? '');
      lang = body.lang === 'es' ? 'es' : 'en';
      honeypot = String(body.website ?? '');
    } else {
      const form = await request.formData();
      email = String(form.get('email') ?? '');
      lang = form.get('lang') === 'es' ? 'es' : 'en';
      honeypot = String(form.get('website') ?? '');
    }
  } catch {
    return reply(isJson, lang, 400, 'bad_request');
  }

  email = email.trim();

  // Bots fill the hidden field; people never see it. Pretend it worked.
  if (honeypot) return reply(isJson, lang, 200);

  if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return reply(isJson, lang, 400, 'bad_email');
  }

  if (!env.BREVO_API_KEY || !env.BREVO_LIST_ID) {
    console.error('[newsletter] Brevo is not configured (missing key or list id)');
    return reply(isJson, lang, 500, 'not_configured');
  }

  // Same list the assessment's "keep me posted" box adds to. updateEnabled
  // makes an existing contact a success (it is just added to the list).
  const res = await fetch(`${BREVO_API}/contacts`, {
    method: 'POST',
    headers: {
      'api-key': env.BREVO_API_KEY,
      'content-type': 'application/json; charset=utf-8',
      accept: 'application/json'
    },
    body: JSON.stringify({
      email,
      listIds: [Number(env.BREVO_LIST_ID)],
      updateEnabled: true
    })
  });

  if (!res.ok) {
    const detail = await res.text();
    if (!detail.includes('duplicate_parameter')) {
      console.error('[newsletter] list add failed', res.status, detail);
      return reply(isJson, lang, 502, 'subscribe_failed');
    }
  }

  return reply(isJson, lang, 200);
};

function reply(isJson: boolean, lang: 'en' | 'es', status: number, error?: string): Response {
  if (isJson) {
    return new Response(JSON.stringify(error ? { ok: false, error } : { ok: true }), {
      status,
      headers: { 'content-type': 'application/json; charset=utf-8' }
    });
  }
  const result = error ? 'error' : 'ok';
  return new Response(null, {
    status: 303,
    headers: { location: `/${lang}/?newsletter=${result}#newsletter` }
  });
}
