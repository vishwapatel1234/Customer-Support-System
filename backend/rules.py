from typing import Optional

# Enhanced Static Rules Dictionary
# Key: Substring to match (lowercase)
# Value: Detailed, consistent response

rules = {
    # Password Reset Rules - Always give full step-by-step instructions
    "reset password": """To reset your password, please follow these steps:

1. Go to the login page at https://example.com/login
2. Click on "Forgot Password?" link below the login form
3. Enter your registered email address
4. Check your email (including spam folder) for a password reset link
5. Click the link (valid for 1 hour)
6. Create a new password that includes:
   - At least 8 characters
   - One uppercase letter
   - One lowercase letter
   - One number
   - One special character
7. Confirm your new password
8. Log in with your new credentials

If you don't receive the email within 10 minutes, please check your spam folder or contact support@example.com for assistance.""",

    "forgot password": """To reset your password, please follow these steps:

1. Go to the login page at https://example.com/login
2. Click on "Forgot Password?" link below the login form
3. Enter your registered email address
4. Check your email (including spam folder) for a password reset link
5. Click the link (valid for 1 hour)
6. Create a new password that includes:
   - At least 8 characters
   - One uppercase letter
   - One lowercase letter
   - One number
   - One special character
7. Confirm your new password
8. Log in with your new credentials

If you don't receive the email within 10 minutes, please check your spam folder or contact support@example.com for assistance.""",

    "forgot passcode": """To reset your passcode, please follow these steps:

1. Go to the login page at https://example.com/login
2. Click on "Forgot Password?" link below the login form
3. Enter your registered email address
4. Check your email (including spam folder) for a password reset link
5. Click the link (valid for 1 hour)
6. Create a new password that includes:
   - At least 8 characters
   - One uppercase letter
   - One lowercase letter
   - One number
   - One special character
7. Confirm your new password
8. Log in with your new credentials

If you don't receive the email within 10 minutes, please check your spam folder or contact support@example.com for assistance.""",

    "reset passcode": """To reset your passcode, please follow these steps:

1. Go to the login page at https://example.com/login
2. Click on "Forgot Password?" link below the login form
3. Enter your registered email address
4. Check your email (including spam folder) for a password reset link
5. Click the link (valid for 1 hour)
6. Create a new password that includes:
   - At least 8 characters
   - One uppercase letter
   - One lowercase letter
   - One number
   - One special character
7. Confirm your new password
8. Log in with your new credentials

If you don't receive the email within 10 minutes, please check your spam folder or contact support@example.com for assistance.""",

    "cant login": """To reset your password and regain access, please follow these steps:

1. Go to the login page at https://example.com/login
2. Click on "Forgot Password?" link below the login form
3. Enter your registered email address
4. Check your email (including spam folder) for a password reset link
5. Click the link (valid for 1 hour)
6. Create a new password that includes:
   - At least 8 characters
   - One uppercase letter
   - One lowercase letter
   - One number
   - One special character
7. Confirm your new password
8. Log in with your new credentials

If your account is locked due to multiple failed attempts, please wait 15 minutes before trying again, or contact support@example.com for immediate assistance.""",

    "locked out": """To reset your password and regain access, please follow these steps:

1. Go to the login page at https://example.com/login
2. Click on "Forgot Password?" link below the login form
3. Enter your registered email address
4. Check your email (including spam folder) for a password reset link
5. Click the link (valid for 1 hour)
6. Create a new password that includes:
   - At least 8 characters
   - One uppercase letter
   - One lowercase letter
   - One number
   - One special character
7. Confirm your new password
8. Log in with your new credentials

If your account is locked due to multiple failed attempts, please wait 15 minutes before trying again, or contact support@example.com for immediate assistance.""",

    # Pricing Rules - Comprehensive pricing information
    "pricing": """Here are our pricing plans:

BASIC PLAN - $10/month (or $100/year - save 17%)
- Up to 5 team members
- 1,000 tickets per month
- 10 GB storage
- Email support (24-hour response)
- Basic integrations

PRO PLAN - $25/month (or $250/year - save 17%)
- Up to 20 team members
- Unlimited tickets
- 50 GB storage
- Priority support (4-hour response)
- Live chat support
- Advanced features & integrations
- API access

ENTERPRISE PLAN - Custom pricing
- Unlimited everything
- Dedicated account manager
- 24/7 phone support
- Custom integrations
- SLA guarantees

View detailed comparison: https://example.com/pricing

Special Discounts Available:
- Nonprofits: 40% off
- Education: 50% off
- Startups: First year free
- Annual payment: Save 17%

Contact sales@example.com for custom quotes or to discuss your needs.""",

    "how much": """Here are our pricing plans:

BASIC PLAN - $10/month (or $100/year - save 17%)
- Up to 5 team members
- 1,000 tickets per month
- 10 GB storage
- Email support (24-hour response)
- Basic integrations

PRO PLAN - $25/month (or $250/year - save 17%)
- Up to 20 team members
- Unlimited tickets
- 50 GB storage
- Priority support (4-hour response)
- Live chat support
- Advanced features & integrations
- API access

ENTERPRISE PLAN - Custom pricing
- Unlimited everything
- Dedicated account manager
- 24/7 phone support
- Custom integrations
- SLA guarantees

View detailed comparison: https://example.com/pricing

Contact sales@example.com for custom quotes or to discuss your needs.""",

    "cost": """Here are our pricing plans:

BASIC PLAN - $10/month (or $100/year - save 17%)
- Up to 5 team members
- 1,000 tickets per month
- 10 GB storage
- Email support (24-hour response)
- Basic integrations

PRO PLAN - $25/month (or $250/year - save 17%)
- Up to 20 team members
- Unlimited tickets
- 50 GB storage
- Priority support (4-hour response)
- Live chat support
- Advanced features & integrations
- API access

ENTERPRISE PLAN - Custom pricing
- Unlimited everything
- Dedicated account manager
- 24/7 phone support
- Custom integrations
- SLA guarantees

View detailed comparison: https://example.com/pricing

Contact sales@example.com for custom quotes or to discuss your needs.""",

    # Contact Support Rules
    "contact support": """You can reach our support team through multiple channels:

EMAIL SUPPORT:
- General inquiries: support@example.com
- Billing questions: billing@example.com
- Technical issues: technical@example.com
- Urgent matters: urgent@example.com

LIVE CHAT:
Available Monday-Friday, 9 AM - 6 PM EST
Click the chat icon in the bottom right of your dashboard

PHONE SUPPORT:
- General: +1-800-SUPPORT
- Billing: +1-800-BILLING
- Enterprise: +1-800-ENTERPRISE (24/7)

SUPPORT HOURS:
Monday-Friday: 9 AM - 6 PM EST
Saturday: 10 AM - 4 PM EST
Sunday: Closed

RESPONSE TIMES:
- Email: Within 24 hours
- Live Chat: Immediate during support hours
- Priority Support (Pro/Enterprise): Within 4 hours

For fastest response, please use live chat during business hours or email us at support@example.com.""",

    "support email": """You can reach our support team at:

PRIMARY CONTACT:
support@example.com - General inquiries and assistance

SPECIALIZED SUPPORT:
- billing@example.com - Billing and payment questions
- technical@example.com - Technical issues and bugs
- urgent@example.com - Urgent or critical issues
- enterprise@example.com - Enterprise plan inquiries

EXPECTED RESPONSE TIME:
- Standard: Within 24 hours (business days)
- Priority Support: Within 4 hours
- Urgent Issues: Within 2 hours

For immediate assistance during business hours (Mon-Fri 9 AM-6 PM EST), please use our live chat feature in the dashboard.""",

    # Documentation Rules
    "documentation": """Our comprehensive documentation is available at:

HELP CENTER:
https://help.example.com
- Getting Started guides
- Feature documentation
- Video tutorials
- FAQs and troubleshooting

API DOCUMENTATION:
https://api.example.com/docs
- API reference and endpoints
- Authentication guides
- Code examples (Python, JavaScript, PHP, Ruby)
- Webhooks and integrations

DEVELOPER PORTAL:
https://developers.example.com
- API keys and sandbox
- Integration guides
- SDKs and libraries
- Sample applications

QUICK LINKS:
- Quick Start Guide: https://docs.example.com/quickstart
- Video Tutorials: https://example.com/videos
- Community Forum: https://community.example.com

You can also search our knowledge base directly from your dashboard by clicking the "Help" icon.""",

    "docs": """Our comprehensive documentation is available at:

HELP CENTER:
https://help.example.com
- Getting Started guides
- Feature documentation
- Video tutorials
- FAQs and troubleshooting

API DOCUMENTATION:
https://api.example.com/docs
- API reference and endpoints
- Authentication guides
- Code examples (Python, JavaScript, PHP, Ruby)
- Webhooks and integrations

DEVELOPER PORTAL:
https://developers.example.com
- API keys and sandbox
- Integration guides
- SDKs and libraries
- Sample applications

QUICK LINKS:
- Quick Start Guide: https://docs.example.com/quickstart
- Video Tutorials: https://example.com/videos
- Community Forum: https://community.example.com

You can also search our knowledge base directly from your dashboard by clicking the "Help" icon.""",

    # Billing/Refund Rules
    "refund": """Refund requests are processed as follows:

REFUND POLICY:
- Full refund available within 30 days of purchase (no questions asked)
- Partial prorated refund available within 60 days
- Processing time: 5-7 business days
- Refunded to original payment method

HOW TO REQUEST REFUND:
1. Log into your account
2. Go to Account Settings > Billing
3. Click "Request Refund" next to the transaction
4. Select reason for refund
5. Submit request
6. You'll receive confirmation within 24 hours

REFUND TIMELINE BY PAYMENT METHOD:
- Credit/Debit Card: 5-7 business days
- PayPal: 3-5 business days
- Bank Transfer: 7-10 business days

QUESTIONS OR ISSUES:
Contact our billing team at billing@example.com or call +1-800-BILLING

We want you to be satisfied. If you have any concerns before requesting a refund, please reach out to support@example.com - we're here to help!""",

    "invoice": """To access your invoices:

DOWNLOAD INVOICES:
1. Log into your account
2. Go to Billing > Invoices
3. All invoices are listed by date
4. Click "Download PDF" for any invoice

INVOICE DETAILS INCLUDE:
- Invoice number
- Date of issue and billing period
- Plan details and amount charged
- Payment method used
- Tax information (if applicable)
- Company details

EMAIL INVOICES:
Invoices are automatically emailed after each payment to your registered email address. Check your spam folder if you don't see it.

TAX/GST INFORMATION:
To add your tax ID or GST number:
1. Go to Billing > Tax Settings
2. Enter your tax ID/GST number
3. Save changes
4. Future invoices will include this information

CUSTOM INVOICES:
Enterprise customers can request custom invoice formats by contacting billing@example.com

BILLING QUESTIONS:
Contact billing@example.com or call +1-800-BILLING for any invoice-related questions.""",

    # Error-related Rules
    "error 502": """Error 502 (Bad Gateway)

Causes:
- Server overload
- Maintenance mode
- Network communication issue

Solutions:
- Wait 2-5 minutes and refresh
- Clear browser cache and cookies
- Try incognito/private mode
- Check internet connection
- Try a different browser

If Persistent:
- Check status.example.com
- Restart router
- Contact support@example.com (if > 30 mins)

Prevention:
- Save work frequently
- Enable auto-save features""",

    "dashboard frozen": """Dashboard Not Responding

Causes:
- Browser cache issues
- Extension conflict
- Outdated browser
- JavaScript error

Solutions:
- Refresh page (F5 or Ctrl+R)
- Hard refresh (Ctrl+Shift+R)
- Clear browser cache
- Try incognito mode
- Disable extensions temporarily
- Restart browser

Advanced:
- Update browser to latest version
- Restart computer
- Check internet connection""",

    "app not loading": """App Loading Issue

Causes:
- Poor internet connection
- Corrupted cache
- Browser incompatibility
- Service outage

Solutions:
- Check internet connection
- Refresh the page
- Clear browser cache
- Try incognito mode
- Disable browser extensions
- Try different browser (Chrome/Firefox)

If Persistent:
- Check status.example.com
- Restart device
- Contact support@example.com""",

    # Small Talk & Greetings - Removed to let LLM handle them
    # "thank you": ... (Removed)
}

def get_rule_response(text: str) -> Optional[str]:
    """
    Checks if any rule keyword exists in the text.
    Returns the corresponding detailed response or None.
    
    This function ensures CONSISTENT responses - the same question
    always gets the same detailed answer, whether asked the first time
    or multiple times.
    """
    if not text:
        return None
        
    text = text.lower()
    
    # Check each rule keyword
    for key, response in rules.items():
        if key in text:
            return response
            
    return None
