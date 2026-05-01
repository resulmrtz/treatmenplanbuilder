"""
natural.clinic — Zoho CRM Proposal Generation Service
====================================================

Production-ready Flask webhook server that:
1. Receives a webhook from Zoho CRM (when a Deal/Quote button is clicked)
2. Fetches the Deal/Quote details + line items from Zoho API
3. Maps Zoho products to our internal catalog
4. Generates the appropriate proposal PDF (hair / dental / aesthetic / combined)
5. Uploads the PDF back to the Deal/Quote as an attachment
6. Returns success status to CRM

Deployment options:
- VPS (DigitalOcean/Hetzner): cheapest, Docker + nginx + gunicorn
- AWS ECS / Cloud Run: serverless containers, scales to zero
- Heroku / Render / Railway: simplest, ~$10/month

Configuration via environment variables (see .env.example).
"""

import os
import json
import logging
import hmac
import hashlib
import time
from pathlib import Path
from datetime import datetime, timedelta
from io import BytesIO

from flask import Flask, request, jsonify, abort
import requests

# Add proposals folder to path so we can import generators
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from generate_apple import generate_pdf as gen_hair_pdf, PACKAGES as HAIR_PACKAGES
from generate_dental import (
    generate_pdf as gen_dental_pdf,
    custom_plan as dental_custom_plan,
    PLANS as DENTAL_PLANS,
)
from generate_aesthetic import (
    generate_pdf as gen_aesthetic_pdf,
    aesthetic_plan,
)
from generate_combined import (
    CombinedPlan,
    generate_pdf as gen_combined_pdf,
)


# ==============================================================
# CONFIGURATION
# ==============================================================
class Config:
    """Loaded from environment variables. Never commit secrets."""

    # Zoho OAuth credentials (from Zoho API Console)
    ZOHO_CLIENT_ID = os.getenv("ZOHO_CLIENT_ID")
    ZOHO_CLIENT_SECRET = os.getenv("ZOHO_CLIENT_SECRET")
    ZOHO_REFRESH_TOKEN = os.getenv("ZOHO_REFRESH_TOKEN")

    # Zoho region — affects API endpoint
    # Options: com, eu, in, com.au, jp, com.cn (default: eu for Türkiye region)
    ZOHO_REGION = os.getenv("ZOHO_REGION", "eu")

    # Webhook security: a shared secret you set in Zoho Custom Function
    # Must be passed as 'X-Zoho-Webhook-Token' header on every request
    WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

    # Where to save PDFs locally before upload
    OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", "/tmp/proposals"))

    @property
    def zoho_api_base(self):
        return f"https://www.zohoapis.{self.ZOHO_REGION}/crm/v6"

    @property
    def zoho_auth_url(self):
        return f"https://accounts.zoho.{self.ZOHO_REGION}/oauth/v2/token"


config = Config()
config.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ==============================================================
# LOGGING
# ==============================================================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("proposals")


