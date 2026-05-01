# natural.clinic — Zoho CRM Proposal Integration

End-to-end guide for connecting the Apple-style proposal generation system to Zoho CRM. Sales reps click a button on a Deal — within ~10 seconds, a fully-branded PDF is attached to the record.

---

## Architecture Overview

```
┌─────────────────┐         ┌──────────────────┐         ┌──────────────────┐
│   Zoho CRM      │  HTTPS  │   Webhook Server │  HTTPS  │   Zoho API       │
│   (Deal page)   │────────▶│   (Python/Flask) │────────▶│   (Files API)    │
│   "Generate"    │         │   WeasyPrint     │         │   PDF attached   │
│   button click  │         │   PDF builder    │         │   to Deal record │
└─────────────────┘         └──────────────────┘         └──────────────────┘
       ▲                                                          │
       │                                                          │
       └──────────────────────────────────────────────────────────┘
                          PDF appears in Deal attachments
```

**The webhook server runs separately from Zoho** because WeasyPrint (our PDF library) requires a Linux environment with system fonts and graphics libraries — Zoho's Deluge sandbox can't run it.

---

## Phase 1 — Set Up Zoho API Access

### 1.1 Create a Self Client (OAuth credentials)

1. Go to **https://api-console.zoho.eu/** (use `.com` if your account is in US region)
2. Click **Add Client** → **Self Client**
3. Note the **Client ID** and **Client Secret** — you'll need these
4. Open **Generate Code** tab
5. Scope: `ZohoCRM.modules.ALL,ZohoCRM.users.READ,ZohoCRM.coql.READ`
6. Time duration: 10 minutes
7. Click **Create** → copy the grant token immediately

### 1.2 Exchange grant token for a refresh_token

On any machine with `curl`:

```bash
curl -X POST https://accounts.zoho.eu/oauth/v2/token \
  -d "grant_type=authorization_code" \
  -d "client_id=YOUR_CLIENT_ID" \
  -d "client_secret=YOUR_CLIENT_SECRET" \
  -d "code=THE_GRANT_TOKEN_FROM_STEP_1.7"
```

Response will include `refresh_token` — **save this**, it doesn't expire (until manually revoked) and is used to get short-lived access tokens.

### 1.3 Verify the credentials

```bash
# Test access token generation
curl -X POST https://accounts.zoho.eu/oauth/v2/token \
  -d "refresh_token=YOUR_REFRESH_TOKEN" \
  -d "client_id=YOUR_CLIENT_ID" \
  -d "client_secret=YOUR_CLIENT_SECRET" \
  -d "grant_type=refresh_token"
```

Should return `{"access_token": "1000.xxx...", "expires_in": 3600, ...}`.

---

## Phase 2 — Create Custom Fields in Zoho

In **Setup → Customization → Modules → Deals → Layouts**, add these fields:

| Field Name              | Type             | Notes                                    |
|-------------------------|------------------|------------------------------------------|
| Proposal_Status         | Picklist         | Pending, Generated, Sent, Accepted, Lost |
| Proposal_Generated_At   | Date/Time        | Auto-set by webhook                      |
| Last_Proposal_Filename  | Single Line      | Auto-set by webhook                      |
| Bundle_Discount_Pct     | Number (0–100)   | For combined multi-discipline plans      |
| Proposal_Sent_At        | Date/Time        | Auto-set when emailed                    |

Apart from these, your existing **Products module** must have entries with `Product_Code` matching our internal SKUs:

- Hair packages: `E4001`, `E4002`, `E4003`
- Hair add-ons: `E4006`–`E4007`, `E3001`–`E3605`
- Dental implants/prosthetics: `E1002`–`E1023`, `E1101`–`E1112`
- Dental procedures: `E1201`–`E1236`
- Aesthetic procedures: `E2001`–`E2603`, `E2317` (J Plasma), `E11102`

If you don't have these yet — bulk-import them using the Products module CSV import. We can generate a CSV from our `*_catalog.py` files; ask if you need this.

---

## Phase 3 — Deploy the Webhook Server

You have several options. Pick based on your team's comfort level.

### Option A — VPS (cheapest, ~$5–10/month)

Hetzner, DigitalOcean, or Linode. Ubuntu 22.04 LTS is fine.

```bash
# On the VPS
git clone https://github.com/your-org/natural-clinic-proposals.git
cd natural-clinic-proposals/integration

# Copy environment file and fill in real values
cp .env.example .env
nano .env

# Build and run with Docker
docker build -t natural-proposals -f Dockerfile ..
docker run -d \
  --name proposals \
  --restart unless-stopped \
  --env-file .env \
  -p 5000:5000 \
  -v /var/proposals:/tmp/proposals \
  natural-proposals

# Set up nginx as reverse proxy with HTTPS (Let's Encrypt)
sudo apt install nginx certbot python3-certbot-nginx
sudo certbot --nginx -d proposals.your-domain.com
```

Nginx config (`/etc/nginx/sites-available/proposals`):

```nginx
server {
    server_name proposals.your-domain.com;

    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_read_timeout 120s;
        client_max_body_size 10M;
    }

    listen 443 ssl;
    ssl_certificate /etc/letsencrypt/live/proposals.your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/proposals.your-domain.com/privkey.pem;
}
```

### Option B — Google Cloud Run (serverless, scales to zero)

```bash
# Build and push to Google Container Registry
gcloud builds submit --tag gcr.io/your-project/natural-proposals

# Deploy
gcloud run deploy natural-proposals \
  --image gcr.io/your-project/natural-proposals \
  --platform managed \
  --region europe-west1 \
  --allow-unauthenticated \
  --memory 512Mi \
  --timeout 120 \
  --set-env-vars "ZOHO_CLIENT_ID=...,ZOHO_CLIENT_SECRET=...,ZOHO_REFRESH_TOKEN=...,WEBHOOK_SECRET=..."
```

