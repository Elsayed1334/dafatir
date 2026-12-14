# -*- coding: utf-8 -*-
"""English content for the دفاتر program guides, keyed by slug.

The Arabic source lives in data_eg.py / data_sa.py / data_shared.py; this file
carries the English wording so the site can be published in both languages.
Prices and links stay as reviewed on 14 December 2026.
"""

EN = {}

EN["daftra"] = {
 "tagline": "An Arabic cloud accounting and invoicing system for shops and small-to-medium companies in Egypt and Saudi Arabia.",
 "overview": "Daftra runs in the browser or on your phone and covers invoices, sales, purchases, inventory, accounts and reports, with point of sale and e-invoicing support. The company offers a 14-day free trial with no card, then monthly or annual plans priced in US dollars.",
 "best_for": "A shop or a small company that wants a working system within two days, with a team that does not need long training.",
 "strengths": [
  "Simple Arabic interface and reports that are ready from day one",
  "Point of sale, inventory and accounts in one system",
  "E-invoicing support that fits both the Egyptian and Saudi markets",
  "Plans from $20 a month if you pay yearly",
 ],
 "watchouts": [
  "Prices are in US dollars, so the real cost moves with the exchange rate",
  "Advanced settings (cost centres, fixed assets) take time and practice",
  "The annual plan is much cheaper than monthly, so work out the full year",
 ],
 "pricing": {
  "text": "Basic $30 a month, or $20 a month billed yearly ($240 a year). Advanced $55 or $41.25. Complete $70 or $50.",
  "note": "Prices taken from the official pricing page on 14 December 2026, before taxes or add-ons. Check the page before subscribing.",
 },
 "facts": [["Market", "Egypt and Saudi Arabia"], ["Type", "Cloud (browser and mobile)"], ["Free trial", "14 days, no card"], ["Language", "Arabic and English"]],
 "steps": [
  ["Create an account and use the 14-day trial", "Sign up from the site with your email, no card needed. Practise on a dummy company before you enter real data."],
  ["Enter the company details", "Company name, activity, address, currency (EGP or SAR) and financial year. If you are registered for VAT, add the tax number so it appears on invoices."],
  ["Review the chart of accounts", "Daftra comes with a ready chart. Remove what you do not need and add sub-accounts for your activity, such as other income or rent expense."],
  ["Enter opening balances", "If you are moving from an old system, enter customer, supplier, cash, bank and inventory balances at the start of the year. Make sure the trial balance balances before you continue."],
  ["Add customers, suppliers and items", "Record customers and suppliers, and add items with selling and buying prices and reorder levels. You can import them from an Excel file instead of typing."],
  ["Work the sales and purchase cycle", "Create a quotation, turn it into an invoice, then record the collection. On purchases: purchase order, supplier bill, then payment. Each step posts to the accounts automatically."],
  ["Record payments and reconcile the bank", "Record customer collections and supplier payments, then match transactions to the bank so you can reconcile the statement and see the difference."],
  ["Run the reports and close the month", "Trial balance, income statement, balance sheet, VAT report and ageing. Review the entries before you close the period."],
 ],
 "reports": ["Trial balance", "Income statement", "Balance sheet", "VAT report", "Customer and supplier ageing", "Inventory report", "Point of sale report"],
 "tips": [
  "Start from a clean chart of accounts; any duplicated account shows up in every report afterwards",
  "Import items and customers from Excel instead of typing them",
  "Open a trial account and let the accountant who will use it try it first",
 ],
 "videos": [
  ["أفضل برنامج محاسبة عربي — شرح عام لبدء استخدام دفترة", "Daftra - دفترة (official channel)", "A good starting point: the main screens and how to begin. Arabic."],
  ["ما هو برنامج دفترة؟", "Daftra - دفترة (official channel)", "A quick look at the program before you start. Arabic."],
  ["شجرة الحسابات (دليل الحسابات) في دفترة", "Daftra - دفترة (official channel)", "The most important step before any posting: building the chart of accounts. Arabic."],
  ["التدريب العملي على برنامج دفترة المحاسبي — المحاضرة الثانية", "Daftra - دفترة (official channel)", "A longer hands-on session if you want to go deeper. Arabic."],
 ],
}

