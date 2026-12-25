"""Tenders, vacancies, staff orders and market auctions are not policy records."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import fetch_all  # noqa: E402
from housekeeping import is_housekeeping  # noqa: E402

DROPPED = [
    ("manipur_govt", "E-Tender Notification for Selection of Strategic Implementation Partner"),
    ("manipur_govt", "Tentative Seniority List for MFS Grade-II"),
    ("manipur_govt", "Hacked by trenggalek6etar"),
    ("manipur_govt", "Transfer and Posting order for some IPS/MPS officers with immediate effect"),
    ("ladakh_govt", "Memorandum:-Offer of Appointment Junior Assistant Reserve List."),
    ("ladakh_govt", "Order No:101-LA(GAD) of 2026:-Assignment of charge."),
    ("pfrda", "GeM Bid for Supply, provisioning, configuration and activation of enterprise generative AI tool licenses"),
    ("niti_aayog", "Public Notice - Request for Proposal (RFP) for Research Study on Missions"),
    ("cic", "Panel for Engagement of Legal Consultants on Contractual Basis"),
    ("rbi", "RBI to conduct 3-day Variable Rate Repo (VRR) auction under LAF on December 24, 2026"),
    ("rbi", "Treasury Bills: Full Auction Result"),
    ("sebi", "Appeal No. 6712 of 2026 filed by a member of the public"),
    ("nclt", "Sitting of COURT NO IV New Delhi Bench in Room no 2 on October 9 2026"),
    ("mocivil", "December 24, 2026"),
    ("trai", "Noida"),
    ("trai", "Diwali 2026"),
    ("rbi", "Scheme for writing books originally in Hindi on Economics/Banking/Financial subjects - Year 2025-26 - Declaration of Result"),
    ("ladakh_govt", "Order No.: 525 – LA(GAD) of 2026: Celebration of Ekta Diwas (National Unity Day) on 31st October, 2026."),
    ("ladakh_govt", "Order No .: 568-LA (GAD) of 2026:- Declaration of Public Holidays on the days of polling for the forthcoming elections"),
    ("pib_eci", "Ministry invites citizens to participate in Constitution Day Quiz 2026; 500 Winners to Receive Cash Rewards"),
]

KEPT = [
    ("rbi", "RBI releases the results of Forward Looking Surveys"),
    ("niti_aayog", "NITI Aayog Releases Compendium of Essays titled “Fighting Hunger and Malnutrition: The India Story”"),
    ("pib", "Agnipath Scheme for Armed Forces Recruitment, 2022"),
    ("pib", "PM Internship Scheme, 2024"),
    ("ladakh_govt", "S.O 91: Amendment Ladakh Secretariat (Subordinate) Service Recruitment Rules, 2026"),
    ("ladakh_govt", "Order No.12-F of 2026:-Mandatory examination of Abnormally Low Bids (ALBs) in public procurement"),
    ("ladakh_govt", "Inviting comments from stakeholders on the draft amendment to the Service Recruitment Rules"),
    ("manipur_govt", "Notification – Manipur State Youth Policy 2026"),
    ("sebi", "Review of certain aspects of the Closing Auction Session in the equity cash segment"),
    ("sebi", "Exemption from the requirement of mandatory merchant banker appointment"),
    ("rbi", "Reserve Bank of India (Secondary Market Transactions in Government Securities) Directions, 2026"),
    ("rbi", "Minutes of the Monetary Policy Committee Meeting, December 2 to 4, 2026"),
    ("ibbi", "Appointment of Shri Rahul Madan as Chairperson of Insolvency and Bankruptcy Board of India"),
    ("trai", "Telecom Subscription Data as on November, 2026"),
    ("pib", "Direct Benefit Transfer Launched"),
]


def test_office_business_is_dropped():
    for source, title in DROPPED:
        assert is_housekeeping(title, source), title


def test_policy_documents_are_kept():
    for source, title in KEPT:
        assert not is_housekeeping(title, source), title


def test_news_is_left_to_its_own_check():
    assert not fetch_all.is_not_policy("Vacancy notification withdrawn after e-tender row", "the_hindu_policy")


def test_the_stored_archive_holds_none():
    policies = json.loads((ROOT / "data" / "policies.json").read_text())
    left = [p["title"] for p in policies if fetch_all.is_not_policy(p["title"], p["source_id"])]
    assert not left, left[:10]
