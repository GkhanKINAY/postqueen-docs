# Contributing to the PostQueen docs

The docs at [docs.postqueen.ai](https://docs.postqueen.ai/introduction) are built by Mintlify from this repository.
Every page is an `.mdx` file, and [`docs.json`](docs.json) holds the navigation, the theme and the redirects.

## Run it locally

The Mintlify CLI needs Node.js 22.

```bash
npm i -g mint
mint dev                 # http://localhost:3000
```

Pull request previews are not on the current Mintlify plan, so check a change in `mint dev` before you merge it. Look
at it at 1440 and 390 pixels wide, in the light and the dark theme.

## Checks

Run them all before you push. CI runs the same ones on every push and pull request.

| Command | What it checks |
|---|---|
| `npm run check` | Navigation, orphans, redirects, snippet imports, card icons, internal links, frontmatter (title, description, and an icon except on endpoint pages), alt text, no em dash, no self-hosting words outside the Self-hosting tab |
| `npm run check:facts` | Banned facts (old tool counts, removed routes, the old API key location and more), channel and agent status lines against `facts/facts.json`, the MCP tool list against the app, prices, trial, refund and withdrawal numbers, refund promises the rule does not give, the removed withdrawal waiver, undefined `{{variables}}`, the `docs.json` variables against `facts/facts.json`, and the network matrix in `channels/compare.mdx` against what `scripts/build-compare.py` renders from `facts/facts.json` |
| `npm run validate` | `mint validate`: the build, failing on warnings |
| `npm run links` | `mint broken-links` |
| `npm run a11y` | `mint a11y`: contrast and alt text |
| `npm run lint:openapi` | `public-api/openapi.json` with Redocly, and its paths against the app's public routes |

`npm run check:release` is the release run: every rule on every page, and a failure on any `OVERHAUL-TODO` marker.
CI runs its checks in release mode (`DOCS_RELEASE=1`) for pushes to `main` and pull requests into `main`.

## Where things live

| Path | What it is |
|---|---|
| `introduction.mdx`, `quickstart.mdx`, `concepts.mdx`, `using/`, `channels/` | Guide tab |
| `agents/`, `mcp/`, `cli/` | AI agents tab |
| `public-api/` | API tab; `public-api/openapi.json` drives the endpoint pages and the playground |
| `public-api/build-on-postqueen.mdx`, `public-api/oauth.mdx`, `public-api/oauth/` | Add PostQueen to your app tab |
| `cloud/` | Plans and billing tab |
| `whats-new.mdx`, `support.mdx`, `faq.mdx`, `troubleshooting/`, `security-and-privacy.mdx` | Help tab (`troubleshooting/self-host` belongs to Self-hosting) |
| `installation/`, `reverse-proxies/`, `configuration/` | Self-hosting tab (`installation/development` and `configuration/create-provider` belong to Contribute) |
| `contributing/` | Contribute tab |
| `snippets/` | Reusable blocks, imported into pages |
| `facts/facts.json` | The facts pages repeat: prices, trial, the refund rule and the right of withdrawal, MCP addresses and tools, channel and agent status, and each network's matrix row (API names, how it connects, formatting, analytics), checked against the app's provider code. Generated, never edited by hand |
| `scripts/build-compare.py` | Writes the network matrix in `channels/compare.mdx` from `facts/facts.json`. Run it after the facts change |
| `_templates/` | Page templates to copy. Listed in `.mintignore`, so Mintlify never publishes them |
| `style.css`, `fonts/`, `logo/`, `images/og/` | The theme |

## Style guide

### Voice

- Write "PostQueen", never "she" or "her". No persona.
- US English. Plain sentences. No em dashes: use a comma, a colon or a new sentence.
- No narrative openers ("Imagine...", "Let's...") and no marketing adjectives. Say what happens.
- Say **channel**, not integration, on user pages. The API's word is integration; [How PostQueen works](concepts.mdx) maps
  the two once.
- Current product names only: Devin Desktop, never "formerly Windsurf". No rename notes.

### Page shape

- Start every page from its template in `_templates/`: `guide-task.mdx`, `channel.mdx`, `agent.mdx` or
  `api-settings.mdx`. Keep the section order.
- Guide task pages run 300 to 600 words and open with a **Where:** line naming the screen.
- Quote the app's labels in bold exactly as the app's English strings show them, and error messages exactly.
- At most one screenshot per page, taken from a throwaway local stack with demo channels, never from a real account.
- Frontmatter always has `title`, `description` and `icon`. Endpoint pages (`openapi:`) skip the icon: the sidebar shows the method instead.

### Facts

- Describe the product as it works in production (owner, 2026-09-24). Every network is documented as available:
  no status line, no **In review** or **Soon** badge on a network, and no platform-review limits such as "testers
  only", "only accounts with a role on the app" or "posts stay private until the audit". **Soon** is only for what is
  not built or published yet: Make, Zapier and clipping. Conditions the product itself enforces
  stay (X after the trial, Hashnode Pro). An agent page says how to connect, never what PostQueen has or has not
  tested: no status line, no "not tested yet".
- Every number has one owner. Prices, the trial, the refund window, the withdrawal days and tool counts come from
  `docs.json` variables (`{{trialDays}}`, `{{refundWindowDays}}`, `{{withdrawalDays}}`, `{{priceCreator}}`,
  `{{mcpToolsKey}}`, `{{mcpToolsOauth}}`, `{{mcpKeyUrl}}`, `{{mcpBearerUrl}}`, `{{apiBase}}` ...), or the page links
  to the page that owns the fact.
- One tariff for everyone from 15 January 2027 (owner, 2026-12-08): from that day every account is on the current
  Terms and every subscription on the current credits and prices. The older arrangements below hold until
  14 January 2027 (the earlier refund promise: for charges made up to that day), so a sentence about one says so and
  says what applies from 15 January 2027: it must stay true on both sides of the date. Both dates are in
  `facts/facts.json` (`credits.legacyUntil` and `credits.oneTariffFrom`, repeated in `refund`) and follow the app's
  `oneTariffFrom`. If the app's date moves, every such sentence moves with it.
- The current Terms of Service apply to accounts created from their publish day; older accounts stay on the earlier
  Terms (owner, 2026-10-21) until 14 January 2027. For new accounts, and for every charge made from 15 January 2027, a
  refund is at most one month's plan fee per account within the refund window, with no yearly charges under that
  rule. Older accounts keep the earlier promise for every charge made up to 14 January 2027, also when they ask after
  that day (owner, 2026-12-08), and only a sentence that says "Accounts created before" may state it: any such charge,
  monthly or yearly, is refunded in full if you ask within 30 days of it. The right of withdrawal for
  consumers in the EU, the EEA and the UK applies to every account. Credits follow the same split: a yearly plan bought
  from the publish day adds its credits once a month, and one bought before keeps getting the whole year's credits at
  the start of each yearly period until 14 January 2027. From its first yearly period that starts on or after
  15 January 2027 it adds them once a month too, and credits already added stay.
- Credits have two price lists (owner, 2026-10-23) until 14 January 2027. Subscriptions started from 23 October 2026
  get the current one: the plans' monthly credits and what images, video, X and the AI features cost. Pages state only
  that list, and two sentences cover the rest: "Subscriptions started before 23 October 2026 keep the credits and
  prices they started with until 14 January 2027. From 15 January 2027 every subscription is on the current credits
  and prices, and credits already added stay." Credit packs cost the same for everyone. The plans' credits are in
  `facts/facts.json` (`monthlyCredits`), generated from `PLAN_MONTHLY_CREDITS` in the app's `pricing.ts`, which holds
  every other price too.
- Channel and agent pages carry no status line. `check:facts` fails a page with a `ChannelStatus` line, a review
  note ("In review", "testers", "until Meta approves" ...) or an agent test status.
- Examples may use any network. Bluesky, WordPress, DEV and Nostr need no sign-in page, so they are the easiest to
  try.
- User tabs (Guide, AI agents, API, Add PostQueen to your app, Plans and billing, Help) never mention self-hosting,
  PostQueen as open source, AGPL, Docker, `.env` or a server environment variable (`scripts/env-names.txt`). The CLI's
  `POSTQUEEN_API_KEY` is fine. The docs home carries the one fork line, and its **Pick your path** cards link into
  Self-hosting and Contribute. Two pages are allowed the words, never the variables: the Plans and billing overview,
  for its table of the cloud against your own server (owner, 2026-12-09), and What's new, whose lines for your own
  server start with **Self-hosting:**. The Contribute tab is for people who run the code and follows the Self-hosting
  rules.
- Never document `/mcp-oauth-claude` or `/mcp-oauth-chatgpt`. Clipping is documented, as **Soon** until the app
  switches it on. The API key is under
  **Connections > API key**, and only a workspace Admin or Super Admin can reveal it.
- API examples send the raw key: `Authorization: YOUR_API_KEY`. The API also takes it after `Bearer ` (app v3.6.183),
  which the API overview and the OAuth pages say; examples on `/public/v1` never use the prefix.

### Mintlify mechanics that bite

- **Snippets are imported, never included with `<Snippet file>`**, which renders nothing:
  `import NeverShare from '/snippets/never-share.mdx';` then `<NeverShare />`. Component snippets export by name:
  `import { ChannelStatus } from '/snippets/status-badge.mdx';`.
- **Variable names are camelCase.** Mintlify leaves `{{trial-days}}` unreplaced and the MDX parser then fails on it.
  An expression that is not a variable, such as n8n's `{{ $json.id }}`, is safe inside a code block only.
- **A bare URL inside a JSX link becomes a second link.** Mintlify autolinks `https://...` text, and a link inside
  `<a>` breaks hydration. Write it as `{"https://..."}` there.
- **Tables inside JSX are markdown tables**, with blank lines around them. A hand-written `<table>` with line breaks
  between rows breaks hydration.
- `<footer>` is dropped from MDX. Use a `<div>`.
- **Icons are Lucide names** (`icons.library` is `lucide`, Mintlify serves v1.16.0). Lucide draws no brand marks: a
  card that needs a network's logo uses its file in `/images/channels/`.
- Internal links point at the page's current path, never at a redirect source. `npm run check` fails on a link through
  a redirect.
- Every image has alt text. Wrap illustrations in `<Frame>`.

### Moving or removing a page

Add a redirect to `docs.json` for the old path in the same change, and point every internal link at the new path.
The app links about forty docs paths; those must keep resolving.

## The overhaul

On the `docs/overhaul` branch every page that still waits for its rewrite carries a marker right after its
frontmatter:

```mdx
{/* OVERHAUL-TODO(B7): write it from _templates/agent.mdx. Sources: ... */}
```

The batch named in the marker owns the page. `grep -rl "OVERHAUL-TODO(B7)" --include="*.mdx" .` lists a batch's
pages. Remove the marker when the page is done: from then on the page must pass every rule above, and the relaxed
checks that marked pages get stop applying to it. A release run fails while any marker is left.

## Pull requests

Follow [the pull request template](.github/PULL_REQUEST_TEMPLATE.md). Report a mistake in the docs as an issue here,
and a bug in the app on [postqueen-app](https://github.com/GkhanKINAY/postqueen-app/issues).
