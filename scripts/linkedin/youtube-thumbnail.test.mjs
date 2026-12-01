import { test } from 'node:test';
import assert from 'node:assert/strict';
import { youtubeVideoId, youtubeThumbnailUrls } from './youtube-thumbnail.js';

test('finds the id in a youtu.be link', () => {
  assert.equal(youtubeVideoId('▶️ https://youtu.be/sR26XSbYJuY\n\nmore'), 'sR26XSbYJuY');
});

test('finds the id in watch, shorts and embed links', () => {
  assert.equal(youtubeVideoId('https://www.youtube.com/watch?v=sR26XSbYJuY&t=3'), 'sR26XSbYJuY');
  assert.equal(youtubeVideoId('https://youtube.com/shorts/abcDEF_1234'), 'abcDEF_1234');
  assert.equal(youtubeVideoId('https://www.youtube.com/embed/abcDEF-1234'), 'abcDEF-1234');
});

test('takes the first video when the post links several', () => {
  assert.equal(youtubeVideoId('https://youtu.be/AAAAAAAAAAA and https://youtu.be/BBBBBBBBBBB'), 'AAAAAAAAAAA');
});

test('returns null without a YouTube video link', () => {
  assert.equal(youtubeVideoId('📖 https://www.javieraguilar.ai/en/blog/x'), null);
  assert.equal(youtubeVideoId('https://www.youtube.com/@agilabs'), null);
});

test('tries the high-resolution thumbnail first', () => {
  assert.deepEqual(youtubeThumbnailUrls('sR26XSbYJuY'), [
    'https://i.ytimg.com/vi/sR26XSbYJuY/maxresdefault.jpg',
    'https://i.ytimg.com/vi/sR26XSbYJuY/hqdefault.jpg',
  ]);
});