Cloud Run gives you a HTTPS URL out of the box, scales automatically, costs ~$0–5/month at low volume.

### Option C — Render / Railway (one-click deploy)

These platforms detect the Dockerfile automatically. Free tier works for low volume; ~$7/month for production. Connect your GitHub repo, set environment variables in the dashboard, and deploy.

---

## Phase 4 — Connect Zoho to Your Webhook

### 4.1 Create the Deluge function

1. **Setup → Developer Hub → Functions → New Function**
2. Display Name: `Generate Proposal PDF`
3. Function Name: `generate_proposal_pdf`
4. Module: `Standalone`
5. Argument: `dealId` (String)
6. Paste the code from `zoho_deluge_function.txt` (replace `WEBHOOK_URL` and `WEBHOOK_SECRET` with your values)
7. **Save** and **Execute** to test syntax

### 4.2 Create the custom button

1. **Setup → Customization → Modules → Deals → Links and Buttons**
2. **Create Button**
   - Button Name: `Generate Proposal`
   - Display in: `View Page` (Detail Page)
   - Action: `From Deluge Function`
   - Choose: `generate_proposal_pdf`
   - Map argument: `dealId` → `${Deals.id}`
3. **Save**

You'll now see a "Generate Proposal" button on every Deal's detail page.

### 4.3 (Optional) Add to Quotes module

Repeat the same steps for the Quotes module if you prefer working from quotes. The webhook server already supports both — pass `"module": "Quotes"` in the payload.

---

## Phase 5 — Test the Integration

### 5.1 Smoke test the server

```bash
# From any machine
curl https://proposals.your-domain.com/health
# → {"status":"ok","version":"1.0.0"}
```

### 5.2 Test the full flow

1. Create a test Deal in Zoho:
   - Contact: any test contact
   - Products: add `E4002` (MaxDensity Complete)
2. Click **Generate Proposal**
3. Wait 5–10 seconds
4. Refresh the page — PDF should appear under **Attachments**
5. Open the PDF — verify patient name and content match

### 5.3 Test combined proposal

1. Create another Deal
2. Add multiple products from different disciplines:
   - `E4002` (Hair)
   - `E1104` × 16 (E-Max veneers)
   - `E2101` (Rhinoplasty)
3. Optional: set `Bundle_Discount_Pct = 8`
4. Click **Generate Proposal**
5. Should generate a combined multi-discipline PDF

---

## Phase 6 — Monitoring & Operations

### Logs

```bash
# On the VPS
docker logs -f proposals --tail 200

# On Cloud Run
gcloud run services logs read natural-proposals --limit 50
```

### Common errors

| Error                                   | Cause                                       | Fix                                          |
|-----------------------------------------|---------------------------------------------|----------------------------------------------|
| `401 Invalid webhook token`             | WEBHOOK_SECRET mismatch                     | Check Deluge function & .env match          |
| `502 Zoho API error: 401`               | refresh_token expired or revoked            | Regenerate via OAuth flow                    |
| `400 Deal has no products`              | Deal has no line items                      | Add products to the Deal                     |
| `400 Could not detect proposal type`    | Product codes don't match SKU pattern       | Audit Products module Product_Code values    |
| `400 No hair package SKU found`         | Hair add-ons without a base package         | Add E4001/E4002/E4003 to the Deal            |

### Backup & disaster recovery

- The webhook server is **stateless** — losing it loses no data
- Generated PDFs live in Zoho as attachments (Zoho's responsibility)
- Source of truth is the Python catalogs (`*_catalog.py`) — keep these in git
- If the server goes down, sales reps see an error message and can retry

---

## Phase 7 — Optional Enhancements

### 7.1 Auto-email proposal to patient

Already included in `zoho_deluge_function.txt` — `send_proposal_email()` function. Bind to a second button "Send to Patient".

### 7.2 Versioning proposals

If a sales rep regenerates a proposal (after editing line items), Zoho will store both attachments. Consider adding a custom field `Proposal_Version` and incrementing on each generation.

### 7.3 Multi-language proposals

Pass `language` parameter through the webhook → translate strings in the proposal generators. Catalogs already separate marketing copy from layout, so swapping copy is straightforward.

### 7.4 Slack/Teams notification on generation

Add to the Deluge function:

```deluge
// after success
slackPayload = Map();
slackPayload.put("text", "Proposal generated for " + contactName + ": " + filename);
invokeurl
[
    url: "https://hooks.slack.com/services/YOUR/WEBHOOK/URL"
    type: POST
    parameters: slackPayload.toString()
];
```

### 7.5 Quote analytics

Track which package combinations convert best by querying Zoho with COQL. Store the proposal's product mix as JSON in a custom field `Proposal_Snapshot` so historical proposals don't depend on later product changes.

---

## Cost Estimate

| Component                | Monthly Cost |
|--------------------------|--------------|
| Webhook hosting (VPS)    | $5–10        |
| Domain + SSL             | $1 (covered by Let's Encrypt) |
| Zoho CRM                 | already paid |
| **Total additional**     | **$5–10**    |

For ~100 proposals/month this is nothing. At 1,000+/month, consider Cloud Run for autoscaling.

---

## Going Further

When you're ready, we can:

- **Build a Deluge UI** that lets reps preview/edit the proposal before generating
- **Add e-signature** via DocuSign or Zoho Sign integration
- **Build Quote → Sales Order → Invoice** automation once proposal is accepted
- **Add patient portal** for proposals (custom domain, web view of the PDF)

Open the issues, tell me what's most pressing, and we'll prioritize.