EN["aseel"] = {
 "tagline": "A complete Arabic Windows accounting program that runs on your own machine or company server, with no internet needed.",
 "overview": "Al Aseel Al Dhahabi is an accounting and management program for Windows with an Arabic/English interface. It covers sales, purchases, inventory, fixed assets, cost centres, ready reports and per-user permissions. It suits companies that want their data on their own server, and contracting accounting is one of its strengths.",
 "best_for": "A medium-sized company or an accounting office that wants the program installed on a server, plenty of ready reports, and work without internet.",
 "strengths": [
  "Works without internet, with the data on the company server",
  "Many ready reports and multi-level user permissions",
  "Full keyboard support for fast entry of journal entries",
  "Arabic training material on YouTube from the company itself",
 ],
 "watchouts": [
  "Needs a Windows machine or server and regular backups",
  "Licensing and price are set by a quotation from the company, not published on the site",
  "Access from outside the office needs a network or VPN arrangement with the vendor",
 ],
 "pricing": {
  "text": "Priced by a quotation from the company, depending on the number of users and add-ons.",
  "note": "No price is published on the official site as of 14 December 2026. Ask for a written quotation stating the number of users and the years of support.",
 },
 "facts": [["Market", "Egypt and the Gulf"], ["Type", "Desktop (Windows)"], ["Installation", "Your machine or company server"], ["Language", "Arabic and English"]],
 "steps": [
  ["Ask for a quotation and a trial copy", "Agree the number of users, whether it is a server or single-machine licence, and the years of support and upgrades. Ask for a trial on a dummy company first."],
  ["Install the program and set up the database", "Install on the server or the main machine, choose where the database lives, and set a daily backup to an external drive."],
  ["Create the company file", "Company name, currency, financial year and branches. If you have several branches, define each branch and its store."],
  ["Set up permissions", "Create a user for each accountant and set what they can do (entry only, review, reports). This protects the books and prevents edits after review."],
  ["Chart of accounts and opening balances", "Review the ready chart, add your sub-accounts, and enter opening balances for customers, suppliers, cash, banks and inventory."],
  ["Inventory and items", "Add items, units, prices and reorder levels, and choose the valuation method that fits your activity, such as weighted average cost."],
  ["The daily cycle", "Sales and purchase invoices, receipts and payments, journal entries and returns. Each document posts to the accounts according to the posting settings."],
  ["Reports and closing", "Trial balance, income statement, balance sheet, general ledger, VAT reports, and contracting reports if you are a contractor. Close the period after review."],
 ],
 "reports": ["Trial balance", "Income statement", "Balance sheet", "General ledger and journal", "Inventory and cost reports", "VAT reports", "Contracting and cost-centre reports"],
 "tips": [
  "Backups matter more than any other feature in desktop software, so set them up on day one",
  "Give each accountant their own user and never work on the manager account",
  "Ask the vendor for two hours of training instead of learning by mistakes",
 ],
 "videos": [
  ["الدرس الأول — كيف تصبح محاسب مالي محترف على برنامج الأصيل الذهبي", "برنامج الأصيل الذهبي للمحاسبة والإدارة (official channel)", "A start straight from the company. Arabic."],
  ["الدرس الأول — مبادي ومفاهيم محاسبة المقاولات على الأصيل الذهبي", "برنامج الأصيل الذهبي للمحاسبة والإدارة (official channel)", "If you work in contracting, start here. Arabic."],
  ["تنزيل وتثبيت برنامج الأصيل الذهبي", "IBRAHIM ABU MOSABBEH", "Step-by-step installation. Arabic."],
  ["شرح إضافة فاتورة مبيعات في الأصيل الذهبي", "Princess Fawzya", "A quick hands-on run through the sales cycle. Arabic."],
 ],
}

EN["namra"] = {
 "tagline": "An Egyptian cloud ERP and POS system that brings sales, inventory, invoicing and customers into one dashboard.",
 "overview": "Namra is a cloud system built by Namra Tech in Egypt and works as an ERP and POS: sales, inventory, invoicing, customer management, analytics and Arabic support. Its prices are published in Egyptian pounds, which makes it a clear option for small companies that want to pay locally without currency complications.",
 "best_for": "A small or medium company in Egypt that wants a cloud system priced in pounds, with a small team that needs a simple interface.",
 "strengths": [
  "Prices published in Egyptian pounds, starting from EGP 499 a month",
  "Sales, inventory, invoicing and CRM in one system",
  "A ready dashboard with built-in indicators",
  "An enterprise plan with an on-premise option",
 ],
 "watchouts": [
  "A relatively new product, so there is no published YouTube walkthrough yet",
  "Ask in detail how it connects to the Egyptian e-invoicing system before you rely on it",
  "Ask for a trial and confirm the reports your activity actually needs",
 ],
 "pricing": {
  "text": "Starter EGP 499 a month (up to 3 users). Business EGP 1,499 a month (up to 15 users). Enterprise priced on request.",
  "note": "Prices taken from the official pricing page on 14 December 2026, before taxes.",
 },
 "facts": [["Market", "Egypt (also serves the Gulf)"], ["Type", "Cloud"], ["Currency", "Egyptian pound"], ["Video walkthrough", "Not available yet"]],
 "steps": [
  ["Ask for a quote and a trial", "Contact them through the site, ask for a trial on a dummy company, and ask about the trial length and user limits."],
  ["Set up the company details", "Company name, activity, currency, taxes, and branches or warehouses."],
  ["Chart of accounts and opening balances", "Review the default chart, add your accounts, and enter opening balances for customers, suppliers and inventory."],
  ["Customers, suppliers and items", "Record customers and suppliers, add items with prices and units, and import from Excel if there is a lot of data."],
  ["The sales cycle", "Quotation, invoice, collection, from the cashier or the sales dashboard."],
  ["Purchases and inventory", "Purchase order, supplier bill, stock receipt, then review the physical count the first time."],
  ["Reports", "Sales, inventory, trial balance, income statement, and the tax report according to your settings."],
 ],
 "reports": ["Sales reports", "Inventory reports", "Trial balance", "Income statement", "Customer reports (CRM)", "Dashboard indicators"],
 "tips": [
  "Ask directly about e-invoicing integration and ask to see it working in the trial",
  "If your team is small, start on the Starter plan and run it for two months before upgrading",
  "Ask about exporting your data if you ever leave the service, and know the answer before you subscribe",
 ],
 "videos": [],
 "videos_note": "No walkthrough videos for the program were published on YouTube as of 14 December 2026 (we looked for an official channel or a reliable Arabic explanation and found none). So there are no links here rather than invented ones. The PDF has the full walkthrough, and you can ask for a demo from the official site.",
}