# ==============================================================
# ZOHO API CLIENT
# ==============================================================
class ZohoClient:
    """
    Thin wrapper around Zoho CRM REST API.
    Handles OAuth token refresh automatically (tokens expire after 1 hour).
    """

    def __init__(self):
        self._access_token = None
        self._token_expires_at = 0

    def _refresh_access_token(self):
        """Exchange refresh_token for a new short-lived access_token."""
        logger.info("Refreshing Zoho access token...")
        resp = requests.post(
            config.zoho_auth_url,
            data={
                "refresh_token": config.ZOHO_REFRESH_TOKEN,
                "client_id": config.ZOHO_CLIENT_ID,
                "client_secret": config.ZOHO_CLIENT_SECRET,
                "grant_type": "refresh_token",
            },
            timeout=15,
        )
        resp.raise_for_status()
        data = resp.json()
        if "access_token" not in data:
            raise RuntimeError(f"Token refresh failed: {data}")
        self._access_token = data["access_token"]
        # tokens last 3600s — refresh 60s early to be safe
        self._token_expires_at = time.time() + data.get("expires_in", 3600) - 60
        logger.info("Token refreshed.")

    def _ensure_token(self):
        if not self._access_token or time.time() >= self._token_expires_at:
            self._refresh_access_token()

    def _headers(self, extra=None):
        self._ensure_token()
        h = {"Authorization": f"Zoho-oauthtoken {self._access_token}"}
        if extra:
            h.update(extra)
        return h

    # ---------------------------------------------------------
    # Read operations
    # ---------------------------------------------------------
    def get_record(self, module, record_id):
        """Fetch a single record. module = Deals / Quotes / Contacts / etc."""
        url = f"{config.zoho_api_base}/{module}/{record_id}"
        resp = requests.get(url, headers=self._headers(), timeout=15)
        resp.raise_for_status()
        return resp.json()["data"][0]

    def get_related_records(self, module, record_id, related_list):
        """Fetch related records (e.g. Products on a Deal/Quote)."""
        url = f"{config.zoho_api_base}/{module}/{record_id}/{related_list}"
        resp = requests.get(url, headers=self._headers(), timeout=15)
        if resp.status_code == 204:
            return []  # no related records
        resp.raise_for_status()
        return resp.json().get("data", [])

    # ---------------------------------------------------------
    # File upload — attach PDF to a Zoho record
    # ---------------------------------------------------------
    def upload_attachment(self, module, record_id, filename, file_bytes):
        """Upload a file as an attachment on a Zoho record."""
        url = f"{config.zoho_api_base}/{module}/{record_id}/Attachments"
        files = {"file": (filename, file_bytes, "application/pdf")}
        resp = requests.post(
            url,
            headers=self._headers(),
            files=files,
            timeout=30,
        )
        resp.raise_for_status()
        result = resp.json()
        logger.info(f"Uploaded {filename} to {module}/{record_id}: {result}")
        return result

    # ---------------------------------------------------------
    # Update — write back proposal status / file ID
    # ---------------------------------------------------------
    def update_record(self, module, record_id, fields):
        """Update fields on a Zoho record (e.g. set Proposal_Status)."""
        url = f"{config.zoho_api_base}/{module}/{record_id}"
        payload = {"data": [fields]}
        resp = requests.put(
            url,
            headers=self._headers({"Content-Type": "application/json"}),
            json=payload,
            timeout=15,
        )
        resp.raise_for_status()
        return resp.json()


zoho = ZohoClient()


# ==============================================================
# ZOHO ↔ INTERNAL CATALOG MAPPING
# ==============================================================
# The Zoho Products module stores items by SKU/Product_Code.
# Our internal catalogs already use these as IDs (E2001, E1102, etc.)
# so the mapping is mostly direct, but we centralize it here for safety.

PROPOSAL_TYPE_HAIR = "hair"
PROPOSAL_TYPE_DENTAL = "dental"
PROPOSAL_TYPE_AESTHETIC = "aesthetic"
PROPOSAL_TYPE_COMBINED = "combined"


def detect_proposal_type(line_items):
    """
    Given a list of Zoho Products on the deal, decide which proposal generator to use.
    """
    has_hair = any(p["Product_Code"].startswith(("E40", "E60", "E36"))
                   for p in line_items)
    has_dental = any(p["Product_Code"].startswith(("E10", "E11", "E12"))
                     for p in line_items)
    has_aesthetic = any(p["Product_Code"].startswith(("E20", "E21", "E22", "E23", "E24", "E25", "E26"))
                        for p in line_items)

    disciplines = sum([has_hair, has_dental, has_aesthetic])
    if disciplines >= 2:
        return PROPOSAL_TYPE_COMBINED
    if has_hair:
        return PROPOSAL_TYPE_HAIR
    if has_dental:
        return PROPOSAL_TYPE_DENTAL
    if has_aesthetic:
        return PROPOSAL_TYPE_AESTHETIC
    return None


# ==============================================================
# PROPOSAL BUILDERS — Map Zoho data → our internal plan objects
# ==============================================================

def build_hair_plan(deal, line_items):
    """
    Determine which hair package this deal corresponds to.
    Looks for a package SKU (E4001/E4002/E4003) in the line items.
    """
    package_skus = {p["Product_Code"] for p in line_items
                    if p["Product_Code"].startswith("E40")}
    pkg_id = None
    for sku in ("E4003", "E4002", "E4001"):  # prefer richest package
        if sku in package_skus:
            pkg_id = sku
            break

    if not pkg_id:
        raise ValueError(f"No hair package SKU found on deal. Line items: {[p['Product_Code'] for p in line_items]}")

    # Find matching internal package
    for pkg in HAIR_PACKAGES:
        if pkg.get("catalog_id") == pkg_id or pkg["id"] == _hair_pkg_index(pkg_id):
            return pkg
    raise ValueError(f"No internal hair package matches Zoho SKU {pkg_id}")


def _hair_pkg_index(sku):
    """E4001→1, E4002→2, E4003→3"""
    return int(sku[-1])


