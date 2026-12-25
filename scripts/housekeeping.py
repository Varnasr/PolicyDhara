"""Official web pages list far more than policy: tenders, vacancies, staff
transfers, market auctions, festival greetings, and now and then a defaced
page. `is_housekeeping` names those titles so that they are never kept.

It is applied to official sources only. A newspaper story about recruitment or
a tender can be about policy, and news has its own relevance check.
"""
import re

_X = re.I | re.X

# Dropped whatever else the title says.
_ALWAYS = re.compile(r"""
    \be-?tenders?\b | \btender\s+(notice|notification|corrigendum|document|no\b) |
    ^corrigendum\d*\s+(for|to|restoration)\b(?!.*\border\b) | \bsigned\s+corrigendum\b | \bcorrigendum\b.*\btender\b |
    \bpre-?\s?bid\b | \blist\s+of\s+bidders?\b | \bgem\s+bid\b | \bquotations?\s+(for|are|invited)\b |
    \b(notice|notification)\s+inviting\s+(tender|bid|quotation|request|expression|proposal)s? |
    \b(request|requests|invitation|inviting|invitations)\s+(for|of|to)?\s*(proposals?|quotations?|empanelment|expressions?\s+of\s+interest)\b |
    \bempanelment\s+of\b | \be-?auction\s+of\s+(residential|flat|land|plot|vehicle|scrap|propert)\w* |
    \bhacked\s+by\b | ^\w*test_[0-9a-f]{6,} |
    \boffer\s+of\s+appointment\b | \bappointment\s+order\b | \b(select|elect|waiting|reserve)\s+lists?\b |
    \b(candidates?|applications?)\b.*\b(shortlisted|for\s+(the\s+)?(appointment|recruitment|document\s+verification)|to\s+the\s+post)\b |
    \bshortlisted\s+candidates\b | \bappointment\s+of\s+(a\s+)?candidates?\b |
    \b(eligible\s+and\s+rejected|rejected)\s+list\b | \bselection\s+of\s+cand\w+\b |
    \bverification\s+pertaining\s+to\s+recruitment\b | \bform\s+submission\s+regarding\s+the\s+recruitment\b |
    \bseniority\s+list\b | \bseniority\s+from\b |
    \b(walk-?\s?in\s+interview|admit\s+card|call\s+letters?|vacanc(y|ies)\s+(notice|circular|notification))\b |
    \bfilling\s+up\s+of\b.*\bposts?\b | \bengagement\s+of\s+(legal\s+)?(consultants?|young\s+professionals?|interns?)\b |
    \b(overnight|\d+-?day)\s+variable\s+rate\s+(reverse\s+)?repo\b | \bunderwriting\s+auction\b | \bt-?bill\s+auction\b |
    \bauction\s+of\s+(\d+-?day|treasury|government|state\s+government)\b |
    ^(treasury\s+bills|government\s+stock|(result:?\s.*)?state\s+government\s+securities)\b.*\bauction\b |
    ^result\b.*\bauction\b | ^conversion\s?/\s?switch\s+of\b |
    \bscheduled\s+maintenance\s+of\s+the\s+website\b | ^sitting\s+of\s+court\b | ^(discover|read|view|know)\s+more$ | \bclick\s+here\s+for\s+more\s+information$ |
    ^(merry\s+christmas|happy\s|diwali\b|bhai\s+dooj|dussehra|trai\s+festive) |
    ^(doc|toc|recent\s+list|book\s+alert)\s+[a-z]{3,9}\s+\d{4}$ |
    \b(details\s+of\s+nodal\s+officers?|nodal\s+officers?\s+details)\b |
    \bofficial\s+email\s+id\b.*\bchanged\b | \btheir\s+mobile\s+numbers\b |
    ^appeal\s+no\.?\s | \bnotices?\s+of\s+attachment\b | \bsebi\s+special\s+court\b |
    \bconviction\s+by\s+the\s+special\s+court\b | \binitiation\s+of\s+prosecution\b |
    \bdeclaration\s+of\s+results?\b(?!.*\belection) | \bwinners?\b.*\b(cash\s+rewards?|prizes?)\b | \bto\s+felicitate\s+winners\b |
    ^achievement\s+(ms|mr|mrs|dr|prof)\b | \bcelebrat(ion|ing|es|ed)\b.*\b(diwas|divwas|pakhwada|jayanti|national\s+unity\s+day|constitution\s+day)\b |
    \b(diwas|divwas|pakhwada|jayanti|day)\b(\s+\d{4})?\s+(to\s+be\s+)?celebrat(ed|ion|ions)\b |
    \bdeclaration\s+of\s+(public\s+|local\s+)?holidays?\b |
    \bissued\s+under\s+rc\b | \border\s+in\s+respect\s+of\b | ^list\s+of\s+properties\s+of\b
""", _X)

# Staff orders. Kept when the title is about the rules that govern them.
_STAFF = re.compile(r"""
    \btransfers?\s*(,|and|&)\s*posting | \bposting\s+and\s+placement\b | \bearned\s+leave\s+of\b | \brelieving\s+of\b |
    \bassignment\s+of\s+(additional\s+)?charges?\b | \b(additional|assignment\s+of)\s+charges?\s+(to|of)\s+(officers|the\s+posts?|jkas)\b |
    \bpromotion\s+(of|to\s+the\s+post\s+of)\b | \bpromotion\s+of\s+officers\b | \bappoint\s+by\s+promotion\b |
    \bregulari[sz]ation\s+of\s+in-?charge\b | \battach\s+some\s+officer | \blist\s+of\s+ias\b |
    \bappointment\s+(of|to\s+the\s+post\s+of)\s+(a\s+)?(junior|legal\s+assistant|accounts?\s+assistant|functional\s+heads?|nodal\s+officers?) |
    \bfunctional\s+heads?\s+and\s+nodal\s+officers?\b | \bnomination\s+of\s+nodal\s+officer\b |
    \bplacement\s+of\s+officers\b | \bexecutive\s+record\b.*\bofficers\b | \ballocation\s+of\s+(additional\s+)?(posts|departments)\b |
    \btransfer\s+of\s+receptionist\b | \brecruitment\b
""", _X)
_RULES = re.compile(
    r"\b(rules?|RRs|regulations?|scheme|policy|act|bill|draft|guidelines?|directions?|amendment|framework|reform\w*)\b", re.I)

_MONTH = r"(january|february|march|april|may|june|july|august|september|october|november|december)"
_ONLY_A_DATE = re.compile(rf"^(\d{{1,2}}\s+{_MONTH}|{_MONTH}\s+\d{{1,2}}),?\s+\d{{4}}$", re.I)

# TRAI's site labels each drive test with the bare place name ("Noida"), beside
# a press release that says what was measured. The label alone says nothing.
_TRAI_SUBJECT = re.compile(
    r"trai|tele|network|tariff|regulat|service|consult|recommend|direction|order|guideline|data|"
    r"performance|broadband|spectrum|interconnect|licen|report|paper|draft|comment|workshop|register|calls?\b", re.I)


def is_housekeeping(title: str, source_id: str = "") -> bool:
    """True for a title that is office business and not a policy record."""
    title = (title or "").strip()
    if _ALWAYS.search(title) or _ONLY_A_DATE.match(title):
        return True
    if _STAFF.search(title) and not _RULES.search(title):
        return True
    return source_id == "trai" and not _TRAI_SUBJECT.search(title)