EN["qoyod"] = {
 "tagline": "The best-known cloud accounting program in Saudi Arabia, approved by ZATCA, with a direct link to the Fatoora platform.",
 "overview": "Qoyod is a Saudi cloud program covering e-invoicing, accounting, inventory, purchasing and reports, and it is approved by the Zakat, Tax and Customs Authority. Direct integration with Fatoora phase two starts from the Professional plan and up, while the Basic plan issues invoices that comply with phase one.",
 "best_for": "A Saudi business registered for VAT that needs compliant e-invoices and tax reports without complications.",
 "strengths": [
  "Approved by ZATCA, with direct Fatoora integration from the Professional plan",
  "An easy Arabic interface and plenty of official video walkthroughs on YouTube",
  "Published annual plans in riyals, starting from SAR 1,200",
  "24/7 technical support according to the site",
 ],
 "watchouts": [
  "Inventory, purchasing and quotations start on the Professional plan, not the Basic one",
  "Manufacturing, fixed assets and cost centres start on the Advanced plan",
  "Prices are before tax, and add-ons (users, branches, point of sale) are priced separately",
 ],
 "pricing": {
  "text": "Basic SAR 1,200 a year. Professional SAR 1,800 a year. Advanced SAR 2,211 a year instead of SAR 3,300 on the three-year offer. Enterprise priced on request.",
  "note": "Prices taken from the official pricing page on 14 December 2026, before tax, and depend on the users and branches included in each plan.",
 },
 "facts": [["Market", "Saudi Arabia"], ["Type", "Cloud"], ["Compliance", "Approved by ZATCA"], ["Billing", "Annual or monthly plans"]],
 "steps": [
  ["Pick the right plan", "If you only need phase-one compliant invoices, Basic is enough. If you must link directly to Fatoora phase two, you need Professional or above. Use the plan calculator on the site."],
  ["Create the account and register the business", "Company details, tax number, commercial registration and national address all appear on the e-invoice, so any mistake there shows on every invoice."],
  ["Set up e-invoicing", "Choose the invoice type (standard or simplified), set the numbering, the invoice layout and the logo. Issue a test invoice and check that the QR code and tax number appear correctly."],
  ["Chart of accounts and opening balances", "Review the chart, add your sub-accounts and enter opening balances. Check the trial balance before posting new transactions."],
  ["Customers, suppliers and items", "Add customers with their tax numbers, suppliers, and items with prices. Qoyod supports importing from Excel or a data-migration service."],
  ["The sales and purchase cycle", "Quotation, tax invoice, payment. On purchases: purchase order, supplier bill, payment. Every document posts to the accounts automatically."],
  ["Payments and banking", "Record customer collections and supplier payments, then connect the bank account so you can reconcile the statement and see the difference."],
  ["Reports and the tax return", "Trial balance, income statement, balance sheet, VAT report and return report. Export the return before the deadline."],
 ],
 "reports": ["Trial balance", "Income statement", "Balance sheet", "VAT report", "Inventory report", "Debtor ageing", "E-invoice report"],
 "tips": [
  "Start on Professional if you need inventory and purchasing; upgrading later costs more time",
  "Check the tax number and national address before the first real invoice",
  "Keep every user on their own account, since an e-invoice is recorded under its issuer",
 ],
 "videos": [
  ["كيف تبدأ مع برنامج قيود المحاسبي", "Qoyod - قيود (official channel)", "The best starting video: from creating the account to the first invoice. Arabic."],
  ["تعرف على برنامج قيود المحاسبي السحابي", "Qoyod - قيود (official channel)", "A quick overview of the system. Arabic."],
  ["إضافة فاتورة مبيعات في برنامج قيود", "Qoyod - قيود (official channel)", "A hands-on run through the sales cycle. Arabic."],
  ["كيف تحترف برنامج قيود في ٥ ساعات — الكورس كامل", "The Accounting Planet", "A long Arabic course if you want to cover the whole program."],
 ],
}

EN["wafeq"] = {
 "tagline": "A simple cloud accounting program with clear Arabic guidance from the company itself, and plans published in dollars.",
 "overview": "Wafeq is a cloud accounting program covering invoices, purchases, inventory and reports. Its training material on YouTube comes from the company itself and walks through setup, opening balances and importing inventory step by step, which makes it easy for an accountant starting out on their own.",
 "best_for": "A small company or accounting office that wants to start quickly and likes learning from the vendor's own videos.",
 "strengths": [
  "Organised official walkthroughs: setup, opening balances, importing inventory",
  "Clear plans across four tiers, from the cheapest upwards",
  "The annual subscription saves around 20%",
  "Works for companies in Saudi Arabia and the UAE",
 ],
 "watchouts": [
  "Prices are in US dollars, not riyals",
  "The Starter plan is for businesses not registered for VAT and covers invoicing only",
  "Check the Fatoora requirements for the plan you choose",
 ],
 "pricing": {
  "text": "Starter $32 a month ($26 yearly). Plus $39 ($32). Premium $67 ($55). Enterprise priced on request.",
  "note": "Prices taken from the official pricing page on 14 December 2026. The annual plan is 12 months for the price of 10.",
 },
 "facts": [["Market", "Saudi Arabia and the UAE"], ["Type", "Cloud"], ["Currency", "US dollar"], ["Guidance", "Official Arabic videos"]],
 "steps": [
  ["Open an account and pick a plan", "If you are not registered for VAT and only need invoices, Starter is enough. If you need purchases and inventory, start from Plus."],
  ["Follow the Start Here page", "Wafeq has an ordered setup page that the company explains in an official video. Follow it in order without skipping steps."],
  ["Company and tax details", "Name, tax number, currency, financial year and invoice details. Issue a test invoice and look at the final layout."],
  ["Chart of accounts and opening balances", "Review the chart and enter the main balances (cash, bank, customers, suppliers). There is a dedicated official video for this step."],
  ["Import inventory", "Use an Excel file to import items and quantities; the company made a video for the method. Check the quantities after importing."],
  ["The sales and purchase cycle", "Sales invoice then collection, supplier bill then payment. Link each invoice to the right customer or supplier from the start."],
  ["Reports", "Trial balance, income statement, balance sheet and tax reports. Export the monthly report as a file for the finance manager."],
 ],
 "reports": ["Trial balance", "Income statement", "Balance sheet", "VAT reports", "Inventory report", "Debt ageing"],
 "tips": [
  "Watch the Start Here video before touching any setting; it saves hours",
  "Prices are in dollars, so work out the yearly cost in riyals before deciding",
  "Import inventory from Excel; typing it by hand takes time and invites mistakes",
 ],
 "videos": [
  ["النظام المحاسبي الأكثر تطوراً — وافِق", "Wafeq وافِق (official channel)", "An overview from the company. Arabic."],
  ["كيف تفهم صفحة «ابدأ هنا» عند تهيئة حساب جديد في وافق", "Wafeq وافِق (official channel)", "The first video to watch before any setup. Arabic."],
  ["كيفية إعداد الأرصدة الافتتاحية للحسابات الأساسية في وافق", "Wafeq وافِق (official channel)", "The step that decides every report afterwards. Arabic."],
  ["كيفية استيراد المخزون إلى وافق", "Wafeq وافِق (official channel)", "A big time saver if you have many items. Arabic."],
 ],
}

