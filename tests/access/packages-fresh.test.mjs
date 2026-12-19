// الخريطة المحفوظة access/packages.js يجب أن تطابق بناءً جديدًا من الملفّات المتتبَّعة.
// إن فشل هذا الاختبار: شغّلي  node tools/access/build-packages.mjs  ثمّ احفظي (commit) الخريطة،
// وإلّا قُفلت الصفحات الجديدة بصمت (الحارس يعدّ ما ليس في الخريطة لحزمة all وحدها).
import test from 'node:test';
import assert from 'node:assert/strict';
import { build, isStale, checkMap } from '../../tools/access/build-packages.mjs';

test('committed access/packages.js equals a fresh build, with no breaks', () => {
  const { ctx, map, src } = build();
  assert.equal(isStale(src), false, 'access/packages.js قديمة: شغّلي node tools/access/build-packages.mjs واحفظيها');
  assert.deepEqual(checkMap(map, ctx).breaks, []);
});
