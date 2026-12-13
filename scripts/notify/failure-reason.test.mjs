import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { failureReason } from './failure-reason.mjs';

const fixture = name => readFileSync(new URL(`./fixtures/${name}`, import.meta.url), 'utf8');

test('expired LinkedIn token (real run 49041066521) leads with the token line and names the post', () => {
  const out = failureReason(fixture('linkedin-expired-token.log')).split('\n');
  assert.match(out[0], /TOKEN DE LINKEDIN CADUCADO/);
  assert.match(out[1], /linkedin-oauth-setup\.js/);
  assert.ok(out.includes('Post: scripts/linkedin/posts/change-the-locks-video-en.txt'));
  assert.ok(out.some(l => l.startsWith('Motivo: ❌') && l.includes('EXPIRED_ACCESS_TOKEN')));
});

test('Dev.to 429 (real run 48961909825) is a rate limit, not a key problem, and skips echoed script lines', () => {
  const out = failureReason(fixture('devto-failure.log'));
  assert.match(out, /^⏳ Límite de peticiones \(429\)/);
  assert.doesNotMatch(out, /DEVTO_API_KEY|post_path must be/);
  assert.match(out, /Motivo: ❌ Error publishing to Dev\.to: Dev\.to API error \(429\)/);
});

test('revoked token and a bare LinkedIn 401 are also flagged as token problems', () => {
  assert.match(failureReason('job\tstep\t2026-12-12T00:00:00.0Z {"code":"REVOKED_ACCESS_TOKEN"}'), /TOKEN DE LINKEDIN/);
  assert.match(failureReason('❌ Post creation failed (401): Unauthorized'), /TOKEN DE LINKEDIN/);
});

test('a line that only mentions linkedin and 401 is not a token problem', () => {
  const out = failureReason('j\ts\t2026-12-12T00:00:00.0Z ❌ Uploading public/linkedin failed after 401 files');
  assert.doesNotMatch(out, /TOKEN DE LINKEDIN/);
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

test('the retry command printed by a workflow ("↻ ...") is carried into the notice', () => {
  const log = [
    'j\ts\t2026-12-12T00:00:00.0Z ❌ Media upload failed: Video registration failed (401): {"code":"EXPIRED_ACCESS_TOKEN"}',
    'j\ts\t2026-12-12T00:00:00.0Z ↻ Reintentar (tras comprobar que no salió en LinkedIn): gh workflow run linkedin-scheduled-posts.yml -f retry_date=2026-12-12',
  ].join('\n');
  const out = failureReason(log).split('\n');
  assert.match(out[0], /TOKEN DE LINKEDIN/);
  assert.match(out[1], /comando ↻ del final/);
  assert.doesNotMatch(out.join('\n'), /relanzar el workflow/);
  assert.equal(out.at(-1), '↻ Reintentar (tras comprobar que no salió en LinkedIn): gh workflow run linkedin-scheduled-posts.yml -f retry_date=2026-12-12');
});