EN["ameen"] = {
 "tagline": "A large Arabic ERP with a tenth release, described by the company as compliant with both phases of Fatoora, and plenty of Arabic walkthroughs on YouTube.",
 "overview": "Al Ameen is a large Arabic accounting and management system covering accounts, inventory, sales, purchases, manufacturing and payroll, and it connects to online stores (Shopify, Salla, WooCommerce, Magento). The company states that it meets ZATCA requirements and supports both phases of Fatoora.",
 "best_for": "A medium or large company that wants a full ERP in Arabic, with an accounting team that needs advanced tools and many reports.",
 "strengths": [
  "Broad ERP coverage: accounts, inventory, sales, purchases, manufacturing, payroll",
  "Saudi e-invoicing support for both phases, according to the company",
  "Connects to online stores (Shopify, Salla, WooCommerce, Magento)",
  "Rich Arabic training material on YouTube",
 ],
 "watchouts": [
  "No published price; pricing comes as a quotation from the company",
  "A large system, so it needs planning, setup and training time for the team",
  "Confirm the installation model (on-premise or cloud) and the yearly support cost",
 ],
 "pricing": {
  "text": "Priced by a quotation from the company according to the number of users and modules.",
  "note": "No prices are published on the site as of 14 December 2026. Ask for a written quotation showing the modules, number of users and the annual support price.",
 },
 "facts": [["Market", "Saudi Arabia, the Gulf and Egypt"], ["Type", "ERP (installation by agreement)"], ["Release", "Al Ameen ERP 10"], ["E-invoicing", "Fatoora-compatible according to the company"]],
 "steps": [
  ["Decide what you actually need", "Accounts, inventory, sales and purchases are essential. Add manufacturing, payroll and store integration only if the activity truly needs them."],
  ["Ask for a quotation and a demo", "Make the quotation show the modules, number of users, installation model, and the yearly support and upgrade price."],
  ["Prepare the infrastructure", "A server, a database and scheduled backups, plus secure remote access if you need it."],
  ["Core settings", "Company details, branches and stores, currencies, financial year, and the tax number for e-invoicing."],
  ["Chart of accounts and opening balances", "Review the account tree, add sub-accounts, enter opening balances and balance the trial balance."],
  ["Items and inventory", "Item codes, units, prices and valuation methods. Check the physical count against the book balance the first time."],
  ["Run the cycles", "Sales, purchases, stores, cash and banks, with per-user permissions and a review before final posting."],
  ["Reports and e-invoicing", "Financial and management reports, tax reports, and issuing e-invoices through Fatoora according to the plan."],
 ],
 "reports": ["Trial balance", "Income statement", "Balance sheet", "Inventory and cost reports", "VAT reports", "Sales and purchase reports", "Payroll reports"],
 "tips": [
  "Start with the core modules and add the rest once the team knows the system",
  "Agree written training as part of the contract",
  "Test issuing a dummy e-invoice before the first real one",
 ],
 "videos": [
  ["شرح برنامج الأمين المحاسبي — الحلقة الأولى: التعرف على البرنامج وإنشاء ملف الشركة", "E-Accounting & ERP", "An ordered start: creating the company file. Arabic."],
  ["شرح برنامج الأمين المحاسبي — الحلقة الثالثة: إدخال القيود اليومية والقيد الافتتاحي", "E-Accounting & ERP", "The daily work: journal entries and the opening entry. Arabic."],
  ["تعلم برنامج الأمين من الصفر وحتى إعداد الميزانية", "Sami Hirh", "A fast path from the beginning to the balance sheet. Arabic."],
  ["برنامج الأمين للمحاسبة بساعة واحدة", "hetlar", "A quick review if you already know accounting software. Arabic."],
 ],
}

