// Stand-in for the Gmail API, preloaded into the real server: answers gmail.googleapis.com from MAILS (json: id -> {subject, from, html}).
import fs from 'node:fs';
const mails = JSON.parse(fs.readFileSync(process.env.QA_MAILS, 'utf8'));
const enc = (t) => Buffer.from(t).toString('base64url');
const real = globalThis.fetch;
globalThis.fetch = async (input, init) => {
  const u = new URL(String(input instanceof Request ? input.url : input));
  if (!/(^|\.)googleapis\.com$/.test(u.hostname)) return real(input, init);
  const ok = (j) => new Response(JSON.stringify(j), { status: 200 });
  if (u.pathname.endsWith('/profile')) return ok({ emailAddress: 'me@example.com', historyId: '1' });
  if (u.pathname.endsWith('/threads')) return ok({ threads: [] });
  const id = u.pathname.match(/\/threads\/(\w+)$/)?.[1];
  const m = mails[id];
  if (!m) return new Response('{}', { status: 404 });
  return ok({ id, messages: [{ id: id + 'm', labelIds: ['INBOX'], internalDate: String(Date.now()), payload: { mimeType: 'text/html', headers: [{ name: 'From', value: m.from }, { name: 'To', value: 'me@example.com' }, { name: 'Subject', value: m.subject }], body: { data: enc(m.html) } } }] });
};
