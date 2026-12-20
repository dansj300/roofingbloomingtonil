# Email through Mailgun

Owner asked 2026-12-20 how to create the business email for this site through Mailgun. This mirrors the sister sites (Metairie `wiki/email.md` and `wiki/hosting.md`; Harrisburg `wiki/hosting.md`), which both receive mail through Mailgun on the root domain with a route that forwards to an inbox. Address: **`contact@roofing-bloomingtonil.com`** (owner, 2026-12-20; replaced `info@`, chosen 2026-12-19) (see [business.md](business.md), [citations.md](citations.md)).

## How it works
- Mailgun has no inboxes. An address exists as a **route**, a rule that forwards mail for that address to an inbox the owner already has. Source: Mailgun docs, Routes, https://documentation.mailgun.com/docs/mailgun/user-manual/receive-forward-store/routes (as read by Metairie, 2026-12-06).
- The owner's Mailgun account is on **Foundation** (1,000 custom domains, upgraded 2026-12-04 per Metairie's wiki), so this domain can join the same account at no extra cost.
- Turn off click tracking, open tracking and unsubscribes on any domain that forwards mail, or forwarded messages get altered and can be rejected as spam. Source: Mailgun Route Actions page (as read by Metairie, 2026-12-06).

## State of the domain (public DNS, checked by Claude 2026-12-20)
- DNS host: Namecheap (nameservers dns1/dns2.registrar-servers.com).
- MX: Namecheap email forwarding (eforward1–5.registrar-servers.com).
- SPF: `v=spf1 include:spf.efwd.registrar-servers.com ~all` (Namecheap forwarding).
- DMARC: none. Mailgun tracking CNAME (`email`): none.

**Conflict to know:** only one service can receive mail for a domain. Switching the MX to Mailgun turns off Namecheap email forwarding, including any `info@` forward the owner set up there on 2026-12-19. The Mailgun route replaces it. Mailgun's Namecheap guide says MX records only appear after the Mail Settings option is changed to "Custom MX", and warns never to leave another provider's MX records next to Mailgun's. Source: Mailgun help center, Namecheap DNS Setup Guide, https://help.mailgun.com/hc/en-us/articles/15823826021275-Namecheap-DNS-Setup-Guide (read in browser 2026-12-20).

## Steps for the owner
**A. Add the domain in Mailgun**
1. Mailgun → **Send** → **Sending** → **Domains** → **Add new domain**. Enter `roofing-bloomingtonil.com` (root domain, same as the sister sites; the name cannot be changed later).
2. Mailgun shows the DNS records for this domain. Keep that tab open.

**B. Add the records at Namecheap** (Domain List → `roofing-bloomingtonil.com` → **Manage** → **Advanced DNS**). Namecheap adds the domain itself, so the Host field takes only the short part. TTL 5 min. Source: the Namecheap guide above.
1. **SPF:** edit the existing TXT record with Host `@`. Replace its value with `v=spf1 include:mailgun.org ~all`. One SPF record only; do not add a second.
2. **DKIM:** add a TXT record. Host = the part Mailgun shows before the domain (for example `pic._domainkey` or `krs._domainkey`; use exactly what Mailgun lists). Value = the long key Mailgun shows, copied whole.
3. **MX:** scroll to **Mail Settings**, change the dropdown from **Email Forwarding** to **Custom MX**. Add two records, Host `@`: `mxa.mailgun.org` priority 10, and `mxb.mailgun.org` priority 10. Make sure no other MX records remain.
4. **Tracking CNAME:** add a CNAME, Host `email`, Value as Mailgun shows (usually `mailgun.org`).
5. **DMARC** (the sister sites have one): add a TXT record, Host `_dmarc`, Value as Mailgun suggests, or `v=DMARC1; p=none;`.
6. Do not touch the A record or the `www` record. Those keep the website on Kinsta.
7. Back in Mailgun, click **Verify DNS settings**. Records can take from a few minutes to a few hours.

**C. Tracking off:** Mailgun → **Sending** → **Domain settings** → this domain → **Tracking**: turn off click tracking, open tracking and unsubscribes.

**D. The route** (the address itself): Mailgun → **Receiving** (or Routes) → **Create route**.
- Either **Match Recipient** `info@roofing-bloomingtonil.com`, or a catch-all for the domain like Metairie's (`.*@roofing-bloomingtonil.com`, so any name at the domain arrives).
- Action **Forward** to your inbox, and/or the VA's (comma between two). Tick **Stop**. Priority 0. Description: `Bloomington info to inbox`.