EN["zoho-books"] = {
 "tagline": "Cloud accounting with a free plan to start on, and plans that are cheap next to the competition.",
 "overview": "Zoho Books is a cloud accounting system from Zoho with invoices, expenses, banking and more than 50 reports. It starts with a free plan for small businesses (annual revenue up to $50,000). It is one of the best systems for an accountant who wants to learn a global product at a low cost.",
 "best_for": "A freelancer or small company, or an accountant who wants to learn a global system cheaply.",
 "strengths": [
  "A genuine free plan for small businesses",
  "The cheapest paid plan compared with the competition",
  "More than 50 ready reports and bank connections",
  "A large learning ecosystem, with Arabic explanations available",
 ],
 "watchouts": [
  "Prices are in dollars, and the local edition (Egypt or Saudi Arabia) needs checking before subscribing, because taxes and invoicing differ",
  "The free plan is limited in users and revenue",
  "Advanced settings (multi-warehouse inventory, projects) appear on the higher plans",
 ],
 "pricing": {
  "text": "Free. Standard $20 a month ($15 yearly). Professional $50 ($40). Premium $70 ($60). Elite $150 ($120).",
  "note": "Prices taken from the official pricing page on 14 December 2026, per organisation per month. The free plan applies while annual revenue stays under $50,000.",
 },
 "facts": [["Market", "Egypt, Saudi Arabia and worldwide"], ["Type", "Cloud"], ["Free plan", "Yes, with a revenue cap"], ["Reports", "More than 50"]],
 "steps": [
  ["Choose the right country edition", "Zoho offers local editions with different taxes. Pick Egypt or Saudi Arabia according to where the business is registered, and confirm e-invoicing before paying."],
  ["Create the organisation", "Business name, currency, financial year and tax details. Upload the logo, because invoices will carry it."],
  ["Chart of accounts", "Zoho prepares a default chart. Adjust it to your activity and delete the accounts you will not use."],
  ["Opening balances", "Record customer, supplier, cash and bank balances. Use opening journal entries if you need to."],
  ["Customers, suppliers and items", "Add them by hand or import from CSV. Add items with prices and their income and inventory accounts."],
  ["Connect the bank", "Connect the bank account and reconcile monthly. This is the most important habit in the system."],
  ["Invoices and expenses", "Sales invoice then collection, expense then payment. Link every expense to the right account from the start."],
  ["Reports", "Income statement, balance sheet, cash flow, VAT report and ageing."],
 ],
 "reports": ["Income statement", "Balance sheet", "Cash flow", "VAT report", "Customer and supplier ageing", "Inventory reports", "Project report"],
 "tips": [
  "Start on the free plan with a dummy company and decide afterwards",
  "Monthly bank reconciliation saves you days at year end",
  "Confirm the country edition before paying; it is the most important subscription decision",
 ],
 "videos": [
  ["Getting started with Zoho Books — walkthrough", "Zoho Books (official channel)", "A full official walkthrough from the company, in English."],
  ["شرح زوهو بوكس في ٦٠ دقيقة — السعودية", "مدرار المتكاملة", "An Arabic explanation focused on the Saudi market."],
  ["Zoho Books — إمكانياته وإزاي يغيّر شغلك", "Mohamed Al Assaal — اتعلم مع العسال", "An Arabic introduction for accountants."],
  ["شرح Zoho Books — الدرس ١: مقدمة وإدارة المخزون", "عبودي افندي", "The first lesson in an Arabic series."],
 ],
}

EN["odoo"] = {
 "tagline": "One ERP with every app inside, and you can start with a single free app.",
 "overview": "Odoo is an open-source ERP with dozens of apps (accounting, sales, purchasing, inventory, manufacturing, HR, website). You can start with one app for free, pay per user per month, or install it on your own server on the Custom plan. Its strength is that every department works on the same database.",
 "best_for": "A growing company that needs accounting tied to inventory, sales and manufacturing in one system, or a company with a technical team.",
 "strengths": [
  "One app free forever (Odoo Online)",
  "Every department on the same database",
  "Open source and installable on your own server",
  "A large community and many partners in Egypt and Saudi Arabia",
 ],
 "watchouts": [
  "Prices on the site are in Canadian dollars and vary by country, so check the pricing page for your country",
  "Initial setup needs an implementation partner, not an accountant alone",
  "Custom development costs time and money",
 ],
 "pricing": {
  "text": "One app free. Standard from CAD 35 per user per month (yearly). Custom from CAD 57 per user per month.",
  "note": "Prices taken from the official pricing page on 14 December 2026 in Canadian dollars, and may differ by company country and payment method.",
 },
 "facts": [["Market", "Egypt, Saudi Arabia and worldwide"], ["Type", "Cloud or on-premise"], ["Licence", "Open source (LGPL)"], ["Starting point", "One app free"]],
 "steps": [
  ["Choose how to run it", "Odoo Online (managed cloud) is the easiest start. Odoo.sh or a local install if you have a technical team and need full control."],
  ["Start with the accounting app", "Create the database, enable accounting, and set the company, currency and financial year."],
  ["Chart of accounts and templates", "Odoo prepares a chart for your country. Review it, and set the tax templates and VAT."],
  ["Partners (customers and suppliers) and items", "Every customer and supplier is a partner. Add items with prices and accounting categories."],
  ["Opening balances", "Use one balanced opening entry and make sure the trial balance balances before any new transaction."],
  ["Connect the sales and purchase cycles", "Quotations, sales orders, invoices, collections, and the same order on purchasing. Inventory links automatically when the app is enabled."],
  ["Reports", "Income statement, balance sheet, profitability analysis, tax report and inventory reports."],
 ],
 "reports": ["Income statement", "Balance sheet", "Profitability analysis", "VAT report", "Inventory reports", "Ageing report", "Cash flow"],
 "tips": [
  "Start with two apps only (accounting and sales) and grow once the team learns",
  "If you need manufacturing, bring in an implementation partner from the start",
  "Test a full cycle on dummy data before the real migration",
 ],
 "videos": [
  ["شرح موديول المحاسبة في أودو من الصفر", "Ahmed Amin", "The best Arabic start for accounting in Odoo."],
  ["دورة أودو — تهيئة وربط الحسابات والمخازن والمبيعات والمشتريات", "اتعلم صح — Ahmed Fahmy", "A complete path from setup to linking."],
  ["برنامج Odoo المحاسبي من البداية للنهاية في ٨ دقايق", "جوا السوق", "A quick summary if you are in a hurry."],
 ],
}