def build_dental_plan(deal, line_items):
    """
    Build a custom dental plan from Zoho line items.
    Uses our existing custom_plan() helper from generate_dental.
    """
    item_specs = []
    for p in line_items:
        sku = p["Product_Code"]
        qty = int(p.get("quantity", 1))
        if sku.startswith(("E10", "E11", "E12")):
            item_specs.append((sku, qty))

    # Optional bundle discount from a custom field on the deal
    discount_pct = deal.get("Bundle_Discount_Pct") or 0

    deal_id = deal["id"]
    return dental_custom_plan(
        plan_id=f"DEAL-{deal_id}",
        filename=f"natural_clinic_dental_{deal_id}.pdf",
        title=deal.get("Deal_Name", "Personalized Dental Treatment"),
        subtitle="Tailored restoration plan",
        item_specs=item_specs,
        two_visit=any(p["Product_Code"].startswith("E101") for p in line_items),  # implants
        discount_pct=discount_pct,
    )


def build_aesthetic_plan(deal, line_items):
    """Build aesthetic plan from Zoho line items."""
    item_ids = []
    with_j_plasma = False
    for p in line_items:
        sku = p["Product_Code"]
        if sku == "E2317":  # J Plasma
            with_j_plasma = True
        elif sku.startswith(("E20", "E21", "E22", "E23", "E24", "E25", "E26")):
            item_ids.append(sku)

    deal_id = deal["id"]
    return aesthetic_plan(
        plan_id=f"DEAL-{deal_id}",
        filename=f"natural_clinic_aesthetic_{deal_id}.pdf",
        item_ids=item_ids,
        with_j_plasma=with_j_plasma,
        title=deal.get("Deal_Name", "Aesthetic Treatment"),
        subtitle="Tailored aesthetic plan",
    )


def build_combined_plan(deal, line_items):
    """Build a multi-discipline plan combining hair + dental + aesthetic."""
    deal_id = deal["id"]
    plan = CombinedPlan(
        plan_id=f"DEAL-{deal_id}",
        filename=f"natural_clinic_combo_{deal_id}.pdf",
        title=deal.get("Deal_Name", "Combined Treatment"),
        subtitle="A coordinated journey",
    )

    # Hair component
    hair_skus = [p["Product_Code"] for p in line_items
                 if p["Product_Code"].startswith("E40")]
    if hair_skus:
        # pick richest package
        for sku in ("E4003", "E4002", "E4001"):
            if sku in hair_skus:
                plan.set_hair_package(sku, summary="Hair restoration package")
                break

    # Dental component
    dental_specs = [
        (p["Product_Code"], int(p.get("quantity", 1)))
        for p in line_items
        if p["Product_Code"].startswith(("E10", "E11", "E12"))
    ]
    if dental_specs:
        plan.add_dental_items(dental_specs, summary="Dental treatment plan")

    # Aesthetic component
    aesth_ids = []
    with_jp = False
    for p in line_items:
        sku = p["Product_Code"]
        if sku == "E2317":
            with_jp = True
        elif sku.startswith(("E20", "E21", "E22", "E23", "E24", "E25", "E26")):
            aesth_ids.append(sku)
    if aesth_ids:
        plan.set_aesthetic(aesth_ids, with_j_plasma=with_jp, summary="Aesthetic treatment plan")

    # Bundle discount — read from a custom field on the deal
    discount = deal.get("Bundle_Discount_Pct")
    if discount:
        plan.set_bundle_discount(int(discount))

    return plan


# ==============================================================
# WEBHOOK HANDLER
# ==============================================================

def verify_webhook_token():
    """Reject requests that don't include the shared secret."""
    if not config.WEBHOOK_SECRET:
        logger.warning("WEBHOOK_SECRET not configured — rejecting all requests")
        abort(500, "Server not configured")

    # Constant-time comparison to prevent timing attacks
    received = request.headers.get("X-Zoho-Webhook-Token", "")
    if not hmac.compare_digest(received, config.WEBHOOK_SECRET):
        logger.warning(f"Webhook token mismatch from {request.remote_addr}")
        abort(401, "Invalid webhook token")


app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    """Healthcheck endpoint for monitoring."""
    return jsonify({"status": "ok", "version": "1.0.0"})


