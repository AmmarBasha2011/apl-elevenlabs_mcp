"""مولّد تلقائياً — مكتبة elevenlabs_mcp لـ APL.

مكتبة elevenlabs_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية elevenlabs_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ELEVENLABS_MCP_FUNCS = {
    "يليفينلابس_مكب_كونفي_إنشاء_بلاتفورم_سيتينجس": "elevenlabs_mcp.convai.create_platform_settings",
    "يليفينلابس_مكب_كونفي_إنشاء_كونفيرساتيون_إعداد": "elevenlabs_mcp.convai.create_conversation_config",
    "يليفينلابس_مكب_موديل_كونف_ي_اجينت_قائمة_عنصر": "elevenlabs_mcp.model.ConvAiAgentListItem",
    "يليفينلابس_مكب_موديل_كونفي_اجينت": "elevenlabs_mcp.model.ConvaiAgent",
    "يليفينلابس_مكب_موديل_مكب_فويك": "elevenlabs_mcp.model.McpVoice",
    "يليفينلابس_مكب_موديل_مكب_لانجواج": "elevenlabs_mcp.model.McpLanguage",
    "يليفينلابس_مكب_موديل_مكب_موديل": "elevenlabs_mcp.model.McpModel",
    "يليفينلابس_مكب_وتيلس_إنشاء_ريساورك_ريسبونس": "elevenlabs_mcp.utils.create_resource_response",
    "يليفينلابس_مكب_وتيلس_بارس_كونفيرساتيون_ترانسكريبت": "elevenlabs_mcp.utils.parse_conversation_transcript",
    "يليفينلابس_مكب_وتيلس_بارس_لوكاتيون": "elevenlabs_mcp.utils.parse_location",
    "يليفينلابس_مكب_وتيلس_تري_جد_سيميلار_فيليس": "elevenlabs_mcp.utils.try_find_similar_files",
    "يليفينلابس_مكب_وتيلس_تشيك_اوديو_ملف": "elevenlabs_mcp.utils.check_audio_file",
    "يليفينلابس_مكب_وتيلس_جد_سيميلار_فيليناميس": "elevenlabs_mcp.utils.find_similar_filenames",
    "يليفينلابس_مكب_وتيلس_جلب_اوتبوت_نمط_ديسكريبتيون": "elevenlabs_mcp.utils.get_output_mode_description",
    "يليفينلابس_مكب_وتيلس_جلب_ميم_نوع": "elevenlabs_mcp.utils.get_mime_type",
    "يليفينلابس_مكب_وتيلس_جلب_ينبوت_أساس_مسار": "elevenlabs_mcp.utils.get_input_base_path",
    "يليفينلابس_مكب_وتيلس_جينيرات_ريساورك_وري": "elevenlabs_mcp.utils.generate_resource_uri",
    "يليفينلابس_مكب_وتيلس_ريسولف_ريساورك_مسار": "elevenlabs_mcp.utils.resolve_resource_path",
    "يليفينلابس_مكب_وتيلس_لوكس_ليك_ونسوبستيتوتيد_تيمبلات": "elevenlabs_mcp.utils.looks_like_unsubstituted_template",
    "يليفينلابس_مكب_وتيلس_ماك_اوتبوت_مسار": "elevenlabs_mcp.utils.make_output_path",
    "يليفينلابس_مكب_وتيلس_ماك_اوتبوت_ملف": "elevenlabs_mcp.utils.make_output_file",
    "يليفينلابس_مكب_وتيلس_ماك_خطأ": "elevenlabs_mcp.utils.make_error",
    "يليفينلابس_مكب_وتيلس_هاندل_اوتبوت_نمط": "elevenlabs_mcp.utils.handle_output_mode",
    "يليفينلابس_مكب_وتيلس_هاندل_لارج_نص": "elevenlabs_mcp.utils.handle_large_text",
    "يليفينلابس_مكب_وتيلس_هاندل_مولتيبل_فيليس_اوتبوت_نمط": "elevenlabs_mcp.utils.handle_multiple_files_output_mode",
    "يليفينلابس_مكب_وتيلس_هاندل_ينبوت_ملف": "elevenlabs_mcp.utils.handle_input_file",
    "يليفينلابس_مكب_وتيلس_هل_ملف_وريتيبل": "elevenlabs_mcp.utils.is_file_writeable",
    "يليفينلابس_مكب_وتيلس_يليفين_لابس_مكب_خطأ": "elevenlabs_mcp.utils.ElevenLabsMcpError",
}

ELEVENLABS_MCP_CONSTS = {
}

IMPORT_MODULES = ['elevenlabs_mcp', 'elevenlabs_mcp.convai', 'elevenlabs_mcp.model', 'elevenlabs_mcp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:elevenlabs_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ELEVENLABS_MCP_HELP = [
    "# elevenlabs_mcp - مكتبة elevenlabs_mcp للغة APL",
]

_ELEVENLABS_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _elevenlabs_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ELEVENLABS_MCP_CONSTS:
        return ELEVENLABS_MCP_CONSTS[word]
    if word in ELEVENLABS_MCP_FUNCS:
        return ELEVENLABS_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ELEVENLABS_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ELEVENLABS_MCP_TOKEN.sub(_elevenlabs_mcp_replace, text)