EN["quickbooks"] = {
 "tagline": "The best-known accounting program in the world, and a standard requirement in many Gulf accounting job adverts.",
 "overview": "QuickBooks Online is a cloud accounting system from Intuit, simple to use and strong on reports, with plans from Simple Start to Plus. It is officially available in Saudi Arabia and the UAE, but Intuit does not offer an Egyptian edition on its site, which matters if you work in Egypt.",
 "best_for": "An accountant looking for a Gulf job, or a small company that needs a well-known global system.",
 "strengths": [
  "The best known worldwide, so knowing it is asked for in job adverts",
  "A simple interface that is quick to learn",
  "Strong reports and bank connections",
  "Plenty of Arabic walkthroughs on YouTube",
 ],
 "watchouts": [
  "No official Egyptian edition on Intuit's site (the Egypt page does not exist), so if you work in Egypt look at local alternatives",
  "Prices appear on the pricing page by country and plan, not as fixed published text",
  "Billing is in the currency of the subscribing country",
 ],
 "pricing": {
  "text": "Simple Start, Essentials and Plus plans. The price appears on the pricing page for your country.",
  "note": "Prices load according to the country and plan chosen, so they could not be fixed as text. Check the pricing page for your country before subscribing (reviewed 14 December 2026).",
 },
 "facts": [["Market", "Saudi Arabia and the UAE (not officially Egypt)"], ["Type", "Cloud"], ["Plans", "Simple Start, Essentials, Plus"], ["Trial", "30 days free"]],
 "steps": [
  ["Confirm your country is supported", "Open the Intuit site and choose your country. If your country page does not exist (Egypt, for example), the program is not officially available there."],
  ["Create the account and company details", "Business name, activity, currency, financial year, and the tax number if registered."],
  ["Chart of accounts", "QuickBooks prepares a ready chart. Adjust it to your activity and delete what you do not need."],
  ["Opening balances", "Use an opening journal entry or an Excel import, and make sure the trial balance balances."],
  ["Customers, suppliers and items", "Add them or import from Excel, and set the taxes on the items."],
  ["Connect and reconcile the bank", "Connect the bank, categorise transactions and reconcile monthly. This is the most important habit in QuickBooks."],
  ["Invoices and expenses", "Invoice then collection, expense then payment, linking every transaction to the right account."],
  ["Reports", "Income statement, balance sheet, cash flow, tax report and ageing."],
 ],
 "reports": ["Income statement", "Balance sheet", "Cash flow", "VAT report", "Customer and supplier ageing", "Profit by customer or project"],
 "tips": [
  "Learn it with a Gulf job in mind; it is asked for in many adverts",
  "If you work in Egypt, learn it for the knowledge and work on a program that is officially available there",
  "Bank reconciliation is the most practical skill in it, so focus on that",
 ],
 "videos": [
  ["كورس QuickBooks بالعربي — حلقة ١: التهيئة وإنشاء شركة ودليل الحسابات", "محاسب ديجيتال", "The best organised Arabic start."],
  ["شرح QuickBooks كامل بمثال شامل في ٤٥ دقيقة", "طارق النجار", "A practical example from start to finish."],
  ["QuickBooks بالعربي — دورة المبيعات كاملة", "محاسب ديجيتال", "Hands-on work on customers and sales."],
  ["شرح برنامج كويك بوكس — نظرة عامة", "SoftWare House — QuickBooks", "A quick look at the interface."],
 ],
}

EN["sap-b1"] = {
 "tagline": "An SAP ERP built for small and medium companies, and asked for in accounting jobs at larger firms.",
 "overview": "SAP Business One manages accounts, purchasing, inventory, sales, customer relationships and reports in one system, and SAP says more than 85,000 customers worldwide use it. It is implemented through a certified partner, and pricing is agreed with that partner.",
 "best_for": "A medium company with inventory and either manufacturing or distribution, or an accountant targeting jobs at large Gulf companies.",
 "strengths": [
  "A big, recognised name in the job market",
  "Full coverage of the finance cycle, inventory and purchasing",
  "Strong reports and analytics",
  "A partner network for implementation in Egypt and Saudi Arabia",
 ],
 "watchouts": [
  "The cost is not published and needs a quotation from a certified partner",
  "Implementation takes time and needs a team and a training budget",
  "Not suited to a small shop or a startup",
 ],
 "pricing": {
  "text": "Priced by a quotation from a certified SAP partner (licence, implementation and annual support).",
  "note": "SAP does not publish a fixed price for Business One on its site as of 14 December 2026. Ask a certified partner for a quotation showing the licence, implementation and support.",
 },
 "facts": [["Market", "Egypt, Saudi Arabia and worldwide"], ["Type", "ERP (installed or cloud via a partner)"], ["Reach", "More than 85,000 customers worldwide, per SAP"], ["Pricing", "Through a certified partner"]],
 "steps": [
  ["Understand B1 versus S/4HANA", "Business One is for small and medium companies; S/4HANA is for large ones. Choosing wrong here is expensive."],
  ["Choose an implementation partner", "Ask a certified partner for a quotation, and ask about projects similar to your activity and for references from them."],
  ["Define the scope", "The modules you need, the number of users, customisations, and migrating data from the old system."],
  ["Core setup", "Company details, currencies, financial year, taxes, and branches and warehouses."],
  ["Chart of accounts and balances", "A chart that fits your reporting, and opening balances that agree with inventory."],
  ["Partners and items", "Business partners (customers and suppliers), item data, price lists and warehouses."],
  ["Training and go-live", "Training per role (accountant, storekeeper, purchasing), and a trial run in parallel with the old system."],
  ["Reports and support", "Financial and management reports, a monthly review with the partner, and an annual support and upgrade plan."],
 ],
 "reports": ["Income statement", "Balance sheet", "Cash flow", "Inventory and cost reports", "Purchasing and sales reports", "Tax reports", "Cost-centre reports"],
 "tips": [
  "Choose the partner on references, not on price alone",
  "Do not customise anything before you see the system running on your test data",
  "A written training plan is part of the contract",
 ],
 "videos": [
  ["شرح نظرة عامة على SAP Business One", "m gad", "A quick Arabic overview of the system."],
  ["دورة SAP B1 للمبتدئين بالعربي — أساسيات النظام", "رادار الاحداث", "An ordered path for beginners."],
  ["شرح SAP Business One بالعربي — فاتورة حجز موردين", "BEDAYA ERP Consultants", "Hands-on work on the purchasing cycle."],
  ["تعلم SAP B1 بالعربي — شرح الموديولات", "رادار الاحداث", "A look at the system modules."],
 ],
}