@app.route("/webhook/generate-proposal", methods=["POST"])
def generate_proposal():
    """
    Main webhook endpoint. Called when a sales rep clicks the
    "Generate Proposal" button on a Zoho Deal or Quote.

    Expected payload from Zoho Custom Function:
        {
          "deal_id": "1234567890",
          "module": "Deals",         // or "Quotes"
          "patient_name": "...",     // optional override
          "send_email": false        // optional, future use
        }
    """
    verify_webhook_token()

    try:
        payload = request.get_json(force=True)
        deal_id = payload["deal_id"]
        module = payload.get("module", "Deals")
        patient_name_override = payload.get("patient_name")
    except (KeyError, TypeError) as e:
        return jsonify({"error": f"Invalid payload: {e}"}), 400

    logger.info(f"Generating proposal for {module}/{deal_id}")

    try:
        # 1. Fetch the deal/quote from Zoho
        deal = zoho.get_record(module, deal_id)

        # 2. Fetch the line items (products) from the deal
        line_items = _normalize_line_items(deal)

        if not line_items:
            return jsonify({"error": "Deal has no products"}), 400

        # 3. Determine patient name
        patient_name = (patient_name_override
                        or deal.get("Contact_Name", {}).get("name")
                        or deal.get("Account_Name", {}).get("name")
                        or "[Patient Name]")

        # 4. Detect proposal type and build the plan
        prop_type = detect_proposal_type(line_items)
        if not prop_type:
            return jsonify({"error": "Could not detect proposal type from line items"}), 400

        logger.info(f"Building {prop_type} proposal for {patient_name}")

        # 5. Generate the PDF
        if prop_type == PROPOSAL_TYPE_HAIR:
            pkg = build_hair_plan(deal, line_items)
            pdf_path = gen_hair_pdf(pkg, patient_name=patient_name)
        elif prop_type == PROPOSAL_TYPE_DENTAL:
            plan = build_dental_plan(deal, line_items)
            pdf_path = gen_dental_pdf(plan, patient_name=patient_name)
        elif prop_type == PROPOSAL_TYPE_AESTHETIC:
            plan = build_aesthetic_plan(deal, line_items)
            pdf_path = gen_aesthetic_pdf(plan, patient_name=patient_name)
        elif prop_type == PROPOSAL_TYPE_COMBINED:
            plan = build_combined_plan(deal, line_items)
            pdf_path = gen_combined_pdf(plan, patient_name=patient_name)
        else:
            return jsonify({"error": f"Unknown proposal type: {prop_type}"}), 500

        # 6. Read the PDF bytes and upload to Zoho
        pdf_bytes = Path(pdf_path).read_bytes()
        filename = f"natural-clinic-proposal-{deal_id}-{datetime.now().strftime('%Y%m%d')}.pdf"

        upload_result = zoho.upload_attachment(module, deal_id, filename, pdf_bytes)

        # 7. Update Zoho record with status (optional, requires custom field)
        try:
            zoho.update_record(module, deal_id, {
                "Proposal_Generated_At": datetime.now().isoformat(),
                "Proposal_Status": "Generated",
            })
        except Exception as e:
            logger.warning(f"Could not update Proposal_Status field (might not exist): {e}")

        logger.info(f"Successfully generated proposal {filename}")
        return jsonify({
            "status": "success",
            "filename": filename,
            "proposal_type": prop_type,
            "size_kb": round(len(pdf_bytes) / 1024, 1),
            "zoho_attachment": upload_result,
        }), 200

    except requests.HTTPError as e:
        logger.error(f"Zoho API error: {e.response.text}")
        return jsonify({"error": f"Zoho API error: {e.response.status_code}"}), 502
    except ValueError as e:
        logger.error(f"Plan building error: {e}")
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        logger.exception("Unexpected error generating proposal")
        return jsonify({"error": f"Internal error: {e}"}), 500


def _normalize_line_items(deal):
    """
    Zoho returns line items as 'Product_Details' on Deals or
    via a related list on Quotes/Sales Orders. Normalize both.
    """
    if "Product_Details" in deal and deal["Product_Details"]:
        return [
            {
                "Product_Code": item.get("product", {}).get("Product_Code"),
                "Product_Name": item.get("product", {}).get("name"),
                "quantity": item.get("quantity", 1),
                "list_price": item.get("list_price", 0),
            }
            for item in deal["Product_Details"]
            if item.get("product", {}).get("Product_Code")
        ]

    # For Quotes module, line items may be under 'Quoted_Items'
    if "Quoted_Items" in deal:
        return [
            {
                "Product_Code": item.get("Product_Code"),
                "Product_Name": item.get("Product_Name"),
                "quantity": item.get("Quantity", 1),
                "list_price": item.get("List_Price", 0),
            }
            for item in deal["Quoted_Items"]
        ]

    return []


# ==============================================================
# DEV / TESTING
# ==============================================================
if __name__ == "__main__":
    # In production, run with gunicorn:
    #   gunicorn -w 2 -b 0.0.0.0:5000 webhook_server:app --timeout 120
    app.run(host="0.0.0.0", port=5000, debug=False)