**E. Test:** from a personal account, email `info@roofing-bloomingtonil.com`; confirm it arrives (check spam). Tell Claude; it gets logged.

**F. Optional, reply *from* info@:** Mailgun → this domain → **SMTP credentials** → add `info@roofing-bloomingtonil.com` with a password. Then in Gmail: Settings → **Accounts and Import** → **Send mail as** → **Add another email address** → `info@roofing-bloomingtonil.com`, SMTP server `smtp.mailgun.org`, port **587**, TLS, the full address as username, that password. Gmail emails a code to info@, and the route delivers it. Source: Metairie's email.md (Mailgun send-smtp and standard email clients pages, read 2026-12-06).

**G. Optional, site form emails through Mailgun:** FluentSMTP plugin with a Mailgun API key, entered by the owner in the WordPress admin. Same as the sister sites' later step.

Passwords and API keys are typed by the owner straight into Mailgun, Gmail or WordPress. They never go in chat, in `.env` or in this repo.

## Progress (2026-12-20)
- Live (checked by Claude in DNS): MX mxa/mxb.mailgun.org; SPF `v=spf1 include:mailgun.org ~all`; website A and www unchanged (162.159.134.42).
- Namecheap's first MX save failed with a blank error and the page showed parked-domain default records; the owner had been signed out. After signing in again, the saves worked. Lesson: do the MX switch (Custom MX) before editing the SPF record.
- DKIM (selector `mx`), DMARC and tracking CNAME were saved with the full domain in the Host field, so Namecheap doubled it (`_dmarc.roofing-bloomingtonil.com.roofing-bloomingtonil.com`, etc.). Fix: Host must be only `mx._domainkey`, `_dmarc`, `email`.
- Correction: the Mailgun log entries the owner saw were older mail for other domains; the Bloomington tests never reached the log. Claude asked Mailgun's mail server (mxa.mailgun.org, no message sent) whether it takes mail for info@roofing-bloomingtonil.com: `550 5.7.1 Relaying denied`, meaning Mailgun does not yet treat the domain as one it receives for. Sister sites for comparison: `info@roofingmetairiela.com` and `contact@roofing-harrisburgpa.com` 250 accepted; an unrouted Harrisburg address `550 5.0.1 Recipient rejected`. Likely cause: the domain is not verified in Mailgun yet, because DKIM sits under the doubled host name. Fix the hosts, click Verify, and re-test.
- Later 2026-12-20: owner verified the domain. Claude confirmed DKIM (`mx._domainkey`), DMARC and the `email` CNAME now sit on the right hosts. Probe again: mxb.mailgun.org `550 5.0.1 Recipient rejected` (Mailgun knows the domain, but no route matches info@); mxa.mailgun.org still `Relaying denied`. Next check: the route's recipient spelling (hyphen, no typo), its Forward action, Active/saved, and that it is in the same Mailgun account and region.
- Owner switched the address to `contact@` and set the route: Match recipient `contact@roofing-bloomingtonil.com`, forward to the owner and the VA, stop(), priority 0. Probe (no message sent): mxb.mailgun.org (34.149.254.5) `250 Recipient address accepted`; mxa.mailgun.org (34.36.182.139) still `550 5.7.1 Relaying denied`, though it accepts the sister sites' addresses. Because a 550 is a permanent refusal, a sender that reaches mxa first may bounce instead of trying mxb. Re-check after Mailgun syncs; open a Mailgun support ticket if mxa keeps refusing.
- (Superseded) Mailgun logs show the test messages accepted and delivered, but nothing appeared in Gmail. Being checked: whether the test was sent from the same Gmail it forwards to (Gmail hides those), the forward address in the route, and Gmail spam and All Mail.

- **Working 2026-12-20:** both Mailgun mail servers accept contact@ (probe 250 on both); the owner's test emails arrive. Remaining optional steps: F (reply from contact@ in Gmail) and G (site form emails through Mailgun).

## Open
- ~~Owner to do steps A–E.~~ Done and tested 2026-12-20.
- Whether a Namecheap `info@` forward was already created on 2026-12-19 (it stops working at step B3 either way).
- Mailgun's on-screen labels were not checked inside the control panel (Claude has no Mailgun login); menu names follow Mailgun's docs.