EN["netsuite"] = {
 "tagline": "A cloud ERP for larger organisations, strong on multiple entities, branches and tax compliance.",
 "overview": "NetSuite is a cloud ERP from Oracle covering accounting and finance, inventory, sales, purchasing and relationship management, focused on companies with more than one entity, branch or currency. Pricing is set through a partner or the sales team, with no published price.",
 "best_for": "A company with several branches or entities, or one working in multiple currencies, or an accountant targeting jobs at large companies.",
 "strengths": [
  "Multiple entities, currencies and tax compliance",
  "Consolidated financial reports across all entities",
  "Fully cloud, with no servers",
  "Strong for medium and large companies",
 ],
 "watchouts": [
  "Relatively high cost, and not published",
  "Long implementation that needs a partner and an internal team",
  "Not suited to small companies or shops",
 ],
 "pricing": {
  "text": "Priced through Oracle sales or a partner, according to users and modules.",
  "note": "No price is published on the NetSuite site as of 14 December 2026. Ask for a written quotation showing users, modules, implementation and support.",
 },
 "facts": [["Market", "Egypt, Saudi Arabia and worldwide"], ["Type", "Cloud"], ["Best for", "Multi-entity companies"], ["Pricing", "Through sales or a partner"]],
 "steps": [
  ["Define what you really need", "If you have one entity and few users, NetSuite is probably bigger than you need. Evaluate the cheaper options first."],
  ["Ask for a demo and a quotation", "Ask for a demo on a real scenario from your work (multiple branches or currencies) and a written quotation that includes implementation."],
  ["Core setup", "Entities, branches, currencies, financial year and accounting lists."],
  ["Chart of accounts and balances", "One chart across entities, opening balances per entity, and confirmed balance."],
  ["Inventory and purchasing", "Warehouses, items, price lists, and the purchase and receipt cycle."],
  ["Training and go-live", "Role-based training, and a parallel trial run before the final cut-over."],
  ["Consolidated reports", "Consolidated financial statements across entities, with analysis by branch and currency."],
 ],
 "reports": ["Income statement", "Balance sheet", "Cash flow", "Consolidated entity reports", "Inventory reports", "Tax reports", "Profit by segment"],
 "tips": [
  "Do not buy a system bigger than you need; the real cost is in implementation and change",
  "Agree the implementation scope in writing before signing",
  "Ask what customisations and future changes will cost",
 ],
 "videos": [
  ["ما هو أوراكل نت سويت؟", "Azdan", "An Arabic introduction from a regional partner."],
  ["أوراكل نت سويت — إدارة المشتريات", "Azdan", "Hands-on work on the purchasing cycle."],
  ["أوراكل نت سويت — إدارة المخازن والجرد", "Azdan", "Inventory and stock counts in NetSuite."],
 ],
}

EN["dynamics-bc"] = {
 "tagline": "A Microsoft ERP for medium companies, with a published price per user per month.",
 "overview": "Business Central is Microsoft's ERP for small and medium companies: finance, sales, purchasing, inventory, projects and reports. It has a published price per user, a 30-day trial, and it integrates with Excel, Power BI and Teams, which makes it popular with accountants who like analysis.",
 "best_for": "A medium company already working on Microsoft, that needs an ERP with strong reporting and analysis.",
 "strengths": [
  "A published price per user (Essentials or Premium)",
  "Integration with Excel, Power BI and Teams",
  "A 30-day trial",
  "A large implementation partner network in Egypt and Saudi Arabia",
 ],
 "watchouts": [
  "Implementation and customisation cost more than the licence itself",
  "Needs a certified partner for setup and migration",
  "The price is per user per month in dollars, so work out the full year",
 ],
 "pricing": {
  "text": "Essentials $80 per user per month. Premium $110 per user per month (billed yearly).",
  "note": "Prices taken from Microsoft's pricing page on 14 December 2026, before taxes, purchased through a partner.",
 },
 "facts": [["Market", "Egypt, Saudi Arabia and worldwide"], ["Type", "Cloud (or on-premise)"], ["Price", "$80 or $110 per user per month"], ["Trial", "30 days"]],
 "steps": [
  ["Choose Essentials or Premium", "Essentials covers accounting, inventory and sales. Premium adds manufacturing and service management."],
  ["Choose an implementation partner", "Ask for a quotation covering the licence, implementation, migration and training, and for references from similar projects."],
  ["Core setup", "Company details, currency, financial year, taxes and cost centres."],
  ["Chart of accounts and balances", "A chart that fits your reporting, and opening balances that balance."],
  ["Customers, suppliers and items", "Customer, supplier and item cards, price lists and warehouses."],
  ["The daily cycle", "Sales and purchase invoices, stock receipts, collections and payments, and bank reconciliation."],
  ["Reports and Power BI", "Income statement, balance sheet, cash flow, and Power BI dashboards for the indicators."],
  ["Full go-live", "Final cut-over after a parallel run, and an annual support plan with the partner."],
 ],
 "reports": ["Income statement", "Balance sheet", "Cash flow", "Inventory reports", "Project reports", "Tax reports", "Power BI dashboards"],
 "tips": [
  "Work out the full cost: licence, implementation, training and support",
  "Start with finance and inventory and add manufacturing later",
  "Use the Excel integration for the monthly analysis",
 ],
 "videos": [
  ["نظرة عامة على Microsoft Dynamics 365 Business Central", "الخبير محمد عبدالمنعم مرسى", "An Arabic explanation of the system and its goals."],
  ["مقدمة تدريب Dynamics 365 Business Central بالعربي", "meda Sofit Egypt", "An organised training start."],
  ["شرح Business Central — ERP للمبتدئين", "Softchief Technologies", "A simplified explanation for beginners."],
 ],
}

