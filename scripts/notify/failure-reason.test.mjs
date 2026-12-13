import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { failureReason } from './failure-reason.mjs';

const fixture = name => readFileSync(new URL(`./fixtures/${name}`, import.meta.url), 'utf8');

test('expired LinkedIn token (real run 49041066521): cause once, post, renewal step, no raw error', () => {
  const out = failureReason(fixture('linkedin-expired-token.log'));
  assert.equal(out, [
    '🔑 Token de LinkedIn caducado: no se ha publicado nada.',
    'Post: scripts/linkedin/posts/change-the-locks-video-en.txt',
    '1. Renovar: node scripts/linkedin-oauth-setup.js + gh secret set LINKEDIN_ACCESS_TOKEN',
    '2. Reintentar la publicación (o mover la fecha del post)',
  ].join('\n'));
  assert.equal(out.match(/caducad|EXPIRED/gi).length, 1);
});

test('Dev.to 429 (real run 48961909825): raw error names the service, hint after it, no relaunch advice', () => {
  assert.equal(failureReason(fixture('devto-failure.log')), [
    'Artículo: src/content/blog/en/explicit-state-misremembers.md',
    'Motivo: ❌ Error publishing to Dev.to: Dev.to API error (429): Retry later',
    'Pista: límite de peticiones (429), reintentar más tarde.',
  ].join('\n'));
});

test('a loose hint never hides the real error', () => {
  const log = 'j\ts\t2026-12-12T00:00:00.0Z Checking rate limit: 4999 remaining\nj\ts\t2026-12-12T00:00:00.0Z ❌ Video exceeds LinkedIn 200 MB limit!';
  assert.match(failureReason(log), /^Motivo: ❌ Video exceeds LinkedIn 200 MB limit!/);
});

test('revoked token and a bare LinkedIn 401 are also flagged as token problems', () => {
  assert.match(failureReason('job\tstep\t2026-12-12T00:00:00.0Z {"code":"REVOKED_ACCESS_TOKEN"}'), /^🔑 Token de LinkedIn/);
  assert.match(failureReason('❌ Post creation failed (401): Unauthorized'), /^🔑 Token de LinkedIn/);
});

test('a line that only mentions linkedin and 401 is not a token problem', () => {
  const out = failureReason('j\ts\t2026-12-12T00:00:00.0Z ❌ Uploading public/linkedin failed after 401 files');
  assert.doesNotMatch(out, /Token de LinkedIn/);
  assert.match(out, /^Motivo: ❌ Uploading public\/linkedin/);
  assert.doesNotMatch(failureReason('##[group]Run node scripts/linkedin/post-standalone.js 401'), /TOKEN/);
});

test('a generic failure reports its first error line, never the exit-code line', () => {
  const log = [
    'j\ts\t2026-12-12T00:00:00.0Z ##[error]Process completed with exit code 1.',
    'j\ts\t2026-12-12T00:00:00.0Z ❌ Post exceeds LinkedIn 3000 character limit!',
  ].join('\n');
  assert.equal(failureReason(log), 'Motivo: ❌ Post exceeds LinkedIn 3000 character limit!');
});

test('no recognisable error prints nothing', () => {
  assert.equal(failureReason('all good\n'), '');
});

test('the retry command printed by a workflow ("↻ ...") becomes step 2, and nothing is said twice', () => {
  const log = [
    'j\ts\t2026-12-12T00:00:00.0Z 📝 Found scheduled post: scripts/linkedin/posts/x.txt (dated 2026-12-12)',
    'j\ts\t2026-12-12T00:00:00.0Z ❌ Media upload failed: Video registration failed (401): {"code":"EXPIRED_ACCESS_TOKEN"}',
    'j\ts\t2026-12-12T00:00:00.0Z ↻ gh workflow run linkedin-scheduled-posts.yml -f retry_date=2026-12-12',
  ].join('\n');
  assert.equal(failureReason(log), [
    '🔑 Token de LinkedIn caducado: no se ha publicado nada.',
    'Post: scripts/linkedin/posts/x.txt',
    '1. Renovar: node scripts/linkedin-oauth-setup.js + gh secret set LINKEDIN_ACCESS_TOKEN',
    '2. Reintentar (tras comprobar que no salió): gh workflow run linkedin-scheduled-posts.yml -f retry_date=2026-12-12',
  ].join('\n'));
});

test('an unknown failure keeps its raw error line and the retry command', () => {
  const log = 'j\ts\t2026-12-12T00:00:00.0Z ❌ Video exceeds LinkedIn 200 MB limit!\nj\ts\t2026-12-12T00:00:00.0Z ↻ gh workflow run x.yml -f retry_date=2026-12-12';
  assert.equal(failureReason(log), 'Motivo: ❌ Video exceeds LinkedIn 200 MB limit!\nReintentar (tras comprobar que no salió): gh workflow run x.yml -f retry_date=2026-12-12');
});
