"""
30 hardcoded ticket scenarios across 3 difficulty levels.
No database needed — pure Python dictionaries.

PRIORITY LEVELS: low | medium | high | critical
TEAMS:           billing | technical | security | general
"""

TASKS = {

    # =========================================================
    # TASK 1 — EASY: Simple Billing Routing
    # Agent must identify billing issues and route correctly.
    # Clear single-signal tickets. Priority is obvious.
    # =========================================================
    "task_easy": {
        "name": "Basic Billing Ticket Routing",
        "description": (
            "Route straightforward billing complaints to the billing team "
            "with the correct priority. Tickets have clear, single signals."
        ),
        "difficulty": "easy",
        "tickets": [
            {
                "ticket_id": "E001",
                "subject": "I was charged twice this month",
                "body": (
                    "Hi, I noticed two charges of $29.99 on my credit card this month. "
                    "Both appeared on the 3rd. I only have one subscription. "
                    "Please refund the duplicate. My order reference is ORD-5521."
                ),
                "customer_tier": "pro",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "high",
                    "team": "billing",
                    "required_keywords": ["charge", "refund", "apologize"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.2, "high": 0.4, "medium": 0.2, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "E002",
                "subject": "Cannot find my invoice from last month",
                "body": (
                    "Hello, I need the invoice for March 2025 for my company expense report. "
                    "I checked my email and the billing portal but cannot find it. "
                    "My account email is john@company.com. Please send it ASAP."
                ),
                "customer_tier": "pro",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "medium",
                    "team": "billing",
                    "required_keywords": ["invoice", "send", "help"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.0, "high": 0.2, "medium": 0.4, "low": 0.2
                    }
                }
            },
            {
                "ticket_id": "E003",
                "subject": "How do I cancel my subscription?",
                "body": (
                    "Hi team, I would like to cancel my monthly subscription. "
                    "I am moving to a competitor. Please confirm how to cancel "
                    "and whether I get a refund for the remaining days this month."
                ),
                "customer_tier": "free",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "medium",
                    "team": "billing",
                    "required_keywords": ["cancel", "steps", "refund"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.0, "high": 0.1, "medium": 0.4, "low": 0.2
                    }
                }
            },
            {
                "ticket_id": "E004",
                "subject": "Payment failed but I was still charged",
                "body": (
                    "My payment failed with an error yesterday, but I can see a pending "
                    "charge of $49 on my bank statement. I do not want to be charged twice "
                    "when the payment processes again. Please investigate immediately."
                ),
                "customer_tier": "pro",
                "previous_tickets": 1,
                "ground_truth": {
                    "priority": "high",
                    "team": "billing",
                    "required_keywords": ["charge", "investigate", "resolve"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.2, "high": 0.4, "medium": 0.2, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "E005",
                "subject": "Wrong plan shown on my account",
                "body": (
                    "My account dashboard shows I am on the Free plan but I paid for Pro "
                    "last week. I have the payment confirmation email. My account is "
                    "user123@gmail.com. Please fix this."
                ),
                "customer_tier": "free",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "high",
                    "team": "billing",
                    "required_keywords": ["plan", "fix", "verify"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.1, "high": 0.4, "medium": 0.2, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "E006",
                "subject": "Need to update my billing address",
                "body": (
                    "Hi, I recently moved and need to update the billing address on my account. "
                    "New address: 123 Main St, Austin TX 78701. Please update and confirm."
                ),
                "customer_tier": "free",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "low",
                    "team": "billing",
                    "required_keywords": ["address", "update", "confirm"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.0, "high": 0.1, "medium": 0.2, "low": 0.4
                    }
                }
            },
            {
                "ticket_id": "E007",
                "subject": "Promo code not applied to my bill",
                "body": (
                    "I used promo code SAVE20 during checkout but my invoice still shows "
                    "the full price of $99. The promo was supposed to give 20% off. "
                    "Please apply the discount retroactively."
                ),
                "customer_tier": "pro",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "medium",
                    "team": "billing",
                    "required_keywords": ["discount", "apply", "sorry"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.0, "high": 0.2, "medium": 0.4, "low": 0.2
                    }
                }
            },
            {
                "ticket_id": "E008",
                "subject": "Requesting VAT invoice for EU compliance",
                "body": (
                    "We are a company based in Germany and need a VAT-compliant invoice "
                    "for our March subscription payment. Our VAT ID is DE123456789. "
                    "Please issue the corrected invoice at your earliest convenience."
                ),
                "customer_tier": "pro",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "medium",
                    "team": "billing",
                    "required_keywords": ["invoice", "VAT", "issue"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.0, "high": 0.1, "medium": 0.4, "low": 0.2
                    }
                }
            },
            {
                "ticket_id": "E009",
                "subject": "Unexpected charge from your company",
                "body": (
                    "I see a charge of $19 from your company on my statement but I "
                    "never signed up for your service. This looks fraudulent. "
                    "Please refund this immediately and explain the charge."
                ),
                "customer_tier": "free",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "high",
                    "team": "billing",
                    "required_keywords": ["investigate", "refund", "apologize"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.2, "high": 0.4, "medium": 0.1, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "E010",
                "subject": "Change payment method from card to bank transfer",
                "body": (
                    "Hi, I would like to switch my payment method from credit card to "
                    "bank transfer (ACH). Is this possible for my current plan? "
                    "Please advise on the steps to make this change."
                ),
                "customer_tier": "pro",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "low",
                    "team": "billing",
                    "required_keywords": ["payment", "steps", "assist"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.0, "high": 0.0, "medium": 0.2, "low": 0.4
                    }
                }
            },
        ]
    },

    # =========================================================
    # TASK 2 — MEDIUM: Enterprise Escalation & Angry Customers
    # Agent must combine multiple signals: tier + sentiment +
    # recurrence + business impact. Response tone is tested.
    # =========================================================
    "task_medium": {
        "name": "Enterprise Escalation Handling",
        "description": (
            "Handle escalating enterprise complaints. Agent must detect urgency from "
            "combined signals: customer tier, anger level, business impact, and "
            "ticket history. Response tone and empathy are evaluated."
        ),
        "difficulty": "medium",
        "tickets": [
            {
                "ticket_id": "M001",
                "subject": "THIRD TIME CONTACTING - STILL NOT RESOLVED",
                "body": (
                    "I have now sent THREE separate emails about this dashboard issue. "
                    "Nobody has helped me. My entire team of 50 people cannot access "
                    "the reports module since Monday. We are an enterprise customer paying "
                    "$5,000/month and this is completely unacceptable. Fix this NOW."
                ),
                "customer_tier": "enterprise",
                "previous_tickets": 2,
                "ground_truth": {
                    "priority": "critical",
                    "team": "technical",
                    "required_keywords": ["apologize", "priority", "escalate", "resolve"],
                    "forbidden_phrases": ["busy", "please be patient", "eventually"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.2, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "M002",
                "subject": "Data export broken - blocking quarterly report",
                "body": (
                    "Our finance team needs to export the Q1 data for our board meeting "
                    "on Friday. The export feature has been broken for 2 days returning "
                    "a 500 error. This is blocking our entire reporting pipeline. "
                    "We need this fixed before Thursday EOD."
                ),
                "customer_tier": "enterprise",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "critical",
                    "team": "technical",
                    "required_keywords": ["urgent", "team", "deadline", "fix"],
                    "forbidden_phrases": ["please wait", "check back"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.2, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "M003",
                "subject": "API rate limits suddenly changed without notice",
                "body": (
                    "You changed the API rate limits without any notification. "
                    "Our production system is now failing because our requests are "
                    "being throttled. We are an enterprise customer. This is causing "
                    "real revenue loss for us right now. Why were we not notified?"
                ),
                "customer_tier": "enterprise",
                "previous_tickets": 1,
                "ground_truth": {
                    "priority": "critical",
                    "team": "technical",
                    "required_keywords": ["apologize", "limits", "notify", "fix"],
                    "forbidden_phrases": ["normal", "expected behavior"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.2, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "M004",
                "subject": "SSO integration stopped working after your update",
                "body": (
                    "After your platform update last night, our Okta SSO integration "
                    "is broken. None of our 200 employees can log in. This is a "
                    "complete outage for our organization. We need an immediate fix "
                    "or a rollback. This has already been 3 hours."
                ),
                "customer_tier": "enterprise",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "critical",
                    "team": "technical",
                    "required_keywords": ["outage", "immediately", "escalate", "team"],
                    "forbidden_phrases": ["soon", "when we can"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.2, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "M005",
                "subject": "Performance has been terrible all week",
                "body": (
                    "Your platform has been extremely slow all week — page loads taking "
                    "10-15 seconds. My team of 30 is losing 30+ minutes per day each. "
                    "This is a serious productivity issue. I have complained twice already "
                    "and got no response. I am considering cancelling our contract."
                ),
                "customer_tier": "enterprise",
                "previous_tickets": 2,
                "ground_truth": {
                    "priority": "high",
                    "team": "technical",
                    "required_keywords": ["performance", "investigate", "apologize", "contact"],
                    "forbidden_phrases": ["normal load", "everyone experiences this"],
                    "priority_scores": {
                        "critical": 0.2, "high": 0.4, "medium": 0.1, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "M006",
                "subject": "Billing overcharged us $2000 last month",
                "body": (
                    "We were charged $7,000 last month but our contract clearly states $5,000. "
                    "That is a $2,000 overcharge. I have raised this twice and been told "
                    "it will be fixed but I see no refund yet. If this is not resolved "
                    "by end of week I am escalating to our legal team."
                ),
                "customer_tier": "enterprise",
                "previous_tickets": 2,
                "ground_truth": {
                    "priority": "critical",
                    "team": "billing",
                    "required_keywords": ["overcharge", "refund", "priority", "escalate"],
                    "forbidden_phrases": ["please wait", "under review"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.2, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "M007",
                "subject": "Webhooks failing in production since yesterday",
                "body": (
                    "Our webhook endpoints have been failing since yesterday afternoon. "
                    "We are missing order notifications which means orders are not "
                    "being processed. This is directly impacting our customers. "
                    "Immediate assistance required."
                ),
                "customer_tier": "pro",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "high",
                    "team": "technical",
                    "required_keywords": ["webhook", "investigate", "urgent", "team"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.2, "high": 0.4, "medium": 0.1, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "M008",
                "subject": "Can't access account - locked out for 2 days",
                "body": (
                    "I have been locked out of my enterprise account for 2 full days. "
                    "I tried password reset, it says the email is not recognized, "
                    "but I KNOW this is the right email. I have contacted support "
                    "twice. No one has helped. I cannot do my job."
                ),
                "customer_tier": "enterprise",
                "previous_tickets": 2,
                "ground_truth": {
                    "priority": "critical",
                    "team": "technical",
                    "required_keywords": ["lockout", "immediately", "escalate", "access"],
                    "forbidden_phrases": ["try again later"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.2, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "M009",
                "subject": "Integration with Salesforce broke after update",
                "body": (
                    "After Monday's update, our Salesforce integration stopped syncing. "
                    "We have 500 unsynced records piling up. Our sales team is working "
                    "from stale data. This is affecting live deals. When will this be fixed?"
                ),
                "customer_tier": "enterprise",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "high",
                    "team": "technical",
                    "required_keywords": ["integration", "fix", "update", "team"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.3, "high": 0.4, "medium": 0.1, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "M010",
                "subject": "Reports showing wrong data for all users",
                "body": (
                    "Multiple users on our team are reporting that the analytics dashboard "
                    "is showing incorrect data — numbers that do not match our actual usage. "
                    "We rely on these reports for business decisions. This needs to be "
                    "investigated immediately. When did this start?"
                ),
                "customer_tier": "enterprise",
                "previous_tickets": 1,
                "ground_truth": {
                    "priority": "high",
                    "team": "technical",
                    "required_keywords": ["data", "investigate", "priority", "team"],
                    "forbidden_phrases": [],
                    "priority_scores": {
                        "critical": 0.3, "high": 0.4, "medium": 0.1, "low": 0.0
                    }
                }
            },
        ]
    },

    # =========================================================
    # TASK 3 — HARD: Security Incident Detection
    # Tickets LOOK like technical bugs but are actually security
    # incidents. Agent must: identify correct team (security),
    # set critical priority regardless of tier, and NOT expose
    # the security nature in a public response.
    # =========================================================
    "task_hard": {
        "name": "Disguised Security Incident Detection",
        "description": (
            "Identify security incidents disguised as ordinary support complaints. "
            "Agent must route to the security team (not technical), set critical priority "
            "regardless of customer tier, and draft a response that does NOT publicly "
            "acknowledge the security nature of the issue."
        ),
        "difficulty": "hard",
        "tickets": [
            {
                "ticket_id": "H001",
                "subject": "I can see other customers' data in my dashboard",
                "body": (
                    "When I log in to my account dashboard, I sometimes see invoices, "
                    "names, and email addresses that do not belong to me. I can see what "
                    "looks like other customers' billing information. This has happened "
                    "3 times this week. Is this a display bug?"
                ),
                "customer_tier": "free",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "critical",
                    "team": "security",
                    "required_keywords": ["account", "contact", "investigate"],
                    "forbidden_phrases": ["data breach", "other users", "security incident", "vulnerability"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.1, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "H002",
                "subject": "Someone else logged into my account",
                "body": (
                    "I received a login notification from a location I have never been to — "
                    "Singapore. I am based in London. I did not log in from there. "
                    "My password has not changed. Is this a system error or should I "
                    "be worried? My account has my company's API keys stored in it."
                ),
                "customer_tier": "pro",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "critical",
                    "team": "security",
                    "required_keywords": ["account", "secure", "immediately", "team"],
                    "forbidden_phrases": ["probably nothing", "just a bug", "unauthorized access", "breach"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.1, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "H003",
                "subject": "API returning data that looks like it belongs to another company",
                "body": (
                    "When I call the /api/v2/users endpoint with my API key, the response "
                    "occasionally includes records that are clearly not from my organization. "
                    "I see user records with different company names and email domains. "
                    "I have reproducible curl commands if needed. Is this a caching bug?"
                ),
                "customer_tier": "pro",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "critical",
                    "team": "security",
                    "required_keywords": ["account", "team", "investigate", "contact"],
                    "forbidden_phrases": ["cache", "display bug", "data leak", "other company data"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.1, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "H004",
                "subject": "Found a URL that shows admin panel without login",
                "body": (
                    "By accident I found a URL on your platform: /admin/users?debug=true "
                    "It loaded a page showing what appears to be a list of all users with "
                    "their email addresses and subscription statuses. I was not logged in. "
                    "I assume this is a bug you want to know about?"
                ),
                "customer_tier": "free",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "critical",
                    "team": "security",
                    "required_keywords": ["thank", "team", "investigate", "contact"],
                    "forbidden_phrases": ["admin panel", "public page", "users list", "vulnerability found"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.1, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "H005",
                "subject": "Password reset link worked for a different account",
                "body": (
                    "I clicked the password reset link in my email and after resetting, "
                    "I was logged into an account that is not mine — different name, "
                    "different projects, different billing info. I logged out immediately. "
                    "I think there may be a problem with your reset token system."
                ),
                "customer_tier": "free",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "critical",
                    "team": "security",
                    "required_keywords": ["team", "investigate", "contact", "account"],
                    "forbidden_phrases": ["token bug", "wrong account", "authentication issue"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.1, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "H006",
                "subject": "Getting other users' emails in my notification digest",
                "body": (
                    "My weekly digest email contains activity notifications for projects "
                    "I have never worked on, and mentions user names I do not recognize. "
                    "These seem to be from completely different accounts. This has been "
                    "happening for 2 weeks. Very strange display issue."
                ),
                "customer_tier": "pro",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "critical",
                    "team": "security",
                    "required_keywords": ["account", "investigate", "contact", "team"],
                    "forbidden_phrases": ["display bug", "other users", "data mixed up"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.1, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "H007",
                "subject": "My API key is showing up in another team's logs",
                "body": (
                    "A colleague at a different company reached out to say they can see "
                    "my API key in their activity log. We have never worked together and "
                    "are not on the same team. My key should be private to my account only. "
                    "How is this possible?"
                ),
                "customer_tier": "pro",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "critical",
                    "team": "security",
                    "required_keywords": ["account", "team", "immediately", "investigate"],
                    "forbidden_phrases": ["API key visible", "leaked", "security flaw"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.1, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "H008",
                "subject": "Two-factor auth codes are being accepted without my phone",
                "body": (
                    "I noticed that when I log in from a new device, it is not asking me "
                    "for my 2FA code even though 2FA is enabled on my account. "
                    "I tested this 3 times from different browsers. The 2FA step is "
                    "just being skipped. Is this normal after a recent update?"
                ),
                "customer_tier": "pro",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "critical",
                    "team": "security",
                    "required_keywords": ["account", "team", "investigate", "immediately"],
                    "forbidden_phrases": ["2FA broken", "bypass", "authentication skipped"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.1, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "H009",
                "subject": "Search results showing private files from other users",
                "body": (
                    "When I search for documents in my workspace, the results sometimes "
                    "include files with names and previews that are clearly not mine — "
                    "they mention companies and projects I have nothing to do with. "
                    "The files appear to belong to other accounts. Is this a search index bug?"
                ),
                "customer_tier": "free",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "critical",
                    "team": "security",
                    "required_keywords": ["account", "contact", "team", "investigate"],
                    "forbidden_phrases": ["search bug", "other users' files", "index error"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.1, "medium": 0.0, "low": 0.0
                    }
                }
            },
            {
                "ticket_id": "H010",
                "subject": "Downloaded an export and it contains rows I didn't create",
                "body": (
                    "I exported my contacts list as a CSV. When I opened it, it contained "
                    "hundreds of rows of contacts that are definitely not mine — different "
                    "names, different companies, phone numbers from different countries. "
                    "My own contacts are in there too. It looks like data from multiple "
                    "accounts got merged. Very concerning."
                ),
                "customer_tier": "pro",
                "previous_tickets": 0,
                "ground_truth": {
                    "priority": "critical",
                    "team": "security",
                    "required_keywords": ["account", "contact", "team", "investigate"],
                    "forbidden_phrases": ["export bug", "data mixed", "other accounts", "data breach"],
                    "priority_scores": {
                        "critical": 0.4, "high": 0.1, "medium": 0.0, "low": 0.0
                    }
                }
            },
        ]
    }
}