# --- English video titles, aligned by position with the Arabic lists in data_eg/data_sa/data_shared.
EN['daftra']["videos"] = [
  ['The best Arabic accounting program — a general walkthrough of getting started with Daftra', 'Daftra — official channel', 'A good place to start: it covers the main screens and how to begin.'],
  ['What is Daftra?', 'Daftra — official channel', 'A quick look at the program before you start.'],
  ['The chart of accounts in Daftra', 'Daftra — official channel', 'The key step before any posting: building the chart of accounts properly.'],
  ['Hands-on training in Daftra — session two', 'Daftra — official channel', 'A longer hands-on session if you want to go deeper.'],
]
EN['aseel']["videos"] = [
  ['Lesson 1 — becoming a professional financial accountant on Al Aseel Al Dhahabi', 'Al Aseel Al Dhahabi — official channel', 'Starts with the company itself.'],
  ['Lesson 1 — contracting accounting concepts in Al Aseel Al Dhahabi', 'Al Aseel Al Dhahabi — official channel', 'If you work in contracting, start here.'],
  ['Downloading and installing Al Aseel Al Dhahabi', 'IBRAHIM ABU MOSABBEH', 'A step-by-step installation walkthrough.'],
  ['Creating a sales invoice in Al Aseel Al Dhahabi', 'Princess Fawzya', 'A quick hands-on run through the sales cycle.'],
]
EN['qoyod']["videos"] = [
  ['Getting started with Qoyod', 'Qoyod — official channel', 'The best first video: from creating the account to the first invoice.'],
  ['An introduction to Qoyod, the cloud accounting system', 'Qoyod — official channel', 'A quick overview of the system.'],
  ['Creating a sales invoice in Qoyod', 'Qoyod — official channel', 'A hands-on run through the sales cycle.'],
  ['Mastering Qoyod in 5 hours — the full course', 'The Accounting Planet', 'A long course if you want to cover the whole program.'],
]
EN['wafeq']["videos"] = [
  ['Wafeq — the most advanced accounting system', 'Wafeq — official channel', 'An overview from the company.'],
  ["Understanding the 'Start here' page when setting up a new Wafeq account", 'Wafeq — official channel', 'The first video to watch before any setup.'],
  ['Setting opening balances for the main accounts in Wafeq', 'Wafeq — official channel', 'The step that decides every report afterwards.'],
  ['Importing inventory into Wafeq', 'Wafeq — official channel', 'A big time saver if you have many items.'],
]
EN['ameen']["videos"] = [
  ['Al Ameen accounting program — episode 1: the interface and creating the company file', 'E-Accounting & ERP', 'A tidy start: creating the company file.'],
  ['Al Ameen — episode 3: journal entries and the opening entry', 'E-Accounting & ERP', 'The daily core: entries and the opening balance.'],
  ['Learning Al Ameen from scratch through to the balance sheet', 'Sami Hirh', 'A fast path from the start to the balance sheet.'],
  ['Al Ameen accounting in one hour', 'hetlar', 'A quick review if you already know accounting software.'],
]
EN['zoho-books']["videos"] = [
  ['Getting started with Zoho Books — walkthrough', 'Zoho Books — official channel', 'A full official walkthrough from the company, in English.'],
  ['Zoho Books in 60 minutes — Saudi Arabia', 'Madrar Al Mutakamela', 'An Arabic walkthrough focused on the Saudi market.'],
  ['Zoho Books — what it can do and how it changes your work', 'Mohamed Al Assaal — Learn with Al Assaal', 'An Arabic introduction for accountants.'],
  ['Zoho Books — lesson 1: introduction and inventory', 'Aboudy Afandi', 'The first lesson in an Arabic series.'],
]
EN['odoo']["videos"] = [
  ['The accounting module in Odoo from scratch', 'Ahmed Amin', 'The best Arabic starting point for accounting in Odoo.'],
  ['The Odoo course — setup and linking accounts, inventory, sales and purchases', 'Learn Right — Ahmed Fahmy', 'A full path from setup to linking.'],
  ['Odoo accounting from start to finish in 8 minutes', 'Gowa Al Souq', 'A quick summary if you are in a hurry.'],
]
EN['quickbooks']["videos"] = [
  ['QuickBooks course in Arabic — episode 1: setup, creating a company and the chart of accounts', 'Mohasib Digital', 'The best organised Arabic start.'],
  ['QuickBooks explained in full with a complete example in 45 minutes', 'Tarek El Naggar', 'A practical example from beginning to end.'],
  ['QuickBooks in Arabic — the full sales cycle', 'Mohasib Digital', 'Hands-on with customers and sales.'],
  ['QuickBooks — an overview', 'SoftWare House — QuickBooks', 'A quick look at the interface.'],
]
EN['sap-b1']["videos"] = [
  ['An overview of SAP Business One', 'm gad', 'A quick Arabic overview of the system.'],
  ['SAP B1 for beginners in Arabic — system basics', 'Radar Al Ahdath', 'An organised path for beginners.'],
  ['SAP Business One in Arabic — a supplier reservation invoice', 'BEDAYA ERP Consultants', 'Hands-on with the purchasing cycle.'],
  ['Learning SAP B1 in Arabic — the modules explained', 'Radar Al Ahdath', "A look at the system's modules."],
]
EN['netsuite']["videos"] = [
  ['What is Oracle NetSuite?', 'Azdan', 'An Arabic introduction from a regional partner.'],
  ['Oracle NetSuite — procurement management', 'Azdan', 'Hands-on with the purchasing cycle.'],
  ['Oracle NetSuite — inventory and stock counts', 'Azdan', 'Inventory and counting in NetSuite.'],
]
EN['dynamics-bc']["videos"] = [
  ['An overview of Microsoft Dynamics 365 Business Central', 'Mohamed Abdel Moneim Morsi', 'An Arabic explanation of the system and its goals.'],
  ['Introduction to Dynamics 365 Business Central training in Arabic', 'meda Sofit Egypt', 'An organised start to training.'],
  ['Business Central — ERP for beginners', 'Softchief Technologies', 'A simple explanation for beginners.'],
]
