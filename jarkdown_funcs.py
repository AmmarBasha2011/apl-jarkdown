"""مولّد تلقائياً — مكتبة jarkdown لـ APL.

مكتبة jarkdown للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jarkdown، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JARKDOWN_FUNCS = {
    "جاركدون_اتاتشمينت_هاندلير_اتاتشمينت_هاندلير": "jarkdown.attachment_handler.AttachmentHandler",
    "جاركدون_اتاتشمينت_هاندلير_اتاتشمينت_هاندلير_دونلود_اتاتشمينت": "jarkdown.attachment_handler.AttachmentHandler.download_attachment",
    "جاركدون_اتاتشمينت_هاندلير_اتاتشمينت_هاندلير_دونلود_كل_اتاتشمينتس": "jarkdown.attachment_handler.AttachmentHandler.download_all_attachments",
    "جاركدون_جاركدون_جلب_فيرسيون": "jarkdown.jarkdown.get_version",
    "جاركدون_جاركدون_سيتوب_كونفيجوراتيون": "jarkdown.jarkdown.setup_configuration",
    "جاركدون_جاركدون_مين": "jarkdown.jarkdown.main",
    "جاركدون_جاركدون_يكسبورت_يسوي": "jarkdown.jarkdown.export_issue",
    "جاركدون_جيرا_ابي_كلينت_جيرا_ابي_كلينت": "jarkdown.jira_api_client.JiraApiClient",
    "جاركدون_جيرا_ابي_كلينت_جيرا_ابي_كلينت_جلب_اتاتشمينت_كونتينت_ورل": "jarkdown.jira_api_client.JiraApiClient.get_attachment_content_url",
    "جاركدون_جيرا_ابي_كلينت_جيرا_ابي_كلينت_دونلود_اتاتشمينت_تدفق": "jarkdown.jira_api_client.JiraApiClient.download_attachment_stream",
    "جاركدون_جيرا_ابي_كلينت_جيرا_ابي_كلينت_فيتش_يسوي": "jarkdown.jira_api_client.JiraApiClient.fetch_issue",
    "جاركدون_ماركدون_كونفيرتير_ماركدون_كونفيرتير": "jarkdown.markdown_converter.MarkdownConverter",
    "جاركدون_ماركدون_كونفيرتير_ماركدون_كونفيرتير_ريبلاك_اتاتشمينت_لينكس": "jarkdown.markdown_converter.MarkdownConverter.replace_attachment_links",
    "جاركدون_ماركدون_كونفيرتير_ماركدون_كونفيرتير_كومبوس_ماركدون": "jarkdown.markdown_converter.MarkdownConverter.compose_markdown",
    "جاركدون_ماركدون_كونفيرتير_ماركدون_كونفيرتير_كونفيرت_هتمل_إلى_ماركدون": "jarkdown.markdown_converter.MarkdownConverter.convert_html_to_markdown",
    "جاركدون_يكسيبتيونس_اتاتشمينت_دونلود_خطأ": "jarkdown.exceptions.AttachmentDownloadError",
    "جاركدون_يكسيبتيونس_اوثينتيكاتيون_خطأ": "jarkdown.exceptions.AuthenticationError",
    "جاركدون_يكسيبتيونس_جاركدون_خطأ": "jarkdown.exceptions.JarkdownError",
    "جاركدون_يكسيبتيونس_جيرا_ابي_خطأ": "jarkdown.exceptions.JiraApiError",
    "جاركدون_يكسيبتيونس_كونفيجوراتيون_خطأ": "jarkdown.exceptions.ConfigurationError",
    "جاركدون_يكسيبتيونس_يسوي_نوت_فاوند_خطأ": "jarkdown.exceptions.IssueNotFoundError",
}

JARKDOWN_CONSTS = {
}

IMPORT_MODULES = ['jarkdown', 'jarkdown.attachment_handler', 'jarkdown.exceptions', 'jarkdown.jarkdown', 'jarkdown.jira_api_client', 'jarkdown.markdown_converter']
IMPORT_CHECK = r"(?<![\w.])(?:jarkdown)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JARKDOWN_HELP = [
    "# jarkdown - مكتبة jarkdown للغة APL",
]

_JARKDOWN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jarkdown_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JARKDOWN_CONSTS:
        return JARKDOWN_CONSTS[word]
    if word in JARKDOWN_FUNCS:
        return JARKDOWN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JARKDOWN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JARKDOWN_TOKEN.sub(_jarkdown_replace, text)
