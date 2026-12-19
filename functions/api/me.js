// GET /api/me — بيانات الحساب الحاليّ (الحارس وضعها في context.data.user).
import { json } from '../../server/http.js';

export async function onRequestGet({ data }) {
  const u = data && data.user;
  if (!u) return json({ error: 'unauthorized' }, 401);
  return json({ email: u.email, name: u.name, packages: u.packages, isAdmin: u.isAdmin }, 200, { Vary: 'Cookie' });
}
